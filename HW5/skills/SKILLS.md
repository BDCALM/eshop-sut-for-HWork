---
name: hw05-eshop-performance-testing
description: End-to-end k6 performance testing, test script generation, SQLite database state reset, and raw execution log analysis skill for EShop SUT (HW05 - Workflow 4: Admin Pool C) running on Antigravity.
---

# SKILLS.md — Coding Agent Instructions for HW05 (Performance Testing)

This skill defines the workflow, constraints, and mandatory automation rules for executing **Homework 05 (Performance Testing)** on the **EShop System Under Test (SUT)**. Read this alongside the root `AGENTS.md` (general SUT rules) before executing any task. Note that the root `README.md` is the SUT's System Requirements Specification (SRS), not the HW05 deliverable README.

---

## 1. Environment & Tooling Profile

- **IDE / Coding Agent Environment:** Antigravity
- **Primary AI Models:** Gemini 4 Hydrogen / Gemini 4 Neon (record the active model name accurately in every log entry)
- **Performance Testing Engine:** **k6** (JavaScript test scripts `.js`; qualifies for the k6 bonus track in HW05)
- **Target Workflow:** **Workflow 4 — Web Admin Operations (Pool C)** against `http://localhost:3000/api`
- **Host OS Context:** Windows (PowerShell) local environment (`eshop-sut-for-HWork`)

---

## 2. Mandatory Automation Rules (Non-Negotiable)

### Rule 1: Automatic Prompt Logging (`HW5/working-process/prompt-log.md`)
- **After EVERY prompt** (unless the user explicitly instructs otherwise), append a structured log entry to `HW5/docs/prompt-log.md` (create the file if it does not exist).
- Each entry must strictly follow the **HW05 AI Audit Report** format:
  ```markdown
  ### Interaction #<N>
  - **AI Tool:** Antigravity (Model: <Gemini 4 Hydrogen | Gemini 4 Neon>)
  - **Date & Time:** <YYYY-MM-DD HH:MM:SS>
  - **Prompt:**
    > <Exact user prompt>
  - **AI Output:**
    <Concise summary of actions taken, files created/modified, and key outputs>
  ---
  ```

### Rule 2: Automatic Git Commit & Commit Log Export (`HW5/docs/git-commit-log.txt`)
- **After EVERY completed task or milestone** (unless the user explicitly says `"không git add, git commit"` or `"do not git add, git commit"`):
  1. Stage only HW05 deliverables (never stage `.env`, `.env.local`, SQLite binary changes, or unintended SUT source modifications):
     ```powershell
     git add HW5/
     ```
  2. Commit with an atomic, descriptive message referencing the task ID (e.g., `git commit -m "HW05 [T13]: Generate k6 Load test script for Admin Pool C"`).
  3. Immediately export the updated commit history to `HW5/docs/git-commit-log.txt` (relative to the repository root `eshop-sut-for-HWork`):
     ```powershell
     git log --stat > HW5/docs/git-commit-log.txt
     ```
  4. Stage and amend/commit `HW5/docs/git-commit-log.txt` so the file always stays synchronized with `HEAD`:
     ```powershell
     git add HW5/docs/git-commit-log.txt
     git commit --amend --no-edit
     ```

---

## 3. Workspace & Directory Structure (`HW5/`)

All Homework 05 artifacts must be organized inside `HW5/` within `eshop-sut-for-HWork`:

```text
eshop-sut-for-HWork/
└── HW5/
    ├── README.md                        # HW05 self-assessment table & test summary
    ├── SKILLS.md                        # This skill definition
    ├── docs/
    │   ├── report.md                    # Main report (Tasks 1, 2, 3)
    │   ├── ai-audit-report.md           # AI Critique (200-300 words) + Audit Log
    │   ├── prompt-log.md                # Auto-generated interaction log (Rule 1)
    │   └── git-commit-log.txt           # Auto-exported git log (Rule 2)
    ├── test-plans/
    │   ├── data/
    │   │   ├── admins.csv               # Seeded admin credentials (email,password)
    │   │   ├── admin_products.csv       # Product payloads for FR-15
    │   │   └── admin_orders.csv         # Target order IDs & valid state transitions for FR-18
    │   ├── <StudentID>_Load_<YYYYMMDD>.js
    │   ├── <StudentID>_Stress_<YYYYMMDD>.js
    │   └── <StudentID>_Spike_<YYYYMMDD>.js
    ├── results/
    │   ├── raw-logs/                    # Full raw k6 logs (.json / .csv) for Load, Stress, Spike, Endurance
    │   └── html-reports/                # 3 distinct k6 report outputs / HTML dashboards
    └── evidence/
        ├── hardware/                    # Hostname-verified dxdiag / systeminfo screenshots
        ├── monitoring/                  # k6 + Windows Task Manager (Node.js process) screenshots
        └── issues/                      # GitHub Issue screenshots for discovered defects
```

---

## 4. SUT Implementation Facts (`backend/server.js`) — Workflow 4 (Pool C)

The backend is a single-file Express + SQLite application (`backend/server.js`) on port `3000`. Use these exact implementation behaviors when writing **k6** scripts and analyzing results:

### 4.1 End-to-End Virtual User Flow
1. **Auth-Heavy (`FR-02`, `FR-12`):**
   - `POST /api/login` with `Content-Type: application/json` and body `{"email": "...", "password": "..."}`.
   - Returns HTTP `200` with `{"message": "Login successful", "token": "<JWT>", "user": {...}}`.
   - Pass `Authorization: Bearer ${token}` on authenticated requests.
   - **Actual Lockout Implementation Bug/Quirk in `server.js`:** On failed login, `server.js` increments `login_attempts` by **+2** (`user.login_attempts + 2`) instead of +1, and locks the account (`locked_until = now + 180000ms`, i.e., **3 minutes**, returning HTTP `403`) once `newAttempts >= 3` (meaning **2 failed attempts** trigger a 3-minute lock, not 3 attempts for 30s). Use 20–50 seeded admin accounts in `admins.csv` to prevent cascading `403` lockouts.
2. **Read-Heavy (`FR-13`, `FR-15`, `FR-18`):**
   - `GET /api/admin/orders` (requires `Authorization: Bearer <token>`; returns all orders joined with `users.name`, backing `FR-13` Dashboard and `FR-18` Order List).
   - `GET /api/products` (public endpoint returning all products for `FR-15`).
   - `GET /api/admin/users` (requires `Authorization: Bearer <token>`; returns all users for `FR-19`).
3. **Transactional (`FR-15`, `FR-18`):**
   - `POST /api/products` (note: in `server.js`, this route does not enforce `authenticateToken` or `admin` role, though the k6 script should still send the `Authorization` header per spec) with JSON `{"name": "...", "price": 100000, "description": "...", "imageUrl": "...", "category_id": 1}`. Append a unique suffix (e.g., `${__VU}_${__ITER}_${Date.now()}`) to `name` to keep test records identifiable.
   - `PUT /api/admin/orders/${orderId}/status` (requires `Authorization: Bearer <token>`) with JSON `{"status": "<next_status>"}`.
   - **Actual State-Machine Implementation in `server.js`:** Allowed transitions are `pending -> confirmed|canceled`, `confirmed -> shipping|canceled`, `shipping -> delivered`, plus an intentional bug `canceled -> delivered`. Any other transition returns HTTP `400` (`Invalid state transition...`). Ensure k6 either creates fresh orders/resets order statuses or reads current status before transitioning so HTTP `400` is not miscounted as a server crash.

### 4.2 SUT Preservation Rules
- **Do NOT fix intentional bugs** in `backend/server.js` or `backend/database.js` (e.g., `+2` login attempt increment, `180s` lockout, `canceled -> delivered` transition, missing role check on `/api/admin/*`, or SQLite single-writer contention). Log them as findings/issues instead.

---

## 5. Reusable k6 Skill Procedures

### Procedure A: Designing & Reviewing k6 Test Scripts (Task 1)
When generating or refining `Load`, `Stress`, `Spike`, or `Endurance` k6 scripts:
1. **Filename Convention:** Enforce `{StudentID}_{ScenarioType}_{YYYYMMDD}.js` (e.g., `<StudentID>_Load_20261101.js`).
2. **Data Parameterization (`SharedArray` + `papaparse`):** Load `admins.csv`, `admin_products.csv`, and `admin_orders.csv` via k6 `SharedArray` in the `init` context so memory is shared across VUs.
3. **Scenario Configurations (`export const options`):**
   - **Load:** Steady moderate VUs (e.g., `10–20 VUs` ramping up smoothly over `30s`, holding `2–3m`, ramping down `30s`) with realistic `sleep()` think-times (`1–3s`).
   - **Stress:** Multi-stage ramping (`ramping-vus`) pushing beyond normal capacity (e.g., `20 -> 50 -> 100 -> 150 VUs`) to expose SQLite `SQLITE_BUSY` / event-loop latency degradation.
   - **Spike:** Sudden burst (`10 VUs -> 150 VUs` within `5–10s`, holding briefly, dropping back to `10 VUs`) to measure recovery time and error spikes.
   - **Endurance (Soak):** Sustained load for `10–15 minutes` to empirically determine max stable RPS and Node.js RAM/CPU ceiling.
4. **Three Distinct k6 Report Views (Requirement):** Across `Load`, `Stress`, and `Spike`, configure **three non-repeating output/report formats**:
   - e.g., **Load:** k6 built-in Web Dashboard (`K6_WEB_DASHBOARD=true K6_WEB_DASHBOARD_EXPORT=HW5/results/html-reports/load-report.html`) + raw `--out json=...`
   - e.g., **Stress:** `handleSummary()` generating custom HTML summary (`k6-reporter` or custom template) + raw `--out csv=...`
   - e.g., **Spike:** `handleSummary()` generating structured JSON/Text breakdown (`textSummary` + JSON metrics file) + raw `--out json=...`
5. **Checks & Thresholds:** Use `check()` verifying HTTP `200` and valid JSON properties (`token`, `id`, `message`), and define explicit `thresholds` (`http_req_duration: ['p(95)<500']`, `http_req_failed: ['rate<0.05']`).

### Procedure B: SQLite State Reset Between Runs
Between `Load`, `Stress`, `Spike`, and `Endurance` runs:
1. Do not run `node backend/database.js` blindly unless performing a full DB re-seed.
2. Execute targeted SQLite cleanup on `backend/eshop.db` (via Node script or `sqlite3`) to:
   - Reset lockouts: `UPDATE users SET login_attempts = 0, locked_until = NULL WHERE role = 'admin';`
   - Remove synthetic test products created during `POST /api/products` runs.
   - Reset target test orders in `orders` back to `'pending'` so `PUT /api/admin/orders/:id/status` transitions remain valid across repeated iterations.

### Procedure C: Raw Log Analysis & Misinterpretation Audit (Task 2)
When analyzing raw k6 `.json` / `.csv` output logs:
1. Compute exact per-endpoint and overall metrics directly from raw data points (`http_req_duration`, `http_reqs`, `http_req_failed`, `checks`), separating `403` lockout/auth responses and `400` invalid state transitions from `500` (`SQLITE_BUSY` / database errors).
2. Cross-check AI-generated claims against raw k6 timestamps/values to document exact misinterpretations in `HW5/docs/report.md`.
3. Evaluate proposed backend optimizations against `backend/server.js` and `backend/database.js` (e.g., enabling SQLite `PRAGMA journal_mode = WAL;` and adding indexes on `orders(user_id)` / `orders(status)` are **feasible**; proposing Redis cluster sharding or PostgreSQL read-replicas without changing the SUT's monolithic SQLite architecture are **out-of-scope / hallucinated** for this SUT).