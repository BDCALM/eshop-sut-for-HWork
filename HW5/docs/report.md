# HW05 – Performance Testing Report

- **Student ID:** `23120242`
- **Full Name:** `Nguyễn Văn Bình Dương`
- **SUT:** EShop (`backend/` REST API on `http://localhost:3000`)
- **Tool:** K6
- **GitHub Repository:** `https://github.com/BDCALM/eshop-sut-for-HWork`
- **Demo Video (Unlisted YouTube):** `https://youtu.be/usUUr4DLP-c`

---

## 1. Environment & Hardware Specification

- **Hardware Screenshot:** `../evidence/hardware/`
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

| Endpoint Group | Selected Endpoints | Justification |
| --- | --- | --- |
| Auth-heavy | | |
| Read-heavy | | |
| Transactional | | |

- **CSV Data Files (`../test-plans/data/`):**
  - `users.csv`
  - `products.csv`
  - `orders.csv`

---

## 3. Task 1 — AI-Assisted Test Design & Execution

### 3.1 Scenario Parameters & Report Views

| Scenario | Test Plan Filename | Virtual Users (Threads) | Ramp-up | Duration / Loops | Think Time | Listener / Report View (Unique) |
| --- | --- | --- | --- | --- | --- | --- |
| Load | `<StudentID>_Load_<YYYYMMDD>.jmx` | | | | | |
| Stress | `<StudentID>_Stress_<YYYYMMDD>.jmx` | | | | | |
| Spike | `<StudentID>_Spike_<YYYYMMDD>.jmx` | | | | | |

### 3.2 Human Review & Fixes (AI-Generated Test Plans)

**Load order-update starvation.** The original 100-order pool was exhausted during an estimated 135–145 iterations. The profile provides approximately 575 VU-seconds and two sleeps average four seconds per iteration, so about 26–31% of those iterations could skip the order PUT. Actual counts depend on response times. The AI sized the pool without comparing it to the workload estimate. The reviewed plan uses 5,000 unique orders while preserving the profile.

**Stress and Spike transition race and exhaustion.** The original scripts reused each of 100 orders in three global iteration cycles. Concurrent iterations can reach the API out of sequence, producing 400 responses when an earlier transition has not completed or failed. Updates also stopped after iteration 300. The AI assumed iteration assignment implied request completion order and underestimated iteration volume. The reviewed scripts assign each iteration one distinct order with its own valid initial and next status. A guard records skipped updates if 5,000 orders are exhausted. Actual exhaustion must be assessed from run metrics.

**External runtime dependency.** The HTTPS PapaParse import made initialization dependent on the remote host. The AI used CDN boilerplate without accounting for offline execution. PapaParse 5.1.1 is now vendored locally and imported by each plan.

| Concern | AI-generated baseline | Human-reviewed version |
| --- | --- | --- |
| Load order pool | 100 pending orders | 5,000 single-use orders |
| Stress and Spike transitions | Three cycles over shared orders, followed by skips | Disjoint orders seeded in three valid states |
| CSV parser | Remote HTTPS import | Local pinned PapaParse module |

The 5,000 records divide into 1,667 pending, 1,667 confirmed and 1,666 shipping orders. Reset restores each original state. One-iteration smoke runs passed all 12 checks per plan against an isolated backend. Full-load capacity and the number of iterations remain to be measured.

### 3.3 Execution Results & Resource Monitoring

- **Account Lockout Reset Procedure (if triggered):**
- **Load Test:** Raw `.jtl` (`../results/raw-logs/`), HTML report (`../results/html-reports/`), Screenshot (`../evidence/monitoring/`)
- **Stress Test:** Raw `.jtl` (`../results/raw-logs/`), HTML report (`../results/html-reports/`), Screenshot (`../evidence/monitoring/`)
- **Spike Test:** Raw `.jtl` (`../results/raw-logs/`), HTML report (`../results/html-reports/`), Screenshot (`../evidence/monitoring/`)

### 3.4 Endurance / Soak Test Threshold

- **Test Duration:** 10–15 minutes
- **Maximum Stable RPS:**
- **Memory / CPU Ceiling:**
- **Observations:**

### 3.5 Issues & Bugs Logged

- Links and screenshots in `../evidence/issues/`.

---

## 4. Task 2 — AI Analysis & Misinterpretation Hunt

### 4.1 AI Raw Analysis Summary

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

### 5.1 Architecture & Flowchart

```mermaid
flowchart TD
    A[Git Commit / PR] --> B{Relevant Backend/DB Change?}
    B -- No --> C[Skip Perf Test]
    B -- Yes --> D[Run Smoke / Load Perf Test]
    D --> E{p95 Regression > Threshold?}
    E -- Yes --> F[Flag PR & Notify]
    E -- No --> G[Pass & Archive Baseline]
```

### 5.2 Trade-offs (Cost, False Alarms, Environment Noise)

---

## 6. Agent Skill

- **Skill Location:** `HW5/skills/SKILLS.md`
- **Skill Demo Video (YouTube):** `https://youtu.be/bGb9Ek5z0MM`
