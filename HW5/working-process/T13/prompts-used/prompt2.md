
Follow `eshop-sut-for-HWork/AGENTS.md` and `eshop-sut-for-HWork/HW5/skills/SKILLS.md` strictly. We are executing Task T13 (Step 2 of 4: Stress Test Plan Design).

Design and implement the **Stress Test** k6 script at `HW5/test-plans/23120242_Stress_20261130.js` reusing the exact same Pool C Admin E2E workflow (`POST /api/login` -> `GET /api/admin/users` -> `GET /api/products` -> `GET /api/admin/orders` -> `POST /api/products` -> `PUT /api/admin/orders/:id/status`) and the 3 CSV files in `HW5/test-plans/data/`.

### Specific Stress Test Requirements:
1. **Step-Load Stages (Escalating beyond normal capacity to find SQLite/Node.js bottlenecks):**
   - Stage 1: 20s ramp-up to `15 VUs` (warm-up)
   - Stage 2: 30s ramp-up to `30 VUs` (moderate load — matches 30 seeded admins)
   - Stage 3: 30s ramp-up to `60 VUs` (high contention — 2 VUs per admin account, heavy SQLite `LEFT JOIN` & write lock pressure)
   - Stage 4: 30s ramp-up to `90 VUs` (extreme stress peak)
   - Stage 5: 20s hold at `90 VUs`, followed by 10s ramp-down to `0 VUs` (total 140s).
   - Compress admin think-time to `0.5s–1.0s` (`sleep(Math.random() * 0.5 + 0.5)`).
2. **Multi-Cycle Order State Transition Logic (Critical for >100 iterations):**
   - Since `admin_orders.csv` has 100 `pending` orders and Stress test will exceed 100 iterations, compute `const iter = exec.scenario.iterationInTest; const orderIdx = iter % orders.length; const cycle = Math.floor(iter / orders.length);`.
   - Map valid state machine transitions in `server.js`: `cycle === 0 ? 'confirmed' : (cycle === 1 ? 'shipping' : (cycle === 2 ? 'delivered' : null))`. Only execute `PUT /api/admin/orders/:id/status` when `targetStatus !== null` so all up to 300 transitions remain valid according to FR-10.
3. **Stress Thresholds & Distinct Report View #2 (Structured JSON Metrics Report):**
   - Set thresholds: `http_req_duration: ['p(95)<1500']`, `http_req_failed: ['rate<0.05']`.
   - Implement `handleSummary(data)` to export a structured JSON summary report to `HW5/results/html-reports/23120242_Stress_20261130_summary.json` (and note in header comments the CLI command using `K6_WEB_DASHBOARD=true K6_WEB_DASHBOARD_EXPORT=HW5/results/html-reports/23120242_Stress_20261130.html` for HTML dashboard generation).

Do NOT create the Spike script yet. Complete only the Stress test script, log the prompt, and commit this step.