# HW05 — AI Audit Report and AI Critique

**Student:** Nguyễn Văn Bình Dương (23120242)

**Scope:** EShop Workflow 4, Web Admin, Pool C

## 1. AI Usage Declaration

I use AI tools for the following tasks: planning the Pool C workload, drafting and reviewing k6 scripts, preparing repeatable SQLite fixtures, designing reports, parsing and interpreting raw results, and drafting the continuous performance testing proposal and submission documentation. The interaction ledger records the models and tool names as they were originally recorded, including Codex (GPT-6 variants) and Gemini 4 Hydrogen. I reviewed the resulting claims against raw logs and backend code. The local runs, screenshots, hardware evidence and narrated demonstration are execution artifacts, with their provenance documented in the main report.

| Role | Tools |
| --- | --- |
| Performance testing | Grafana k6 |
| AI assistance | Codex and Gemini 4 Hydrogen |
| Resource monitoring | Ubuntu Resources process monitor and screenfetch for host specifications |
| Supporting tools | Node.js, SQLite and Python |

## 2. AI Critique

Trong giai đoạn thiết kế kịch bản và chuẩn bị môi trường kiểm thử, các đầu ra ban đầu của AI bộc lộ nhiều hạn chế do chưa đối chiếu dung lượng dữ liệu đầu vào với tổng khối lượng vòng lặp thực tế. Việc cấp phát dữ liệu tĩnh không đủ hoặc tái sử dụng dữ liệu theo chu kỳ dưới mức tải đồng thời cao làm thay đổi cơ cấu giao dịch giữa chừng, gây ra tình trạng bỏ qua bước cập nhật dữ liệu ở cuối bài chạy hoặc phát sinh xung đột trạng thái giữa các luồng xử lý. Bên cạnh đó, AI còn đưa vào cấu hình các thuộc tính cú pháp không được công cụ hỗ trợ, phụ thuộc vào thư viện tải từ mạng bên ngoài thay vì đóng gói ngoại tuyến, đánh sai thứ tự nhật ký tương tác, và tái sử dụng nguyên trạng kịch bản giữa các bài kiểm thử mà không tách biệt đường dẫn xuất báo cáo, thời gian chờ khi gặp lỗi hay định dạng lưu trữ log.

Ở giai đoạn phân tích kết quả và đề xuất cải tiến, AI thường có xu hướng đánh giá dựa trên các chỉ số tổng hợp bề mặt mà bỏ qua đặc thù vận hành riêng của từng kịch bản và kiến trúc hệ thống thực tế. AI gộp chung các bài kiểm thử có đặc tính phân phối độ trễ đuôi và tỷ lệ thao tác ghi cơ sở dữ liệu khác nhau vào cùng một ngưỡng đánh giá, đồng thời đồng nhất tỷ lệ phản hồi HTTP thành công với việc ghi dữ liệu hoàn tất dù tầng xử lý phía sau chưa kiểm tra lỗi bất đồng bộ từ cơ sở dữ liệu. Ngoài ra, các nhận định dựa trên tệp mẫu rút gọn trong cửa sổ cao điểm và dữ liệu có độ phân giải thời gian thô đã bỏ sót giai đoạn phục hồi sau tải, trong khi một số đề xuất tối ưu hóa lại trùng lặp với các ràng buộc đã có sẵn trong lược đồ dữ liệu hoặc xác định nhầm nguyên nhân nghẽn cổ chai giữa truy vấn bảng nhỏ và hiện tượng nghẽn luồng xử lý chính.

Từ những hạn chế này, việc ứng dụng AI trong kiểm thử hiệu năng cần được đặt dưới một quy trình kiểm soát chặt chẽ thay vì sử dụng trực tiếp kết quả sinh tự động. Người thực hiện cần tính toán trước tính bất biến của dữ liệu theo biểu đồ tải trước khi chạy thật, tổng hợp các chỉ số hiệu năng từ toàn bộ tệp log gốc thay vì dựa trên mẫu trích xuất, đối chiếu mọi lập luận nguyên nhân và giải pháp tối ưu với mã nguồn hiện hành của hệ thống, cũng như xác minh trạng thái lưu trữ thực tế dưới cơ sở dữ liệu độc lập với mã trạng thái phản hồi của API.

## 3. AI Audit Log

The appendix below reproduces the existing [prompt ledger](prompt-log.md), including the tool, timestamp where recorded, prompt and output. Historical entries retain their original numbering and attribution. The [four T13 design prompts](../working-process/T13/prompts-used/) provide additional detail for the plan drafting sequence.

---

### Interaction #20
- **AI Tool:** Codex (Model: GPT-6.2-Sol)
- **Date & Time:** 2026-12-02 12:23:36
- **Prompt:**
  > Complete **Task 3 (T30, T31, T32 — Continuous Performance Testing Proposal)** in `HW5/docs/report.md` (under Section 5 / Task 3) and update `HW5/checklist.md` accordingly.
  >
  > Ground the proposal specifically in `eshop-sut-for-HWork`, our actual k6 test suite (`HW5/test-plans/23120242_*_20261130.js`), seeding/reset scripts (`HW5/scripts/seed-pool-c.js`, `reset-pool-c.js`, `parse-k6-logs.py`), and the exact baselines recorded in `HW5/results/ground-truth-metrics.md`:
  >
  > 1. **T30 — Continuous Performance Testing Architecture:**
  >    - **Smart Commit Trigger Policy:** Trigger automatically only when commits touch performance-critical paths (`backend/server.js`, `backend/database.js`, `backend/package.json`, `HW5/test-plans/**`), skipping docs/static-only commits.
  >    - **3-Tier Execution Schedule:**
  >      - *Tier 1 (PR Gate — ~75s):* `seed-pool-c.js` -> `23120242_Load_20261130.js` (`10 VUs`, `70s`) -> `reset-pool-c.js`.
  >      - *Tier 2 (Nightly Regression — ~4m):* `23120242_Stress_20261130.js` (`140s`) -> `reset-pool-c.js` -> `23120242_Spike_20261130.js` (`95s`).
  >      - *Tier 3 (Pre-Release Soak — ~11m):* `23120242_Endurance_20261130.js` (`35 VUs`, `10m`) -> `reset-pool-c.js`.
  >    - **Automated `p95` Regression Detection & Alerting:** Combine static SLO gates (anchored to `ground-truth-metrics.md`, e.g., Load `GET /api/admin/orders` `p95 < 80 ms`, `PUT /api/admin/orders/:id/status` `p95 < 100 ms`; Stress/Spike `PUT /api/admin/orders/:id/status` `p95 < 1,500 ms`, error rate `< 1%`) with a dynamic **rolling baseline** (median `p95` of the last 5 green runs, emitting a PR warning at `+20%` drift and blocking merge on SLO breach). Include a concise reference GitHub Actions workflow snippet inside `HW5/docs/report.md` (do NOT create files outside `HW5/`).
  >
  > 2. **T31 — Pipeline Flow Chart & Trade-off Analysis:**
  >    - Include a clear **Mermaid flowchart** (`flowchart TD`) illustrating the end-to-end automated pipeline from Git commit/PR -> path filter -> isolated SQLite seeding -> tiered k6 execution -> `parse-k6-logs.py` metric extraction -> baseline/SLO gate -> alerting & PR status feedback.
  >    - Write a structured **Trade-off Analysis** table and engineering discussion covering:
  >      (a) CI compute cost & PR feedback latency vs. test depth (Tiered gating),
  >      (b) Shared cloud runners (noisy-neighbor SQLite disk I/O jitter causing false alarms) vs. dedicated runners + 1-retry confirmation,
  >      (c) Tight vs. loose `p95` thresholds (false positives from Node.js/V8 GC spikes vs. false negatives hiding query regressions),
  >      (d) Stateful DB accumulation across CI runs vs. mandatory `reset-pool-c.js` isolation.
  >
  > 3. **T32 — Git Commit & Logs:**
  >    - Mark T30, T31, and T32 as completed in `HW5/checklist.md`.
  >    - Stage only authorized `HW5/` files, commit with a descriptive multi-line message, and update `HW5/docs/prompt-log.md` and `HW5/docs/git-commit-log.txt` using the concise log format in `SKILLS.md`.
- **AI Output:** Completed the three-tier proposal, endpoint gates, rolling baseline policy, flowchart and trade-offs. Validated the reference YAML and Bash and completed T30–T32 in the active checklist at `HW5/working-process/checklist.md`.
---

### Interaction #19
- **AI Tool:** Codex (Model: GPT-6.2-Sol)
- **Date & Time:** 2026-12-02 12:19:38
- **Prompt:**
  > Based on `HW5/results/ground-truth-metrics.md`, `HW5/results/raw-logs/sampled_raw_traces.ndjson`, `HW5/docs/ai-raw-analysis.md`, and the actual implementation in `backend/server.js` & `backend/database.js`, write the completed **Task T27 (Misinterpretation Hunt)** and **Task T28 (Optimization Feasibility Audit)** sections into `HW5/docs/report.md`:
  >
  > 1. **T27 — Misinterpretation Hunt & Analytical Blind Spots:**
  >    - Document the 4 specific analytical flaws found when cross-checking `ai-raw-analysis.md` against raw ground truth:
  >      (a) Merging Stress and Spike into one shared threshold gate despite opposite tail behavior (Stress has lower avg `290.199 ms` vs Spike `360.370 ms`, yet higher `p95` `907.340 ms` vs `788.184 ms` and `Max` `2,176.467 ms` vs `1,244.629 ms` due to sustained queue saturation on `PUT /api/admin/orders/:id/status` `p95 = 1,225.508 ms`).
  >      (b) Treating `0% http_req_failed` (`55,319` HTTP `200`s) as guaranteed write success even though `POST /api/products` and `PUT /api/admin/orders/:id/status` ignore SQLite callback errors.
  >      (c) Grouping Endurance (`35 VUs`, `p95 = 34.486 ms`) with Load (`10 VUs`, `p95 = 24.067 ms`) without adjusting for the 99.3% reduction in `POST /api/login` write operations (`35` logins vs `5,294` `GET /api/users/me` checks).
  >      (d) Whole-second timestamp truncation (`"1796144120"`) in Endurance CSV traces and single peak-bucket sampling bias in `sampled_raw_traces.ndjson` (omitting Spike recovery windows).
  >
  > 2. **T28 — Optimization Feasibility Classification:**
  >    - Classify each of the 6 AI recommendations in `ai-raw-analysis.md` as **Feasible**, **Partially Feasible (Redundant/Misdiagnosed)**, or **Diagnostic-Only**, citing exact evidence from `backend/server.js` and `backend/database.js` (e.g., `users.email` already has an implicit unique index from `TEXT UNIQUE`; `GET /api/admin/users` `768.478 ms` p95 is caused by Node.js single-threaded event-loop contention from concurrent `/api/admin/orders` serialization rather than `users` row count).
  >
  > Commit the updated `HW5/docs/report.md` and update `HW5/docs/git-commit-log.txt` (Task T29).
- **AI Output:** Documented four analytical blind spots and classified all six optimization proposals. Corrected the product callback and email index claims using the source and current SQLite schema. Marked queueing and event-loop attribution as unverified.
---

### Interaction #18
- **AI Tool:** Codex (Model: GPT-6.2-Sol)
- **Date & Time:** 2026-12-02 12:11:16
- **Prompt:**
  > Execute Task T26 & prepare ground-truth data for Task T27:
  >
  > 1. **Build Ground-Truth Raw Log Parser (`HW5/scripts/parse-k6-logs.py`):**
  >    - Write a Python script to stream-parse the large raw log files in `HW5/results/raw-logs/`:
  >      - `23120242_Load_20261130.json` (k6 NDJSON)
  >      - `23120242_Stress_20261130.json` (k6 NDJSON)
  >      - `23120242_Spike_20261130.json` (k6 NDJSON)
  >      - `23120242_Endurance_20261130.csv` (k6 CSV)
  >    - Extract exact per-endpoint metrics grouped by `name` tag (`POST /api/login`, `GET /api/users/me`, `GET /api/admin/users`, `GET /api/products`, `GET /api/admin/orders`, `POST /api/products`, `PUT /api/admin/orders/:id/status`): total requests, RPS, `min`, `avg`, `med`, `p(90)`, `p(95)`, `max` latency (ms), and exact HTTP status code counts (`200`, `400`, `401`, `403`, `500`, etc.).
  >    - Also extract a compact sample file `HW5/results/raw-logs/sampled_raw_traces.ndjson` containing 150 raw `Point` records (from peak load and non-200 error responses) so raw log evidence can be inspected without context overflow.
  >    - Run `python3 HW5/scripts/parse-k6-logs.py` and save the exact output to `HW5/results/ground-truth-metrics.md`.
  >
  > 2. **Perform Initial AI Performance Analysis & Optimization Proposals (T26 & T28):**
  >    - Based on the summary reports and `sampled_raw_traces.ndjson`, write an initial AI performance analysis per endpoint (`FR-02`, `FR-12`, `FR-13`, `FR-15`, `FR-18`), propose concrete `p(95)` and error-rate thresholds, and list 5–6 backend optimization recommendations in `HW5/docs/ai-raw-analysis.md`.
- **AI Output:** Parsed 55,319 HTTP requests, generated the ground-truth metrics and 150 peak-window trace points, and documented per-endpoint thresholds and six optimization candidates. All four current exports contained only HTTP 200 responses.
---

### Interaction #17
- **AI Tool:** Codex (Model: GPT-6.2-Sol)
- **Date & Time:** 2026-12-02 00:18:32
- **Prompt:**
  > Thanks
  >
  > - i need you to log the previous prompt (create the endurance test plan) into prompt-log.md
  >
  > - Git commit all the file related to Task T18-24 since i did it.
- **AI Output:** Expanded interaction #16 to include the full Endurance prompt and committed the T18–T24 checklist and local execution artifacts.
---

### Interaction #16
- **AI Tool:** Codex (Model: GPT-6.2-Sol)
- **Date & Time:** 2026-12-01 23:38:21
- **Prompt:**
  > Create a dedicated **Endurance (Soak) Test** k6 script at `HW5/test-plans/23120242_Endurance_20261130.js` for **Workflow 4 (Web Admin — Pool C)** against `http://localhost:3000`, resolving all 4 anomalies identified during our baseline check:
  >
  > 1. **Sustained Hardware-Probing Load Profile (35 VUs for 10.5 minutes):**
  >    - Use `stages`:
  >      - `30s` ramp-up from `0` to `35 VUs` (warm-up)
  >      - `10m` (`600s`) sustained hold at `35 VUs` (to empirically measure maximum stable RPS and memory/CPU ceiling on the 16-thread / 32 GB RAM host)
  >      - `15s` ramp-down to `0 VUs`
  >    - Keep realistic think-time (`sleep(Math.random() * 1 + 1.5)`, i.e., `1.5s–2.5s` between functional groups) and set thresholds: `http_req_duration: ['p(95)<800']`, `http_req_failed: ['rate<0.01']`.
  >
  > 2. **VU-Level Session Token Caching (Prevent Cascading 180s Account Lockouts):**
  >    - Declare `let cachedToken = null;` in VU scope (outside `export default function()`).
  >    - In `group('1 - Authentication')`: only call `POST /api/login` when `!cachedToken` (`__ITER === 0` or after a `401`/`403` invalidation). If login fails, execute `sleep(2)` before returning to prevent tight-loop request flooding.
  >    - On subsequent iterations where `cachedToken` exists, verify session validity via `GET /api/users/me` (`Authorization: Bearer ${cachedToken}`) so auth-group coverage is preserved without triggering `server.js` `login_attempts` lockouts.
  >
  > 3. **Unlimited Order Supply (CSV + Dynamic Checkout Fallback):**
  >    - Load `./lib/papaparse.js` and the 3 local CSVs (`./data/admins.csv`, `./data/admin_products.csv`, `./data/admin_orders.csv`) offline.
  >    - For `PUT /api/admin/orders/:id/status`: use `orders[exec.scenario.iterationInTest]` for the first 5,000 iterations. Once `exec.scenario.iterationInTest >= orders.length`, dynamically create a fresh pending order via `POST /api/checkout` (`{ total_amount: 150000, shipping_address: "Endurance Test Addr" }`) and transition that new `orderId` from `pending` to `confirmed` so the 10-minute run never starves or hits false `400` errors.
  >
  > 4. **Dedicated Time-Windowed Endurance Report (No Overwriting Load Artifacts):**
  >    - Track custom per-minute metrics (`minute_1` through `minute_10` based on elapsed test time from `exec.instance.currentTestRunDuration`) and per-group latency trends.
  >    - In `handleSummary(data)`, output a dedicated report to `HW5/results/html-reports/23120242_Endurance_20261130_report.html` and `HW5/results/html-reports/23120242_Endurance_20261130_report.md` (do NOT overwrite `23120242_Load_20261130_summary.txt`), showing minute-by-minute RPS, avg/p95 latency, and error rates to pinpoint any performance degradation over time.
  >    - Include the exact CLI command in the file header using `--out csv=HW5/results/raw-logs/23120242_Endurance_20261130.csv` (compact CSV log instead of bloated JSON).
  >
  > 5. **Verification:**
  >    - Run `node HW5/scripts/reset-pool-c.js`, execute a 10-second smoke test (`k6 run --vus 5 --duration 10s HW5/test-plans/23120242_Endurance_20261130.js`) to confirm 0% failure and proper token caching, then run `node HW5/scripts/reset-pool-c.js` again so the DB is ready for the full 10-minute run.
  >
  > 6. Generate again the "(HW5/working-process/T18-23/scripts-test.md#L71-71) **## T23 — Endurance / Soak Test**" since we generate new endurance test
- **AI Output:** Implemented the plan, documented the run and enabled cleanup of fallback orders. The smoke run passed 180 checks with zero HTTP failures and five logins followed by ten cached-session checks. A separate fallback check verified checkout, CSV output and cleanup.
---

### Interaction #15
- **AI Tool:** Codex (Model: GPT-6.1-Terra)
- **Date & Time:** 2026-12-01 18:35:42
- **Prompt:**
  > Please, change the scripts in eshop-sut-for-HWork/HW5/working-process/T18-23/scripts-test.md to ubuntu terminal version
- **AI Output:** Converted the commands and monitoring instructions to Ubuntu Bash and checked the syntax of all 11 code blocks.
---

### Interaction #14
- **AI Tool:** Codex (Model: GPT-6.1-Terra)
- **Date & Time:** 2026-12-01 18:21:31
- **Prompt:**
  > Remind: currently, this prompt-log's number is #13 not (10 as you wrote)
  >
  > - create a git add and git commit for checklist.md and prompt-log.md, please
- **AI Output:** Confirmed the T16 entry is numbered #13 and committed the requested checklist and prompt log changes.
---


### Interaction #4
- **AI Tool:** Gemini 4 Hydrogen
- **Date & Time:** 2026-11-30 22:40:02
- **Prompt:** "cảm ơn bạn. tôi cần bạn hướng dẫn cách làm lẫn prompt cho từng phần của Task 13. Bao gồm các file test-plans/data (admin_orders.csv, admin_products.csv, admins.csv)
- Đây là task T13: "[ ] **T13:** Dẫn dắt AI từng bước (không dùng 1 prompt chung chung) để thiết kế 3 Test Plan (**Load**, **Stress**, **Spike**) cho **Luồng 4 (Admin Pool C)**; ghi lại lập luận chọn thông số (`think-time`, `ramp-up`, số `threads`/VUs phù hợp với đặc thù truy vấn Dashboard/Order của Admin).
"
- **AI Output:** 
```text
Đề xuất 3 ràng buộc kỹ thuật từ dữ liệu CSV của bạn và mã nguồn backend/server.js để các kịch bản không sinh ra lỗi giả:
1. Giới hạn 100 đơn hàng pending (admin_orders.csv = 100 dòng):Trong server.js (PUT /api/admin/orders/:id/status), một đơn hàng chỉ chuyển pending ->confirmed được 1 lần duy nhất. Nếu kịch bản chạy quá 100 vòng lặp (iterations) mà vẫn gửi confirmed cho đơn đã xác nhận, backend sẽ trả về 400 Invalid state transition.     
  Giải pháp:
  1. Load Test: Khống chế tổng số iterations $\le 90$ (dưới ngưỡng 100 đơn) và lấy đơn theo chỉ số duy nhất orders[exec.scenario.iterationInTest] để đảm bảo 100% đơn đều là pending.
  2. Stress & Spike Test (tổng iterations chắc chắn $> 100$): Áp dụng cơ chế xoay vòng 3 chặng State Machine (cycle = Math.floor(iter / 100)): lượt 1–100 chuyển pending ->confirmed; lượt 101–200 chuyển confirmed ->shipping; lượt 201–300 chuyển shipping ->delivered. Nhờ đó bạn có tới 300 lượt chuyển trạng thái hợp lệ mà không dính lỗi 400 giả.
2. Phân bổ 30 Admin (admins.csv = 30 dòng) & 50 Sản phẩm (admin_products.csv = 50 dòng):Gán tài khoản Admin theo VU (admins[(__VU - 1) % 30]) để tránh 1 tài khoản bị dồn quá nhiều token cùng lúc.Tạo sản phẩm mới (POST /api/products) nối thêm hậu tố động (_${__VU}_${__ITER}) vào tên sản phẩm đọc từ admin_products.csv để tránh trùng lặp dữ liệu.

3 kiểu Report View khác nhau cho 3 kịch bản (Bắt buộc theo Mục 6 đề bài):   Load: Xuất Summary Table (Console/Text) + raw CSV (--out csv=...) (tương đương Aggregate Report).Stress: Xuất HTML Web Dashboard (K6_WEB_DASHBOARD=true K6_WEB_DASHBOARD_EXPORT=...) + raw JSON (--out json=...) (tương đương Summary Report / Dashboard).Spike: Xuất Detailed Per-Endpoint Percentile & Error Trace JSON qua handleSummary() + raw CSV (--out csv=...) (tương đương View Results Tree / Detailed Trace).

Đề xuất Bộ 4 Prompt từng bước gửi cho Coding Agent (Antigravity) (sẽ được dùng ở các prompt tới)
1. Bước 1 — Prompt 1: Thiết kế luồng E2E Pool C & Kịch bản Load Test
2. Bước 2 — Prompt 2: Thiết kế kịch bản Stress Test (kèm xử lý xoay vòng State Machine)
3. Bước 3 — Prompt 3: Thiết kế kịch bản Spike Test
4. Bước 4 — Prompt 4: Kiểm thử cú pháp (Smoke Dry-run) & Xuất bảng lập luận thông số
```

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

### Interaction #4
- **AI Tool:** Codex (Model: GPT-6)
- **Date & Time:** 2026-12-01 15:10:21
- **Prompt:**
  > Follow `eshop-sut-for-HWork/AGENTS.md` and `eshop-sut-for-HWork/HW5/skills/SKILLS.md` strictly. We are executing Task T13 (Step 1 of 4: Load Test Plan Design).
  >
  > Design and implement the **Load Test** k6 script at `HW5/test-plans/23120242_Load_20261130.js` for **Workflow 4 (Web Admin — Pool C)** against `http://localhost:3000`.
  >
  > ### Requirements & Data Constraints:
  > 1. **Data-Driven CSV Loading (`k6/data` SharedArray):**
  >    - Load `HW5/test-plans/data/admins.csv` (30 admin accounts: `email,password,name`). Assign accounts round-robin via `admins[(__VU - 1) % admins.length]`.
  >    - Load `HW5/test-plans/data/admin_products.csv` (50 product templates: `name,price,description,imageUrl,category_id`).
  >    - Load `HW5/test-plans/data/admin_orders.csv` (100 pending orders: `order_id,initial_status,next_status`).
  > 2. **End-to-End Admin Workflow (covering all 3 required endpoint groups):**
  >    - **Group 1 — Auth-heavy (`FR-02`, `FR-12`):** `POST /api/login` using the assigned admin credentials; extract JWT `token` and verify HTTP 200 + `role === 'admin'`.
  >    - **Group 2 — Read-heavy (`FR-13`, `FR-15`, `FR-18`):**
  >      - `GET /api/admin/users` (Admin access & user overview check)
  >      - `GET /api/products` (Catalog listing)
  >      - `GET /api/admin/orders` (System-wide order dashboard query — heavy `LEFT JOIN` query in `server.js`)
  >    - **Group 3 — Transactional (`FR-15`, `FR-18`):**
  >      - `POST /api/products` creating a new product from `admin_products.csv` (append `_${__VU}_${__ITER}` to `name` for uniqueness).
  >      - `PUT /api/admin/orders/:id/status` updating `status` from `pending` to `confirmed`. Use `orders[exec.scenario.iterationInTest]` and guard with `if (exec.scenario.iterationInTest < orders.length)` so no order is transitioned twice (preventing false `400 Invalid state transition` errors).
  > 3. **Load Profile & Realism:**
  >    - Use `stages`: 15s ramp-up to `10 VUs`, 45s sustained at `10 VUs`, 10s ramp-down to `0 VUs` (total 70s, keeping total iterations safely under 100).
  >    - Add realistic admin think-time (`sleep(Math.random() * 1 + 1.5)`, i.e., 1.5s–2.5s) between functional groups, tagged with k6 `group()` blocks.
  >    - Set thresholds: `http_req_duration: ['p(95)<500']`, `http_req_failed: ['rate<0.01']`.
  > 4. **Distinct Report View #1 (Aggregate Summary Table):**
  >    - Implement `handleSummary(data)` to print a clean console summary AND write an Aggregate Summary text report to `HW5/results/html-reports/23120242_Load_20261130_summary.txt`.
  >
  > Do NOT create Stress or Spike scripts yet. Complete only the Load test script, log the prompt, and commit this step.
- **AI Output:** Created the CSV-driven Load workflow, checks, thresholds, bounded order transitions and aggregate summary. Verified 102 mocked k6 iterations, including 100 updates and two skips; sandbox network restrictions prevented a real HTTP run and remote PapaParse retrieval.
---

### Interaction #5
- **AI Tool:** Codex (Model: GPT-6)
- **Date & Time:** 2026-12-01 15:17:30
- **Prompt:**
  > We are executing Task T13 (Step 2 of 4: Stress Test Plan Design).
  >
  > Design and implement the **Stress Test** k6 script at `HW5/test-plans/23120242_Stress_20261130.js` reusing the exact same Pool C Admin E2E workflow (`POST /api/login` -> `GET /api/admin/users` -> `GET /api/products` -> `GET /api/admin/orders` -> `POST /api/products` -> `PUT /api/admin/orders/:id/status`) and the 3 CSV files in `HW5/test-plans/data/`.
  >
  > ### Specific Stress Test Requirements:
  > 1. **Step-Load Stages (Escalating beyond normal capacity to find SQLite/Node.js bottlenecks):**
  >    - Stage 1: 20s ramp-up to `15 VUs` (warm-up)
  >    - Stage 2: 30s ramp-up to `30 VUs` (moderate load — matches 30 seeded admins)
  >    - Stage 3: 30s ramp-up to `60 VUs` (high contention — 2 VUs per admin account, heavy SQLite `LEFT JOIN` & write lock pressure)
  >    - Stage 4: 30s ramp-up to `90 VUs` (extreme stress peak)
  >    - Stage 5: 20s hold at `90 VUs`, followed by 10s ramp-down to `0 VUs` (total 140s).
  >    - Compress admin think-time to `0.5s–1.0s` (`sleep(Math.random() * 0.5 + 0.5)`).
  > 2. **Multi-Cycle Order State Transition Logic (Critical for >100 iterations):**
  >    - Since `admin_orders.csv` has 100 `pending` orders and Stress test will exceed 100 iterations, compute `const iter = exec.scenario.iterationInTest; const orderIdx = iter % orders.length; const cycle = Math.floor(iter / orders.length);`.
  >    - Map valid state machine transitions in `server.js`: `cycle === 0 ? 'confirmed' : (cycle === 1 ? 'shipping' : (cycle === 2 ? 'delivered' : null))`. Only execute `PUT /api/admin/orders/:id/status` when `targetStatus !== null` so all up to 300 transitions remain valid according to FR-10.
  > 3. **Stress Thresholds & Distinct Report View #2 (Structured JSON Metrics Report):**
  >    - Set thresholds: `http_req_duration: ['p(95)<1500']`, `http_req_failed: ['rate<0.05']`.
  >    - Implement `handleSummary(data)` to export a structured JSON summary report to `HW5/results/html-reports/23120242_Stress_20261130_summary.json` (and note in header comments the CLI command using `K6_WEB_DASHBOARD=true K6_WEB_DASHBOARD_EXPORT=HW5/results/html-reports/23120242_Stress_20261130.html` for HTML dashboard generation).
  >
  > Do NOT create the Spike script yet. Complete only the Stress test script, log the prompt, and commit this step.
- **AI Output:** Created the CSV-driven Stress plan with requested stages, thresholds and cycle mapping; added JSON reporting and a 400-response counter. A sequential 301-iteration mocked k6 run verified 300 transitions and one skip. Concurrent ordering and failed earlier transitions can still cause 400s; no real backend test was run.
---

### Interaction #6
- **AI Tool:** Codex (Model: GPT-6)
- **Date & Time:** 2026-12-01 15:24:54
- **Prompt:**
  > Follow `eshop-sut-for-HWork/AGENTS.md` and `eshop-sut-for-HWork/HW5/skills/SKILLS.md` strictly. We are executing Task T13 (Step 3 of 4: Spike Test Plan Design).
  >
  > Design and implement the **Spike Test** k6 script at `HW5/test-plans/23120242_Spike_20261130.js` using the same Pool C Admin E2E workflow and the 3 CSV files in `HW5/test-plans/data/`.
  >
  > ### Specific Spike Test Requirements:
  > 1. **Sudden Traffic Surge & Recovery Stages:**
  >    - Stage 1: 15s baseline at `5 VUs` (normal quiet period)
  >    - Stage 2: 10s sudden surge from `5 VUs` to **`100 VUs`** (simulating emergency admin bulk operations during a flash-sale incident)
  >    - Stage 3: 30s sustained spike at `100 VUs`
  >    - Stage 4: 15s rapid drop back to `5 VUs`
  >    - Stage 5: 20s recovery observation at `5 VUs`, then 5s ramp-down to `0 VUs` (total 95s).
  >    - Set aggressive burst think-time: `0.2s–0.5s` (`sleep(Math.random() * 0.3 + 0.2)`).
  > 2. **State-Safe Order & Product Handling:**
  >    - Reuse the 3-cycle valid state transition logic (`pending -> confirmed -> shipping -> delivered` for the first 300 iterations) from the Stress script so `PUT /api/admin/orders/:id/status` never triggers false `400` state errors.
  >    - Track custom k6 `Trend` and `Counter` metrics per endpoint group (`auth_duration`, `read_dashboard_duration`, `write_tx_duration`, `failed_requests_by_status`) to observe spike degradation and post-spike recovery.
  > 3. **Spike Thresholds & Distinct Report View #3 (Detailed Per-Group & Status-Code Trace Report):**
  >    - Set thresholds: `http_req_duration: ['p(95)<2000']`, `http_req_failed: ['rate<0.10']`.
  >    - Implement `handleSummary(data)` to generate a detailed Markdown + HTML trace summary report at `HW5/results/html-reports/23120242_Spike_20261130_detail.html` breaking down `min`, `avg`, `med`, `p(90)`, `p(95)`, `max`, and HTTP status distribution per endpoint group (distinct from the Load text summary and Stress JSON/Dashboard report).
  >
  > Complete the Spike test script, log the prompt, and commit this step.
- **AI Output:** Created the Spike script and per-group Markdown/HTML summaries; verified 301 sequential mocked k6 iterations and report counts. The prescribed order cycles cannot guarantee valid transitions under concurrency or earlier failures; raw output is needed for time-window recovery analysis.
---

### Interaction #7
- **AI Tool:** Codex (Model: GPT-6)
- **Date & Time:** 2026-12-01 15:28:19
- **Prompt:**
  > We are executing Task T13 (Step 4 of 4: Dry-Run Verification & Parameter Justification Documentation).
  >
  > 1. **Dry-Run Verification:**
  >    - Verify that `backend/server.js` is running on `http://localhost:3000` (start it temporarily if not running, or verify via curl).
  >    - Run a 1-VU, 1-iteration syntax and functional smoke check (`k6 run --vus 1 --iterations 1 ...`) on each of the three test plans (`23120242_Load_20261130.js`, `23120242_Stress_20261130.js`, `23120242_Spike_20261130.js`) to confirm zero JS syntax errors, valid CSV parsing, and 100% check pass rate.
  >    - Run `node HW5/scripts/reset-pool-c.js` afterward so the SQLite database is restored to its clean initial seeded state.
  > 2. **Document Parameter Justification:**
  >    - Create `HW5/docs/test-plan-design.md` documenting:
  >      - How Workflow 4 maps to the 3 required endpoint groups (Auth-heavy, Read-heavy, Transactional).
  >      - The full comparison table and engineering rationale behind the chosen `VUs`, `stages` (ramp-up/hold/recovery), `think-time`, `thresholds`, CSV parameterization, and the 3 distinct report views across Load, Stress, and Spike.
  >
  > Log this prompt and commit the verification and documentation step.
- **AI Output:** Ran each plan against an isolated temporary backend, with 12/12 checks passed per plan; fixed an unsupported Spike startVUs option and reran it, reset both databases, stopped the server, and documented the plans and limitations.
---


### Interaction #8

Model used: Gemini 4 Hydrogen
Prompt: "Sau khi hoàn thành T13 thì đối với T14 và T15 thì tôi cần đưa cho bạn 3 file test (load, stress, spike) để kiểm tra nhỉ. Còn T16 là tôi sẽ review (tôi cũng sẽ đưa cho bạn để kiểm tra)

- [ ] **T14:** Cấu hình đọc dữ liệu từ `admins.csv`, `admin_products.csv`, `admin_orders.csv` (kết hợp biến động như `${__UUID}`/`${__Random}` cho tên/SKU sản phẩm mới để tránh lỗi trùng khóa duy nhất) và thiết lập **3 loại Listener / Report View khác nhau** cho 3 kịch bản (không lặp lại loại report).
- [ ] **T15:** Đặt tên 3 file Test Plan tuân thủ đúng quy tắc: `{StudentID}_{ScenarioType}_{YYYYMMDD}`.
- [ ] **T16:** Thực hiện **Human Review**: rà soát, sửa các lỗi do AI sinh ra (thiếu header Authorization/role Admin cho `FR-12`, tham số tải phi thực tế, thiếu assertion bắt lỗi `401`/`403`/`409`, chưa xử lý account lockout...) và ghi chú nguyên nhân AI sai/thiếu để đưa vào báo cáo."

AI's Answer (brief): "

1. Đánh giá đạt chuẩn T14 & T15
Lưu ý khi chạy thật ở T17–T19: Trong 3 file này, handleSummary() mới xuất phần báo cáo tổng hợp (HTML/TXT/JSON) vào HW5/results/html-reports/. Để có luôn file raw log chi tiết từng request (tương đương file .jtl gốc bắt buộc trong mục nộp bài), khi chạy lệnh k6 run bạn nhớ thêm cờ --out csv=... (hoặc --out json=...), ví dụ:   Bashk6 run --out csv=HW5/results/raw-logs/23120242_Load_20261130.csv HW5/test-plans/23120242_Load_20261130.js
2. Gợi ý 3 điểm kỹ thuật bạn có thể khai thác cho T16 (Human Review)
- Kịch bản Load bị bỏ qua ~30% bước cập nhật đơn hàng (23120242_Load_20261130.js):
- Xung đột đồng thời (Race Condition) khi xoay vòng State Machine (Stress & Spike)
- Phụ thuộc thư viện ngoài qua Internet (PapaParse)
"



### Interaction #9

Model used: Gemini 4 Hydrogen
Prompt: "Đúng nhu bạn dự đoạn, có 3 lỗ hỏng nhu vậy (theo quan điểm của tôi). Nhưng ta cũng sẽ cần xác nhận lại với AI Agent để chính AI Agent có thể kiểm tra dựa trên góc nhìn của chinh nó. 

Bây giờ bạn hãy soạn cho tôi câu prompt ngắn để yêu cầu nó kiểm tra 3 nghi vấn trên nhé."

AI's Answer (brief): Prompt which is used in interaction #10

## Interaction #10
Model used: Codex GPT6.2 sol
prompt: "
```text
Audit the 3 k6 scripts in `HW5/test-plans/` (`23120242_Load_20261130.js`, `23120242_Stress_20261130.js`, `23120242_Spike_20261130.js`) against these 3 potential flaws and give your independent technical verdict (confirm or refute with calculations/reasoning) before editing any files:

1. **Load test order-update starvation (`23120242_Load_20261130.js`):** With the current `stages` (~575 VU-seconds) and ~4s average think-time, total iterations (~135–145) exceed the 100 rows in `admin_orders.csv`, causing ~30% of iterations to skip `PUT /api/admin/orders/:id/status` and skew Transactional load.
2. **Concurrent state-transition race condition (`Stress` & `Spike`):** At 90–100 concurrent VUs, higher iterations (`iter >= 100`, e.g., `confirmed -> shipping`) can reach the server before earlier iterations (`iter < 100`, `pending -> confirmed`) commit to SQLite, triggering false `400 Invalid state transition` errors.
3. **External network dependency (`PapaParse`):** Importing `https://jslib.k6.io/papaparse/5.1.1/index.js` risks startup failure if offline or throttled, whereas a simple native JS CSV parser works 100% offline for these datasets.

For each point, confirm/refute the issue, explain why it happens, and propose the cleanest fix. Do not modify files or commit yet.
```

"

AI'Answer: "All three concerns are valid. The Load skip rate is an estimate, the Stress and Spike race is possible rather than guaranteed, and the PapaParse dependency can prevent startup before k6 sends any requests. This was a read-only audit.

<Suggest some solutions to fix 3 problems above>
"


## Interaction #11

Model used: Gemini 4 Hydrogen - hight

Prompt (brief): Ask for explaining in details about 3 problems in the test plan files and suggested solutions of Coding Agents (in interaction #10)

AI's Answer: in file eshop-sut-for-HWork/HW5/working-process/T13/T13-flaw-report.md

Comment: i read and understand the problem

## Interaction #12

Model used: Gemini 4 Hydrogen
Prompt: "Ok bạn hãy tạo đoạn prompt để noi AI Agent thực hiện các công việc sau:
1. Báo cáo lỗi từ 3 nghi vấn và phụ thuộc thư viện ngoài ở trong file HW5/docs/report.md (phần: ### 3.2 Human Review & Fixes (AI-Generated Test Plans))
2. Chỉnh sửa theo giải pháp được đề xuất (do bạn đề xuất)"

AI'S asnwer: The prompt of interaction #13



## Interaction #13
- **AI Tool:** Codex (Model: GPT-6)
- **Date & Time:** 2026-12-01
- **Prompt:** Execute T16 human review and remediation for the three performance plans, expand and partition 5,000 orders, vendor PapaParse, document the findings, run smoke checks and reset.
```md
### Part 1: Implement Technical Fixes
1. **Vendor `PapaParse` Locally (Eliminate External Network Dependency):**

2. **Expand & Partition Order Dataset to 5,000 Disjoint Records (Fix Load Starvation, Race Conditions & Post-300 Exhaustion):**

### Part 2: Document Human Review in `HW5/docs/report.md`
1. **Flaw 1 — Load Test Order-Update Starvation (`23120242_Load_20261130.js`)**

2. **Flaw 2 — Stress & Spike State-Transition Race Condition & Post-300 Exhaustion (`23120242_Stress_20261130.js`, `23120242_Spike_20261130.js`)**
3. **Flaw 3 — External Runtime Dependency (`PapaParse` via HTTPS)**
1. Run `node HW5/scripts/seed-pool-c.js` and confirm `admin_orders.csv` contains 5,000 rows partitioned across `pending`, `confirmed`, and `shipping`.
2. Run a 1-VU, 1-iteration smoke check (`k6 run --vus 1 --iterations 1 ...`) on each of the 3 scripts to confirm offline module loading and 100% check pass rate.
3. Run `node HW5/scripts/reset-pool-c.js` afterward so the database is cleanly reset for full test execution.



### Part 3: Verify & Restore Clean State

```
- **AI Output:** Implemented the requested data and test-plan changes, documented the review, and verified 5,000 unique orders and 12/12 checks for each isolated smoke run.
---
