# T13 — Pool C performance test plan design

## Workflow and workload

Each iteration selects an admin with `(__VU - 1) % admins.length`, logs in and checks for an admin role and a token. It then requests the users list, product catalog and joined orders dashboard before creating a product and attempting an order transition. An unsuccessful login stops the iteration, avoiding misleading downstream authentication errors.

| Required group | API calls | Purpose |
| --- | --- | --- |
| Auth-heavy (FR-02, FR-12) | `POST /api/login` | Measure authentication and validate the admin session. |
| Read-heavy (FR-13, FR-15, FR-18) | `GET /api/admin/users`, `GET /api/products`, `GET /api/admin/orders` | Exercise admin overview, catalog and the system-wide orders LEFT JOIN. |
| Transactional (FR-15, FR-18) | `POST /api/products`, `PUT /api/admin/orders/:id/status` | Exercise product insertion and the order state machine. |

## Profile comparison and rationale

| Parameter | Load | Stress | Spike |
| --- | --- | --- | --- |
| VUs and stages | 15s ramp to 10, 45s at 10, 10s ramp to 0; 70s total | 20s to 15, 30s to 30, 30s to 60, 30s to 90, 20s at 90, 10s to 0; 140s total | Immediately to 5, 15s at 5, 10s to 100, 30s at 100, 15s to 5, 20s at 5, 5s to 0; 95s total |
| Engineering purpose | Moderate baseline and steady-state response | Increasing contention to expose bottlenecks; beyond 30 VUs accounts are shared | Abrupt burst and recovery; compare time windows in raw data |
| Think-time between groups | 1.5–2.5s | 0.5–1s | 0.2–0.5s |
| Rationale | Simulates slower routine admin actions | Drives more frequent reads and writes | Increases request pressure during the surge |
| Thresholds | HTTP duration p95 < 500ms; failed rate < 1% | p95 < 1500ms; failed rate < 5% | p95 < 2000ms; failed rate < 10% |
| Threshold rationale | Strict baseline objective | More tolerant exploratory stress limits | More tolerant short-burst limits |
| Summary view | Aggregate text table | Structured JSON metrics; optional k6 HTML dashboard | Per-group duration and status tables in Markdown and HTML |

These thresholds are proposed test criteria, not measured capacity or guaranteed service objectives. HTTP failure rate is k6's HTTP classification; check failures should also be inspected. Duration is request duration, not the whole workflow including think-time.

## Data and order transitions

The three CSVs are parsed with PapaParse into k6 `SharedArray` instances. Thirty admins support the round-robin mapping; 50 product templates provide realistic payloads with valid categories, numeric prices and a VU/iteration suffix. The Pool C product name prefix allows the reset script to remove test-created products. The 100 order IDs identify the seeded pending orders.

Load assigns each of its first 100 global iterations a different pending order and skips later order updates; its duration and pacing do **not** guarantee fewer than 100 iterations. Stress and Spike map the first 100 iterations to `confirmed`, the next 100 to `shipping`, and the next 100 to `delivered`, then skip order updates. This mapping does not serialize requests: a later cycle may reach an order before an earlier request completes, or an earlier login/update may fail. Resulting HTTP 400s are workload/state artifacts to investigate, not automatically server failures. Reset the database between scenarios, and inspect status codes and raw samples before attributing errors to capacity.

The Spike summary aggregates individual request durations and response status counts by group over the entire run. Its group metrics do not show a time series; use `--out json=HW5/results/raw-logs/23120242_Spike_20261130.json` and analyze timestamps to assess burst degradation and recovery.

## Dry-run verification — 2026-12-01

The original backend was not listening. A temporary copy of `server.js` and `database.js` was started on localhost with an isolated SQLite database because backend startup recreates the database tables. The isolated database was seeded and its order CSV matched the repository CSV. `GET /api/products` returned HTTP 200. Each actual plan was run from the project root with `k6 run --vus 1 --iterations 1`, with the isolated Pool C reset between runs.

| Plan | Completed iterations | HTTP requests | Checks passed | Result |
| --- | ---: | ---: | ---: | --- |
| Load | 1 | 6 | 12/12 | Passed |
| Stress | 1 | 6 | 12/12 | Passed |
| Spike | 1 | 6 | 12/12 | Passed |

The first Spike smoke run exposed an unsupported top-level `startVUs`; replacing it with an immediate zero-second stage to 5 VUs removed the warning in the repeat run. Stress and Spike check counts were verified from raw k6 samples. After the checks, the isolated database and the workspace Pool C database were reset using their respective `reset-pool-c.js` scripts, and the temporary server was stopped. The workspace reset reported 30 admins and 100 orders reset, and zero test products removed.

A single iteration validates parsing, connectivity and the functional path only. It does not validate full-duration load capacity, burst recovery, or concurrency-safe state transitions. Summary output paths are relative to the project root; generated smoke reports are not performance results.
