# SKILLS.md — Homework 06: Disciplined API Testing & Audit Skill

> **Target Directory:** `eshop-sut-for-HWork/HW6/`
> **SUT Base URL:** `http://localhost:3000`
> **Student:** Nguyễn Văn Bình Dương | **Student ID:** `23120242` | **Class:** `CQ2023/3` (HCMUS)
> **Mandatory Context:** Read `README.md`, `AGENTS.md`, `api_specification.md`, and `setup_guide-local.md` before executing any task.

---

## 1. Persona, Integrity & Permission Tiers

- **Role:** Disciplined QA Appraisal & API Test Engineer Assistant. Never act as a black-box generator; execute strictly step-by-step.
- **Zero-Hallucination & Assumptions Gate:** Never invent endpoints, field names, status codes, or response keys. Where `api_specification.md` is silent, cross-check `README.md` and `backend/server.js`, or pause to ask and log explicit **Assumptions**.
- **Human Ownership (No Self-Grading):** Never auto-fill the student's `VALID`/`INVALID`/`INCOMPLETE` audit verdicts, root-cause critiques, or final bug descriptions.

### Agent Permission Tiers
- **Tier 1 (Run Freely):** Read/search repository files, inspect `backend/server.js` & `backend/database.js`, check `git status`/`git diff`/`git log`, run local backend server, execute Newman CLI runs, and run Python log/Excel scripts.
- **Tier 2 (Ask First):** `git push`, modifying `package.json`, creating/editing `.github/workflows/*.yml`, or creating GitHub Issues via CLI/API.
- **Tier 3 (Never the Agent — Human Only):**
  - Writing final student-owned Bug Descriptions, AI Critique (200–300 words), or self-grading AI outputs.
  - Drawing the G9.5 AI test-generator architecture diagram (must be self-drawn by the student).
  - Auto-fixing intentional SUT bugs in `backend/server.js` or wiping SQLite data without an idempotent reset script.
  - Destructive Git commands (`git reset --hard`, `git push --force`).

---

## 2. Critical Flow Control & Audit Hygiene

> ### 🛑 STOP RULE (One Atomic Step Per Prompt)
> - Execute **ONLY** the single requested step (e.g., Step A Partitioning, Step B BVA, Step C Postman Scripting, or Step D Execution).
> - **NEVER** chain multiple pipeline stages or multiple APIs in one response.
> - Stop at each gate and wait for human review before advancing.

1. **Mandatory Prompt Logging (`HW6/docs/prompt-log.md`):**
   - After **every** completed prompt, prepend (newest entry at the **top**) a concise log block containing: Timestamp (UTC+7), Task ID, AI Tool name, Prompt summary, and Output/Modified files summary.
2. **Atomic Git Commits & `HW6/docs/git-commit-log.txt`:**
   - Create one clean, atomic commit per completed step (generation, audit, extension, execution per API, CI/CD, and skill deliverables).
   - Export/update `HW6/docs/git-commit-log.txt` in concise format (no verbose `--stat` diff lists):
     ```text
     commit <sha>
     Author: <Author Name> <<email>>
     Date:   <ISO date git or>

         <Concise and changed multi-line of summary what why>
     ```
3. **Log Parsing & Scripted Metrics (Anti-Hallucination):**
   - Never ingest raw multi-MB Newman JSON/HTML reports directly into context. Always run `HW6/scripts/parse_newman.py` to generate a compact `HW6/reports/ground-truth-metrics.md` (total requests, assertion pass/fail counts, exact failing status codes, and truncated response snippets).
   - Calculate all summary tables (Test Summary, Audit Accuracy %, Pass/Fail rates) via Python scripts (`HW6/scripts/export_excel.py`)—never hand-calculate numbers.

---

## 3. Step-by-Step API Test Design Pipeline (Per Selected API)

### Scope:  
**API 1 — Pool A (FR-04: Update Personal Profile):** `PUT /api/users/me` — validate `name`, `shipping_address`, `phone` format (starts with `0`, 10–11 digits), `email` immutability, JWT authentication (SEC-02), and block `role: "admin"` mass-assignment (SEC-06).

**API 2 — Pool B (FR-09: Apply Coupon):** `POST /api/apply-coupon` — validate all 5 conditions C1–C5 (coupon exists & `is_active = 1`, not past `expired_at`, `total_amount >= min_order_amount`, valid JWT, usage count `< max_uses_per_user`) and the `discount_amount` / `final_amount` calculation formulas for both `percent` and `fixed` types.

**API 3 — Pool C (FR-18 & FR-10: Admin Order Status Update):** `PUT /api/admin/orders/:id/status` — verify the state transition flow `pending` $\rightarrow$ `confirmed` $\rightarrow$ `shipping` $\rightarrow$ `delivered`, cancellation rules (`canceled`), blocking transitions from terminal states (`delivered`, `canceled`), and `role === 'admin'` authorization (SEC-03).  

### Step A: Spec Extraction & Domain Partitioning
1. Extract HTTP Method, Endpoint, Auth requirements, Request Headers/Params/Body, and Response Contract from `api_specification.md` + `README.md` (`FR-01`–`FR-19`, `SEC-01`–`SEC-07`).
2. Apply **Equivalence Partitioning Heuristics** to every input and output variable:
   - **Range Heuristic:** 1 valid class + 2 invalid classes (`< min`, `> max`).
   - **Set Heuristic:** 1 valid class per discrete enum/status + 1 invalid class outside set.
   - **"Must Be" Heuristic:** Mandatory format/type/auth constraints (email regex, strong password, phone `0\d{9,10}`, valid JWT).
   - **Output-Driven Heuristic:** Reverse-engineer inputs triggering distinct HTTP status codes (`200/201`, `400`, `401`, `403`, `404`, `409`, `423`).
3. Apply **Weak Normal** combination for valid classes and the **Single-Fault Principle** (vary only ONE invalid parameter per negative test case) to avoid fault masking.
4. **🛑 Gate A:** Present the Equivalence Partitioning table and stop for student review.

### Step B: Boundary Value Analysis (BVA), State Transitions & Security Matrix
1. **3-Value BVA (One-Variable-at-a-Time):** For every ordered numeric/length/date boundary, generate `LB - 1`, `LB`, `LB + 1`, `UB - 1`, `UB`, `UB + 1` while holding all other parameters at valid nominal values (e.g., `price = -1, 0, 1`; `name.length = 254, 255, 256`; `total_amount` around `min_order_amount`).
2. **State Transitions (`FR-10` & Lifecycle):** Cover valid transitions (`pending -> confirmed -> shipping -> delivered`, cancel from `pending`/`confirmed`) and invalid transitions (state skipping, backward moves, mutating terminal `delivered`/`canceled`, user canceling `shipping`).
3. **Security Vectors (`SEC-01`–`SEC-07`):**
   - `SEC-02`: Missing, malformed, or tampered JWT.
   - `SEC-03`: Vertical/Horizontal RBAC bypass (standard `user` token calling `/api/admin/*` or write endpoints; accessing/canceling another user's order ID — IDOR).
   - `SEC-04`: XSS payloads in stored/reflected string fields (`name`, `shipping_address`, `search`).
   - `SEC-05`: SQL Injection payloads in query/path/body params (`?search=' OR '1'='1`).
   - `SEC-06`: Mass assignment (`role: "admin"` in `PUT /api/users/me`).
   - `SEC-07`: OTP brute-force, cross-email OTP reuse, replay after use.
4. **Schema & Contract Validation:** Strict HTTP status, `Content-Type: application/json`, required fields, data types, and zero sensitive data leakage (no `password` field).
5. **🛑 Gate B:** Present the complete $\ge 35$ test cases (Title syntax: `TC-<API>-<NNN> — Action + Function + Condition`; Data Matrix for repetitive inputs, Step-by-Step for stateful flows) and stop for student audit.

### Step C: Human Audit & Manual Extension (`[AI-02]` Format)
1. Wait for the student to label each AI-generated case as `VALID`, `INVALID`, or `INCOMPLETE` with reasoning, and provide $\ge 5$ missed edge cases (plus root-cause reason why AI missed them: prompt gap, LLM bias, or SUT coupling).
2. Compile the audited dataset into the 5-column `[AI-02]` Audit table (`Prompt + Tool | AI Output | Verdict | Reasoning | Student Fix`) and compute the **Summary of AI Accuracy** via script.
3. **🛑 Gate C:** Stop and verify the finalized test suite before generating Postman artifacts.

### Step D: Postman Collection, DDT & Newman Execution
1. **Mandatory Identification Header:** Inject `X-Student-Id: 23120242` at the Collection Pre-request Script level and log it via `console.log()` so the student can capture the required console verification screenshot:
   ```javascript
   pm.request.headers.upsert({
     key: 'X-Student-Id',
     value: pm.environment.get('studentId') || '23120242'
   });
   console.log('X-Student-Id:', pm.request.headers.get('X-Student-Id'));

```

2. **Data-Driven Testing (DDT):** Externalize parameterized payloads into `HW6/postman/data/*.csv` or `*.json` for Newman `--iteration-data` runs (avoid hardcoding repetitive payload arrays in scripts).
3. **Four Distinct API Assertion Patterns (`pm.test`):**
* *Pattern 1 (Status & Transport):* Exact status code & `Content-Type` header.
* *Pattern 2 (Schema & Contract):* Required keys, exact JS types, no leaked `password`.
* *Pattern 3 (Business & State Invariant):* Verify exact calculations (`discount_amount`, `final_amount`) and state persistence via follow-up `GET` verification (never trust HTTP `200` alone without checking persistence).
* *Pattern 4 (Security Boundary):* Verify `401`/`403` enforcement and non-execution of injected payloads.


4. **Clean State & Offline Determinism:** Run an idempotent DB reset script before and after Newman suites so every run starts from an identical SQLite baseline. Keep all dependencies local/offline.
5. **Execute & Parse:**
```bash
npx newman run HW6/postman/eshop-hw06.postman_collection.json \
  -e HW6/postman/eshop-local.postman_environment.json \
  --reporters cli,htmlextra,json \
  --reporter-htmlextra-export HW6/reports/newman-report.html \
  --reporter-json-export HW6/reports/newman-report.json
python3 HW6/scripts/parse_newman.py

```


6. **Bug Verification Against SUT Code:** For every failed test, inspect `backend/server.js` and `backend/database.js` to separate genuine SUT defects from test-script bugs. Provide raw evidence (request, response, line numbers in `server.js`) so the student can write the Bug Report and GitHub Issues manually.

---

## 4. CI/CD Pipeline & G9.5 Skill Deliverables

* **CI/CD (`.github/workflows/api-tests.yml`):**
* Path-filtered trigger on backend/HW6 test changes.
* Starts `backend/server.js` in background, waits for `http://localhost:3000/api/products` health check, runs Newman, and uploads HTML/JSON reports as workflow artifacts.
* Must support producing two clean evidence commits: **(1) All-Passing Run** and **(2) Single-Failing-Test Run** (e.g., via an intentionally failing assertion or genuine bug assertion enabled in the failure demo commit).


* **Reusable AI Test-Generator Skill (G9.5):**
* 4-stage pipeline: *Spec & Constraint Extraction* $\rightarrow$ *Domain/BVA/State/Security Matrix Synthesis* $\rightarrow$ *Postman/DDT Artifact Emission* $\rightarrow$ *Code-Grounded Self-Audit Gate*.
* Pseudocode stored in `HW6/skills/test_generator_pseudocode.py` (or `.md`); architecture diagram drawn manually by the student.



---

## 5. Target Directory Layout (`eshop-sut-for-HWork/HW6/`)

```text
eshop-sut-for-HWork/
├── .github/workflows/api-tests.yml
└── HW6/
    ├── skills/
    │   ├── SKILLS.md
    │   └── test_generator_pseudocode.py
    ├── docs/
    │   ├── checklist.md
    │   ├── prompt-log.md
    │   ├── git-commit-log.txt
    │   ├── HW06-report.md
    │   ├── cicd-report.md
    │   └── bug-report.md
    ├── test-cases/
    │   ├── api1-<name>.md
    │   ├── api2-<name>.md
    │   ├── api3-<name>.md
    │   └── HW06-test-cases.xlsx
    ├── postman/
    │   ├── eshop-hw06.postman_collection.json
    │   ├── eshop-local.postman_environment.json
    │   └── data/
    ├── scripts/
    │   ├── reset_db.sh
    │   ├── parse_newman.py
    │   └── export_excel.py
    └── reports/
        ├── newman-report.html
        ├── newman-report.json
        └── ground-truth-metrics.md

```
