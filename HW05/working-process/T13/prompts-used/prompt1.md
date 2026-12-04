
Follow `eshop-sut-for-HWork/AGENTS.md` and `eshop-sut-for-HWork/HW5/skills/SKILLS.md` strictly. We are executing Task T13 (Step 1 of 4: Load Test Plan Design).

Design and implement the **Load Test** k6 script at `HW5/test-plans/23120242_Load_20261130.js` for **Workflow 4 (Web Admin — Pool C)** against `http://localhost:3000`.

### Requirements & Data Constraints:
1. **Data-Driven CSV Loading (`k6/data` SharedArray):**
   - Load `HW5/test-plans/data/admins.csv` (30 admin accounts: `email,password,name`). Assign accounts round-robin via `admins[(__VU - 1) % admins.length]`.
   - Load `HW5/test-plans/data/admin_products.csv` (50 product templates: `name,price,description,imageUrl,category_id`).
   - Load `HW5/test-plans/data/admin_orders.csv` (100 pending orders: `order_id,initial_status,next_status`).
2. **End-to-End Admin Workflow (covering all 3 required endpoint groups):**
   - **Group 1 — Auth-heavy (`FR-02`, `FR-12`):** `POST /api/login` using the assigned admin credentials; extract JWT `token` and verify HTTP 200 + `role === 'admin'`.
   - **Group 2 — Read-heavy (`FR-13`, `FR-15`, `FR-18`):**
     - `GET /api/admin/users` (Admin access & user overview check)
     - `GET /api/products` (Catalog listing)
     - `GET /api/admin/orders` (System-wide order dashboard query — heavy `LEFT JOIN` query in `server.js`)
   - **Group 3 — Transactional (`FR-15`, `FR-18`):**
     - `POST /api/products` creating a new product from `admin_products.csv` (append `_${__VU}_${__ITER}` to `name` for uniqueness).
     - `PUT /api/admin/orders/:id/status` updating `status` from `pending` to `confirmed`. Use `orders[exec.scenario.iterationInTest]` and guard with `if (exec.scenario.iterationInTest < orders.length)` so no order is transitioned twice (preventing false `400 Invalid state transition` errors).
3. **Load Profile & Realism:**
   - Use `stages`: 15s ramp-up to `10 VUs`, 45s sustained at `10 VUs`, 10s ramp-down to `0 VUs` (total 70s, keeping total iterations safely under 100).
   - Add realistic admin think-time (`sleep(Math.random() * 1 + 1.5)`, i.e., 1.5s–2.5s) between functional groups, tagged with k6 `group()` blocks.
   - Set thresholds: `http_req_duration: ['p(95)<500']`, `http_req_failed: ['rate<0.01']`.
4. **Distinct Report View #1 (Aggregate Summary Table):**
   - Implement `handleSummary(data)` to print a clean console summary AND write an Aggregate Summary text report to `HW5/results/html-reports/23120242_Load_20261130_summary.txt`.

Do NOT create Stress or Spike scripts yet. Complete only the Load test script, log the prompt, and commit this step.