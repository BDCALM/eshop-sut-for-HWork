# T26 — Initial AI analysis of Workflow 4

This is the AI interpretation to review in T27. The claims below use the four current raw exports, the [ground-truth computation](../results/ground-truth-metrics.md), and the Load, Stress, Spike and Endurance summaries. The [150-point trace sample](../results/raw-logs/sampled_raw_traces.ndjson) supports spot checks. Use the full exports for rates and percentiles.

| Run | HTTP requests | Observed RPS | Overall p95 (ms) | HTTP failures |
| --- | ---: | ---: | ---: | ---: |
| Load | 894 | 12.295 | 24.067 | 0 |
| Stress | 12,498 | 88.441 | 907.340 | 0 |
| Spike | 9,624 | 100.496 | 788.184 | 0 |
| Endurance | 32,303 | 49.850 | 34.486 | 0 |

All 55,319 requests returned HTTP 200. The sample therefore contains peak-window points only. The separate failed Load attempt discussed in the prompt log is outside these four exports. Keep it separate as a setup failure. RPS here uses the first-to-last HTTP request timestamp span, which explains small differences from the k6 summary. Endurance's 35-VU hold observed 50.83–55.15 RPS per minute. This measures sustained throughput at the tested profile. CPU, RAM and the maximum sustainable RPS require separate evidence.

## Endpoint findings and proposed thresholds

Each p95 value is in milliseconds. Apply the first threshold pair to Load and Endurance and the second to Stress and Spike as separate regression gates. Latency limits round up from the observed baseline to allow for run-to-run variation. Error-rate limits are proposed acceptance criteria and should be revisited after repeat runs. For the 35 Endurance login samples, a single error already exceeds 1%.

| Endpoint and coverage | Load / Stress / Spike / Endurance p95 | Interpretation | Load/Endurance p95 / error | Stress/Spike p95 / error |
| --- | --- | --- | --- | --- |
| `POST /api/login` (FR-02, FR-12) | 13.325 / 723.424 / 614.662 / 13.012 | Tail latency grows under contention. Endurance made 35 login calls and reused sessions on later iterations, so its login mix differs. | <50 ms / <1% | <950 ms / <2% |
| `GET /api/users/me` (FR-12, session check) | — / — / — / 28.212 | Endurance recorded 5,294 successful session checks. Evidence for burst latency on this route is unavailable. | <60 ms / <1% | Provisional <950 ms / <2% if added to those profiles |
| `GET /api/admin/users` (FR-19 workflow read) | 8.343 / 768.478 / 632.521 / 22.422 | A simple list also slowed under contention, so the joined orders query alone cannot explain the run-wide latency rise. | <50 ms / <1% | <1,000 ms / <2% |
| `GET /api/products` (FR-15) | 2.948 / 805.796 / 606.221 / 32.701 | Catalog reads slow at higher load. Product creation grows the returned data during each run, so measure row and byte counts before attributing the change. | <75 ms / <1% | <1,050 ms / <2% |
| `GET /api/admin/orders` (FR-13, FR-18) | 26.442 / 876.568 / 656.686 / 36.169 | The endpoint returns a full joined list. Query work and response serialization are plausible contributors and need separate timing. | <80 ms / <1% | <1,100 ms / <2% |
| `POST /api/products` (FR-15) | 25.005 / 853.670 / 673.882 / 32.034 | Inserts show a substantial tail increase under Stress and Spike. HTTP latency alone does not locate the delay inside SQLite. | <80 ms / <1% | <1,100 ms / <2% |
| `PUT /api/admin/orders/:id/status` (FR-18) | 25.153 / 1,225.508 / 1,019.503 / 44.829 | Highest p95 in Stress and Spike. One sampled Spike request at 19:19:30 +07:00 took 477.995 ms and returned 200. The handler also ignores the update callback error, so HTTP 200 does not establish persisted state. | <100 ms / <1% | <1,500 ms / <2% |
| `POST /api/checkout` (Endurance fallback) | — / — / — / 48.018 | Added 329 requests after the ordered fixture pool was exhausted. Compare the final hold minute with earlier minutes in light of this workload change. | <100 ms / <1% | Establish baseline if added |

Use stable k6 `name` tags for the proposed gates. For example, a Load or Endurance order-list gate would use `http_req_duration{name:GET /api/admin/orders}` with `p(95)<80` and `http_req_failed{name:GET /api/admin/orders}` with `rate<0.01`. Keep correctness checks separate from HTTP failures. In particular, add persisted-state verification for order updates outside the timed transaction so it does not change the traffic mix.

## T28 — Optimization candidates to validate

Use the same fixtures, script revision, stages and reset procedure for repeated before/after runs. Keep latency, status counts and response correctness together when comparing them.

1. **Paginate the orders dashboard.** Use keyset pagination on the existing order ID and select only displayed columns. If FR-13 totals are needed, fetch aggregates separately so a partial list does not change dashboard numbers. Measure response bytes and query/serialization time. Inspect the current plan before adding join or sorting indexes since the IDs are already primary keys.
2. **Bound catalog and admin user reads.** Add pagination and field projection where the UI can request it. Track returned rows and bytes under Stress, where even the simple user list reached 768.478 ms p95.
3. **Index the login lookup and reduce redundant writes.** Evaluate an index on `users(email)` using `EXPLAIN QUERY PLAN`. Check duplicates before choosing a unique index. On successful login, clear lockout state only when a reset is needed and preserve the existing authorization semantics.
4. **Make order transitions atomic and surface write failures.** Use a conditional update with the expected previous status in the predicate, then distinguish a missing order, an invalid transition and a database failure. Measure whether eliminating the normal-path separate select reduces tail latency and verify the resulting state.
5. **Evaluate SQLite WAL and write contention.** Compare journal modes on the same local workload with appropriate handling of busy responses. Record lock waits, `SQLITE_BUSY`, and write latency. WAL can improve read/write overlap, while SQLite still serializes writers.
6. **Instrument queue, query and serialization time.** Measure event-loop delay and backend CPU/RSS alongside route phase timings, then repeat Stress and Endurance. This tests whether the rise across reads and writes is dominated by the event loop, the database queue, serialization or a combination.

Implementation references: [server.js](../../backend/server.js) and [database.js](../../backend/database.js).
