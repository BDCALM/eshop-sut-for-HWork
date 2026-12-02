# HW05 – Performance Testing Report

- **Student ID:** `23120242`
- **Full Name:** `Nguyễn Văn Bình Dương`
- **SUT:** EShop (`backend/` REST API on `http://localhost:3000`)
- **Tool:** K6
- **GitHub Repository:** `https://github.com/BDCALM/eshop-sut-for-HWork`
- **Demo Video (Unlisted YouTube):** `https://youtu.be/usUUr4DLP-c`

---

## 1. Environment & Hardware Specification

- **Hardware Screenshot:** [screenfetch](../evidence/hardware/hardware-info.png)
- **Specs Table:**

| Component | Specification |
| --- | --- |
| Hostname | `harry-ThinkPad-T14s-Gen-3` |
| OS | Ubuntu 26.04 resolute (`x86_64 Linux 7.0.0-44-generic`) |
| CPU | 12th Gen Intel Core i7-1270P @ 16x 4.8GHz |
| RAM | 31,243 MiB (~32 GB) |
| Disk | 196 GB (Used: 38 GB / 21%) |
| Node.js | `v22.23.5` |
| JMeter / k6 | `k6 v2.3.0+dirty (go1.27.1, linux/amd64)` |

---

## 2. Scope & End-to-End Workflow Selection

| Endpoint group | Selected endpoints | Justification |
| --- | --- | --- |
| Auth-heavy (FR-02, FR-12) | `POST /api/login`, `GET /api/users/me` (Endurance) | Validate the admin identity and compare login traffic with session reuse. |
| Read-heavy (FR-13, FR-15, FR-18, supporting FR-19) | `GET /api/admin/orders`, `GET /api/products`, `GET /api/admin/users` | Exercise the joined order dashboard, catalog, and user overview. |
| Transactional (FR-15, FR-18) | `POST /api/products`, `PUT /api/admin/orders/:id/status`, `POST /api/checkout` (Endurance fallback) | Measure product insertion and valid order transitions, with checkout providing additional orders after the CSV pool is exhausted. |

The Workflow 4 (Web Admin, Pool C) plans use [30 admin accounts](../test-plans/data/admins.csv), [50 product templates](../test-plans/data/admin_products.csv), and [5,000 single-use orders](../test-plans/data/admin_orders.csv). Start the local backend before running [the seed script](../scripts/seed-pool-c.js) because startup recreates the tables. See the [execution commands](../working-process/T18-23/scripts-test-load-spike-stress-endurance.md).

---

## 3. Task 1 — AI-Assisted Test Design & Execution

### 3.1 Scenario Parameters & Report Views

| Scenario | k6 plan | Workload and think time | Distinct report view |
| --- | --- | --- | --- |
| Load | [Load JS](../test-plans/23120242_Load_20261130.js) | 15 s to 10 VUs, 45 s hold, 10 s ramp-down. Between groups: 1.5–2.5 s. | [Aggregate table](../results/html-reports/23120242_Load_20261130_summary.txt) with [HTML export](../results/html-reports/23120242_Load_20261130_dashboard.html). |
| Stress | [Stress JS](../test-plans/23120242_Stress_20261130.js) | 20 s to 15, then 30 s each to 30, 60 and 90 VUs, 20 s hold, 10 s ramp-down. Between groups: 0.5–1 s. | [Time-series dashboard](../results/html-reports/23120242_Stress_20261130_dashboard.html) and [JSON summary](../results/html-reports/23120242_Stress_20261130_summary.json). |
| Spike | [Spike JS](../test-plans/23120242_Spike_20261130.js) | 15 s at 5 VUs, 10 s to 100, 30 s hold, 15 s back to 5, 20 s recovery, 5 s ramp-down. Between groups: 0.2–0.5 s. | [Per-group latency and HTTP status detail](../results/html-reports/23120242_Spike_20261130_detail.html). |
| Endurance | [Endurance JS](../test-plans/23120242_Endurance_20261130.js) | 30 s to 35 VUs, 10 min hold, 15 s ramp-down. Between groups: 1.5–2.5 s. | [Per-minute hold report](../results/html-reports/23120242_Endurance_20261130_report.html). |

Load provides a moderate reference, Stress explores sustained contention, and Spike isolates sudden traffic and recovery. Endurance keeps the workload at 35 VUs and checks each cached session on subsequent iterations.

### 3.2 Human Review & Fixes (AI-Generated Test Plans)

**Load order-update starvation.** The original 100-order pool was exhausted during an estimated 135–145 iterations. The profile provides approximately 575 VU-seconds and two sleeps average four seconds per iteration, so about 26–31% of those iterations could skip the order PUT. Actual counts depend on response times. The AI sized the pool without comparing it to the workload estimate. The reviewed plan uses 5,000 unique orders while preserving the profile.

**Stress and Spike transition race and exhaustion.** The original scripts reused each of 100 orders in three global iteration cycles. Concurrent iterations can reach the API out of sequence, producing 400 responses when an earlier transition has not completed or failed. Updates also stopped after iteration 300. The AI assumed iteration assignment implied request completion order and underestimated iteration volume. The reviewed scripts assign each iteration one distinct order with its own valid initial and next status. A guard records skipped updates if 5,000 orders are exhausted. Actual exhaustion must be assessed from run metrics.

**External runtime dependency.** The HTTPS PapaParse import made initialization dependent on the remote host. The AI used CDN boilerplate without accounting for offline execution. PapaParse 5.1.1 is now vendored locally and imported by each plan.

| Concern | AI-generated baseline | Human-reviewed version |
| --- | --- | --- |
| Load order pool | 100 pending orders | 5,000 single-use orders |
| Stress and Spike transitions | Three cycles over shared orders, followed by skips | Disjoint orders seeded in three valid states |
| CSV parser | Remote HTTPS import | Local pinned PapaParse module |

The 5,000 records divide into 1,667 pending, 1,667 confirmed and 1,666 shipping orders. Reset restores each original state. One-iteration smoke runs passed all 12 checks per plan against an isolated backend. The final execution results follow below.

### 3.3 Execution results and resource monitoring

| Scenario | Requests | RPS | p95 (ms) | HTTP failures | Original k6 output | Evidence |
| --- | ---: | ---: | ---: | ---: | --- | --- |
| Load | 894 | 12.295 | 24.067 | 0 | [NDJSON](../results/raw-logs/23120242_Load_20261130.json) | [Screenshot](../evidence/monitoring/Task1-LoadTest.png) |
| Stress | 12,498 | 88.441 | 907.340 | 0 | [NDJSON](../results/raw-logs/23120242_Stress_20261130.json) | [Screenshot](../evidence/monitoring/Task1-StressTest.png) |
| Spike | 9,624 | 100.496 | 788.184 | 0 | [NDJSON](../results/raw-logs/23120242_Spike_20261130.json) | [Spike](../evidence/monitoring/Task1-SpikeTest-Spike.png) and [recovery](../evidence/monitoring/Task1-SpikeTest-Recovery.png) |
| Endurance | 32,303 | 49.850 | 34.486 | 0 | [CSV](../results/raw-logs/23120242_Endurance_20261130.csv) | [Run and four screenshots](../working-process/T18-23/endurance-test.md) |

RPS uses the first-to-last request timestamp span. The [ground-truth tables](../results/ground-truth-metrics.md) include all endpoint and status counts. The four recorded commands exited with code 0. The deliverables retain the native k6 formats. The assignment allows k6 but lists `.jtl` in the submission checklist, so acceptance of NDJSON and CSV as the native equivalents still needs confirmation.

**Reset procedure.** Run `node HW5/scripts/reset-pool-c.js` after a scenario and check its exit status before continuing. This clears the 30 test admins' lockout state, restores the 5,000 original order states, and deletes tagged fixtures created during the run. The recorded resets removed 149 products after [Load](../working-process/T18-23/load-test-logs.md), 2,083 after [Stress](../working-process/T18-23/stress-test-logs.md), 1,604 after [Spike](../working-process/T18-23/spike-test-logs.md), and 5,329 products plus 329 fallback orders after [Endurance](../working-process/T18-23/endurance-test.md). If the reset reports missing fixtures after a backend restart, reseed before rerunning.

### 3.4 Endurance / Soak Test Threshold

The 35-VU, 10-minute hold sustained **50.83–55.15 RPS per minute**. Minute-level p95 ranged from **28.41–45.43 ms**, with zero HTTP failures. The full test, including ramp phases, logged **32,303 requests**, **5,329 completed iterations**, and **64,606 passing checks**. The final minute included a change in workload from checkout fallback after the 5,000 seeded orders were consumed. This is the highest observed hold-minute rate at the tested profile. A saturation threshold would require further load levels. See the [per-minute report](../results/html-reports/23120242_Endurance_20261130_report.md).

| Screenshot time | Backend CPU | Backend memory |
| --- | ---: | ---: |
| 00:07.2, ramp-up | 0.3% | 119.34 MB |
| 07:02.3, hold | 1.8% | 146.58 MB |
| 10:21.7, hold | 1.5% | 152.50 MB |
| 10:43.5, ramp-down | 1.6% | 169.86 MB |

These are snapshots of PID 77449, as displayed by the Resources process monitor. The highest sampled CPU was **1.8%** and memory was **169.86 MB**. Four snapshots cannot establish process-wide peaks, a resource ceiling, or a memory leak.

### 3.5 Issues and performance findings

- **One code-level correctness issue:** the order status PUT ignores the SQLite update callback error and can report success without verifying the update. Source inspection confirms the missing error handling. The successful runs do not show an observed lost write.
- **One measured performance issue:** the same endpoint had the highest p95 under Stress (**1,225.508 ms**) and Spike (**1,019.503 ms**). The component responsible for the delay remains unmeasured.
- No issue URL or screenshot is present in [the local issue evidence directory](../evidence/issues/). These are report findings. The number of submitted GitHub issues is unverified.

---

## 4. Task 2 — AI Analysis & Misinterpretation Hunt

### 4.1 AI Raw Analysis Summary

[The initial AI analysis](ai-raw-analysis.md) proposes endpoint-specific p95 and error-rate gates from the four raw exports. All **55,319** measured requests returned HTTP 200, but timing differed substantially by profile. The [150-point sample](../results/raw-logs/sampled_raw_traces.ndjson) gives trace examples from peak windows. Full-run distributions and status counts come from [the raw-log parser](../scripts/parse-k6-logs.py) and [its output](../results/ground-truth-metrics.md). The [AI Audit Report](ai-audit-report.md) contains the usage declaration and the 200–300-word critique.


### 4.2 T27 — Misinterpretation Hunt

The [initial AI analysis](ai-raw-analysis.md) was cross-checked against the [full-log metrics](../results/ground-truth-metrics.md), the [150-point trace sample](../results/raw-logs/sampled_raw_traces.ndjson), and the backend source. All latency values below are in milliseconds.

| # | Analytical blind spot | Ground-truth evidence and correction |
| --- | --- | --- |
| 1 | **A shared Stress/Spike threshold hides different tail behavior.** | Stress had a lower mean than Spike (**290.199 vs 360.370**) but a higher p95 (**907.340 vs 788.184**) and max (**2,176.467 vs 1,244.629**). The order status PUT had the highest p95 in both (**1,225.508** and **1,019.503**). The sustained Stress queue is a plausible explanation, since this route performs a read and a write, but endpoint timings alone cannot establish queue saturation or where it occurred. Set profile-specific gates and compare burst/recovery separately. See the [order status handler](../../backend/server.js#L552-L594). |
| 2 | **HTTP success does not establish state persistence.** | The four runs recorded **55,319 HTTP 200 responses and 0% `http_req_failed`**. The original analysis already flagged the order PUT but left the write checks as proposed follow-up. The PUT ignores its SQLite update callback error and does not inspect affected rows. Product POST **does** check its insert callback and sends HTTP 500 on error, so the same callback defect does not apply to it. The logs show no observed HTTP failures or confirmed hidden write failures. Verify stored state after the timed run and exercise callback error handling in separate correctness tests. See the [product insert](../../backend/server.js#L194-L203) and [order update](../../backend/server.js#L586-L591). |
| 3 | **Load and Endurance share a gate despite different authentication mixes.** | Load at up to **10 VUs** had overall p95 **24.067**. Endurance at **35 VUs** had p95 **34.486**, with **35 logins** and **5,294 session reads**. Compared with logging in once for each of those 5,329 authentication steps, it issued **99.34% fewer login calls and corresponding reset UPDATE statements**. This is a comparison within the Endurance workload, not a claim that Endurance generated 99.34% fewer writes than Load. Login issues a reset UPDATE on success, while the session check reads by ID. Use separate profile baselines and compare login and session checks separately. See the [login write](../../backend/server.js#L73-L79) and [session read](../../backend/server.js#L139-L143). |
| 4 | **Sampling and timestamp granularity limit phase analysis.** | All **37 sampled Endurance points** share CSV timestamp `"1796144120"`. The elapsed latency values still have sub-millisecond precision, but events inside that second cannot be ordered or used for sub-second RPS based on the timestamp. The **37 sampled Spike points** span only **19:19:30.006734685–19:19:30.088189025 (+07:00)** within one busiest 10-second bucket, while the raw requests span **19:19:07–19:20:43** at second resolution. The sample omits the later recovery window. Use the full Spike NDJSON and the configured stage boundaries for recovery, and use aligned second or minute buckets for Endurance. See the [Spike stages](../test-plans/23120242_Spike_20261130.js#L53-L60). |

### 4.3 T28 — Optimization Feasibility Audit

| # | AI recommendation | Verdict | Implementation evidence and validation |
| --- | --- | --- | --- |
| 1 | Paginate the orders dashboard and project fields | **Feasible** | The route returns `orders.*` and the joined user name for every row. Keyset pagination by the existing order ID can reduce fetched rows, JSON serialization work, and bytes sent. Both join target `users.id` and sort key `orders.id` are primary keys. Validate the plan before adding indexes and preserve complete dashboard totals through a separate aggregate if required. Compare response bytes and query/serialization timings. [Route](../../backend/server.js#L537-L549) · [Schema](../../backend/database.js#L50-L80) |
| 2 | Bound catalog and admin user reads | **Partially Feasible (Redundant/Misdiagnosed)** | The catalog reads `SELECT *`, so paging and narrower responses have a clear target. The user list already projects fields and the fixture uses 30 seeded performance admins. Its Stress p95 of **768.478** does not establish that user row count is the bottleneck. Event-loop contention while concurrent order lists are serialized is plausible, as is database queueing. Measure row counts, response size, event-loop delay, and query timing before changing the admin user endpoint. [Catalog](../../backend/server.js#L168-L183) · [Users and orders reads](../../backend/server.js#L521-L549) |
| 3 | Index the login lookup and reduce redundant writes | **Feasible** | The actual schema declares `email TEXT` without `UNIQUE`. A read-only check of the current SQLite file found no users indexes and `EXPLAIN QUERY PLAN` reported `SCAN users` for the email lookup. Measure an index and check for duplicates before imposing uniqueness. Independently measure skipping the success-path reset when the row is already unlocked and the counter is zero, preserving lockout semantics. [Schema](../../backend/database.js#L50-L61) · [Login](../../backend/server.js#L59-L79) |
| 4 | Make order transitions atomic and surface write failures | **Feasible** | The route checks state with a SELECT, then updates by ID alone and sends success regardless of the callback error. Apply the allowed transition condition in the UPDATE, handle SQLite errors, and distinguish a missing order from a rejected transition when no row changes. Verify persisted state and remeasure latency. [Order status route](../../backend/server.js#L552-L594) |
| 5 | Evaluate SQLite WAL and write contention | **Partially Feasible (Redundant/Misdiagnosed)** | The backend opens one SQLite handle and the current database reports journal mode `delete`. WAL can improve read/write overlap, especially across connections, but SQLite still allows one writer at a time. Changing journal mode alone may have limited effect with the current handle topology. Compare busy events and write latency in controlled runs before adopting it. [SQLite connection](../../backend/database.js#L1-L11) · [Backend import](../../backend/server.js#L4) |
| 6 | Instrument queue, query and serialization time | **Diagnostic-Only** | The k6 logs measure end-to-end HTTP latency. The handlers expose no separate query, event-loop, or serialization timings. Instrument database submission-to-callback time and JSON serialization separately, measure event-loop lag and CPU/RSS, and repeat the same profiles. Treat the measurements as evidence for choosing a change. [Orders list and update handlers](../../backend/server.js#L537-L594) |

---

## 5. Task 3 — Continuous Performance Testing Proposal (G9.6)

### 5.1 T30 — Architecture and execution tiers

Monitor PR updates and commits to the default branch. Start automatic performance runs only if the changed paths include `backend/server.js`, `backend/database.js`, `backend/package.json`, or `HW5/test-plans/**`. Docs and static-only changes return a successful “skipped” PR check. For pushes, diff the previous and current commit. For PRs, diff from the merge base. The nightly schedule tests the newest untested eligible default-branch revision and records the tested SHA. The pre-release soak runs on explicit approval of a release candidate and records its exact SHA.

| Tier | Trigger and budget | Execution from a fresh job workspace |
| --- | --- | --- |
| 1 — PR gate | Eligible PR or default-branch update, about 75 s before provisioning overhead | Start backend, wait for readiness, run `seed-pool-c.js`, run `23120242_Load_20261130.js` (10 peak VUs, 70 s), then run `reset-pool-c.js`. |
| 2 — Nightly regression | Eligible default-branch revision, about 4 min of load | Start backend and seed once. Run `23120242_Stress_20261130.js` (140 s), reset, then run `23120242_Spike_20261130.js` (95 s). Reset again at job cleanup. |
| 3 — Pre-release soak | Approved release candidate, about 11 min of load | Start backend and seed. Run `23120242_Endurance_20261130.js` (30 s ramp, 35 VUs for 10 min, 15 s ramp-down), then reset. |

Each job uses an isolated checkout and its own `backend/database.sqlite` on a runner with an available port 3000. Start the backend **before** seeding because startup recreates tables. Run `HW5/scripts/seed-pool-c.js` to create the accounts and the 5,000 single-use orders and regenerate CSV IDs for that database. Run `HW5/scripts/reset-pool-c.js` between scenarios and on failure paths. If readiness, seed, or reset fails, mark the job as a setup failure and stop using that workspace. Preserve diagnostic artifacts and discard the workspace. Retry on a fresh workspace so a restart or an incomplete run cannot contaminate the next measurement.

Export raw k6 NDJSON for Load, Stress and Spike and CSV for Endurance. Use the routines in `HW5/scripts/parse-k6-logs.py` to extract metrics by endpoint name. Its current CLI expects all four exports, so a tier-specific CI adapter should parse only fresh logs from the current job and emit structured counts, failure rates and p95 values. For a complete set, run the existing CLI to reproduce the Markdown report. Archive the raw logs, extracted metrics, runner and tool versions, and commit SHA even when a gate fails.

| Profile | Measured overall p95 / RPS | Initial static endpoint gates |
| --- | --- | --- |
| Load | 24.067 ms / 12.295 | Orders GET: 26.442 ms baseline → p95 < 80 ms. Status PUT: 25.153 ms → p95 < 100 ms. |
| Stress | 907.340 ms / 88.441 | Status PUT: 1,225.508 ms → p95 < 1,500 ms. |
| Spike | 788.184 ms / 100.496 | Status PUT: 1,019.503 ms → p95 < 1,500 ms. Track burst and recovery separately. |
| Endurance | 34.486 ms / 49.850 | Status PUT: 44.829 ms → p95 < 100 ms. Compare hold windows across runs. |

Source: [ground-truth metrics](../results/ground-truth-metrics.md). All four baseline runs measured 0 HTTP failures. Require `http_req_failed < 1%` for the run and for each listed gated endpoint, alongside existing k6 thresholds. These are proposed initial limits. Seed a separate reference history for the CI runner class before using relative drift. The recorded local RPS uses the raw request span, so the CI adapter should use the same denominator for comparisons.

Store the latest five green runs from the protected default branch per profile, endpoint, runner class, fixture and plan revision. Compute the median of those five endpoint p95 values before adding a new eligible run. Until five comparable runs exist, enforce the static SLO and show “baseline warming up.” When current p95 is at least 20% above the median, emit a PR warning with the endpoint, current p95, baseline, and artifact link. A static SLO breach fails the required PR check and blocks merge. Nightly failures alert maintainers, and a failed soak blocks release approval. Also fail a job if a required endpoint was never exercised or the output is incomplete. The shared 1,500 ms cap for Stress and Spike serves as an absolute bound. The rolling comparisons remain separate because the profiles have different tails.

The reference GitHub Actions excerpt below shows Tier 1 path filtering, fixture setup, execution and artifact capture. In the proposed workflow, the comparison step consumes the captured exit status and the structured metrics adapter output. The nightly and release entry points reuse the same lifecycle with their respective commands. See [Grafana's k6 setup action](https://github.com/grafana/setup-k6-action).

```yaml
name: Pool C PR gate
on: [pull_request]
permissions:
  contents: read
jobs:
  pool-c:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
        with:
          fetch-depth: 0
      - id: paths
        env:
          BASE: ${{ github.event.pull_request.base.sha }}
        run: |
          git diff --name-only "$BASE"...HEAD > changed-paths.txt
          if grep -Eq '^(backend/(server\.js|database\.js|package\.json)$|HW5/test-plans/)' changed-paths.txt; then
            echo 'run=true' >> "$GITHUB_OUTPUT"
          else
            echo 'run=false' >> "$GITHUB_OUTPUT"
            echo 'Pool C skipped: no performance-critical paths' >> "$GITHUB_STEP_SUMMARY"
          fi
      - if: steps.paths.outputs.run == 'true'
        uses: actions/setup-node@v4
        with:
          node-version: '22.23.5'
      - if: steps.paths.outputs.run == 'true'
        uses: grafana/setup-k6-action@v1
        with:
          k6-version: '2.2.0'
      - if: steps.paths.outputs.run == 'true'
        run: |
          mkdir -p HW5/results/raw-logs HW5/results/html-reports perf-artifacts
          npm ci --prefix backend
          (cd backend && exec node server.js) > perf-artifacts/backend.log 2>&1 &
          backend_pid=$!
          seeded=false
          cleanup() {
            status=$?
            if [[ "$seeded" == true ]]; then
              node HW5/scripts/reset-pool-c.js || status=1
            fi
            kill "$backend_pid" 2>/dev/null || true
            exit "$status"
          }
          trap cleanup EXIT
          curl -fsS --retry 20 --retry-connrefused --retry-delay 1 \
            --max-time 2 http://localhost:3000/api/products -o /dev/null
          node HW5/scripts/seed-pool-c.js
          seeded=true
          k6_status=0
          k6 run --out json=perf-artifacts/load.ndjson \
            HW5/test-plans/23120242_Load_20261130.js || k6_status=$?
          printf '%s\n' "$k6_status" > perf-artifacts/k6-exit-code.txt
          cp HW5/results/html-reports/23120242_Load_20261130_summary.txt perf-artifacts/
          python3 - <<'PYTHON' > perf-artifacts/load-metrics.md
          from pathlib import Path
          from runpy import run_path

          parser = run_path("HW5/scripts/parse-k6-logs.py")
          parser["analyze"](Path("perf-artifacts/load.ndjson"))
          PYTHON
          # The production gate consumes structured endpoint metrics and rolling history.
          exit "$k6_status"
      - if: always() && steps.paths.outputs.run == 'true'
        uses: actions/upload-artifact@v4
        with:
          name: pool-c-load-${{ github.sha }}
          path: perf-artifacts/
```

### 5.2 T31 — Pipeline flowchart

```mermaid
flowchart TD
    A["Git commit or PR update"] --> B{"Performance-critical path changed?"}
    B -->|No| C["Skip load and report successful PR check"]
    B -->|Yes| D["Select PR gate or queue eligible revision for nightly"]
    R["Approved pre-release revision"] --> D
    D --> E["Isolated checkout and SQLite: start backend, wait, seed Pool C"]
    E --> F["Execute tiered k6 plan and reset between scenarios"]
    F --> G["Extract fresh endpoint metrics via parse-k6-logs.py"]
    G --> H["Archive artifacts and compare static SLOs and rolling p95"]
    H -->|SLO breach or invalid run| I["Fail required PR check or alert nightly/release"]
    H -->|"SLO passes, p95 drifts by at least 20%"| J["Warn with endpoint and baseline in PR or run summary"]
    H -->|SLO passes and drift below 20%| K["Report green status"]
    J --> L["Store eligible default-branch result in baseline history"]
    K --> L
```

### 5.3 T31 — Trade-off analysis

| Trade-off | Risk | Engineering decision |
| --- | --- | --- |
| CI compute and PR feedback vs deeper tests | Running all profiles on every changed commit raises compute and delays feedback, but Load can miss saturation and long-running effects. | Use about 75 s of PR feedback for relevant changes. Move high contention and recovery to nightly, and trend CPU/RSS under the sustained profile before a release. |
| Shared cloud vs dedicated runners | Shared runner disk I/O jitter can inflate SQLite tail latency. Dedicated runners cost more and need maintenance. | Keep a baseline per runner class. Use shared runners for the PR gate and prefer dedicated runners for nightly and soak. Allow one confirmation retry on a fresh same-class runner for an isolated latency breach, retain both attempts, and block on a confirmed breach. A first breach keeps the check pending until confirmation. Investigate functional or repeatable HTTP failures directly. |
| Tight vs loose p95 thresholds | Tight gates can flag Node.js/V8 GC spikes as regressions. Loose gates can hide slower queries. | Use endpoint-level static limits for blocking, a 20% rolling warning to surface gradual drift, and separate Stress and Spike histories. Log resource and event-loop timings for suspected noise. |
| Stateful database vs reset and isolation | Accumulated products and checkout orders change payload size and write paths. Unreset status transitions and lockout counters can create false failures. | Use a fresh SQLite database per job, seed after startup, and require `reset-pool-c.js` after and between profiles. Never share the database file or run overlapping profiles on the same backend. Record cleanup failures and discard the contaminated workspace. |

---

## 6. Agent Skill

- **Skill Location:** `HW5/skills/SKILLS.md`
- **Skill Demo Video (YouTube):** `https://youtu.be/bGb9Ek5z0MM`
