Vital rule: write the latest log/interaction at the first lines of the file

### Interaction #3
- **AI Tool:** Codex (Model: GPT-6)
- **Date & Time:** 2026-11-30 22:37:12
- **Prompt:**
  > Ok i allow you to commit the admins.csv (since the system can not be manipulated, it is useless).
  > Also, commit the report.md, evidence/hardware/hardware-info.png, checklist.md please
- **AI Output:** Staged the four explicitly requested HW05 files and updated the required audit and commit logs; excluded the SQLite binary.
---

### Interaction #2
- **AI Tool:** Codex (Model: GPT-6)
- **Date & Time:** 2026-11-30 22:37:12
- **Prompt:**
  > Where are the rules that prevent committing the "admin.csv" and database .sqlite ?
- **AI Output:** Cited AGENTS.md's credentials rule and the HW05 skill's prohibition on staging SQLite binary changes; noted that the seed script contains the synthetic password.
---

## Interaction #1
- **AI Tool:** Codex (Model: GPT-6)
- **Date & Time:** 2026-11-30 22:21:15
- **Prompt:**
  > Hello, I am currently working on Homework 05 (`2026.HW05.Performance Testing_En.md`). Before starting, please read the following files carefully:
  > 1. `eshop-sut-for-HWork/README.md` — to understand the current EShop project context and system requirements.
  > 2. `eshop-sut-for-HWork/AGENTS.md` — to comply with the general repository rules and boundaries.
  > 3. `eshop-sut-for-HWork/setup_guide-local.md` — to understand the local environment setup.
  > 4. `eshop-sut-for-HWork/HW5/skills/SKILLS.md` — to strictly follow all Homework 05 rules (including prompt logging, Git commits, and commit log updates).
  >
  > After reviewing those documents, complete **Task T07 (Pool C Performance Test Data Seeding & Reset Scripts)**:
  >
  > First, inspect `backend/database.js` and `backend/server.js` to verify the exact SQLite database path, table schemas (`users`, `categories`, `products`, `orders`), and existing seed data. Do NOT modify `backend/database.js` default seed logic or break existing records.
  >
  > Then create a standalone Node.js seeding script at `HW5/scripts/seed-pool-c.js` and a reset script at `HW5/scripts/reset-pool-c.js` that perform the following:
  >
  > 1. **Seed Database & Export CSVs into `HW5/test-plans/data/`:**
  >    - `admins.csv` (headers: `email,password,name`): Seed 30 distinct admin accounts (`role = 'admin'`, `login_attempts = 0`, `locked_until = NULL`) into the `users` table (e.g., `perf_admin_01@eshop.com` to `perf_admin_30@eshop.com`, matching the exact password format expected by `POST /api/login` in `server.js`) and export them to `admins.csv`.
  >    - `admin_products.csv` (headers: `name,price,description,imageUrl,category_id`): Generate 50 realistic product payload rows mapped to valid `category_id` values in the DB for `POST /api/products` (`FR-15`).
  >    - `admin_orders.csv` (headers: `order_id,initial_status,next_status`): Seed 100 test orders in the `orders` table with `status = 'pending'` and export their IDs with `initial_status=pending` and `next_status=confirmed` so `PUT /api/admin/orders/:id/status` (`FR-18`) can execute valid state transitions without hitting `400 Invalid state transition`.
  >
  > 2. **Create Reset Script (`HW5/scripts/reset-pool-c.js`):**
  >    - Reset `login_attempts = 0` and `locked_until = NULL` for all seeded `perf_admin_*` accounts (preventing `FR-02` 180s lockouts between Load, Stress, Spike, and Endurance runs).
  >    - Delete any extra products created during `FR-15` load tests (leaving original seed products intact).
  >    - Reset all 100 seeded `admin_orders.csv` orders back to `status = 'pending'` so every k6 scenario starts from an identical DB state.
  >
  > 3. **Verify:**
  >    - Run `node HW5/scripts/seed-pool-c.js` once to populate the DB and generate the 3 CSV files.
  >    - Verify the CSV files exist, are non-empty, and test `node HW5/scripts/reset-pool-c.js` to confirm clean idempotency.
- **AI Output:** Inspected the SUT, added targeted transactional seeding and reset scripts and CSV exports, and verified repeated runs and restoration of simulated test changes. Preserved existing SUT source and unrelated work.
---

