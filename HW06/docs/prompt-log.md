## 2026-12-09T12:01:17+07:00 — FR-08 human design audit

- Tool: Codex
- Prompt: Apply student audit verdicts and notes to 36 FR-08 test cases; preserve execution results.
- Output: Updated `HW06/test-cases/api2-fr08-checkout.md`: 18 VALID, 1 INVALID, 17 INCOMPLETE.

## 2026-12-09T11:53:57+07:00 — FR-08 kiểm thử UI tự động

- Tool: Codex
- Prompt: Tự động thực hiện các kiểm tra FR-08 có thể và ghi prompt.
- Output: Thêm Playwright UI runner, chạy web/backend cô lập, lưu kết quả và ảnh; các oracle chưa rõ vẫn chờ audit.

## 2026-12-09T11:44:29+07:00 — T17 FR-08

- Tool: Codex
- Prompt: Tạo test case checkout, chạy tự động và viết hướng dẫn kiểm tra thủ công.
- Output: 36 ca và script chạy trên backend/SQLite tạm; 5 PASS, 19 FAIL, 12 chỉ ghi nhận; thêm hướng dẫn UI.

## 2026-12-09T11:38:12+07:00 — Lưu công việc FR-04

- Tool: Codex
- Prompt: Tạo Git commit cho công việc HW06, bao gồm hướng dẫn kiểm tra FR-04.
- Output: Chuẩn bị commit tài liệu audit, triage, checklist, nhật ký và hướng dẫn; chưa đưa ảnh chứa thông tin cá nhân vào commit.

## 2026-12-09T11:37:38+07:00 — Commit FR-04

- Tool: Codex
- Prompt: Tạo commit cho công việc FR-04, bao gồm hướng dẫn kiểm thử thủ công.
- Output: Ghi lại audit, kết quả, triage và hướng dẫn; để ảnh ngoài commit do cần che dữ liệu cá nhân.

## 2026-12-09T11:34:55+07:00 — T16 GitHub Issues

- Tool: Codex
- Prompt: Tạo GitHub Issues sau khi cài đặt và kết nối GitHub CLI.
- Output: Tạo issue #30–32; xác nhận issue role #28 đã tồn tại; cập nhật `HW06/docs/T16-triage.md`. Chưa tải ảnh hoặc tạo commit.

## 2026-12-09T11:21:28+07:00 — T16 API 1 triage

- Tool: Codex
- Prompt: Thực thi API 1 bằng Newman, đối chiếu mã nguồn, lập GitHub Issues kèm ảnh và commit khi hoàn tất.
- Output: Chạy 6 ca chức năng trên backend và SQLite tạm; xác minh header, ghi kết quả và triage trong `HW06/docs/T16-triage.md`. Chưa tạo issue do chưa có kết nối GitHub; T16 chưa hoàn tất.

## 2026-12-09T11:16:26+07:00 — FR-04 kiểm thử ca bổ sung

- Tool: Codex
- Prompt: Kiểm tra tự động 5 test case bổ sung FR-04; sinh viên sẽ audit sau.
- Output: Chạy 6 request kiểm thử trên backend và SQLite tạm, ghi quan sát EXT-01–05 vào test case; không tự điền verdict audit.

## 2026-12-09T11:07:21+07:00 — FR-04 TC-032 và TC-034

- Tool: Codex
- Prompt: Cập nhật TC-032 với payload đúng trường và TC-034 với key/type của response PUT.
- Output: Cập nhật kết quả thực thi và bằng chứng trong `HW06/test-cases/api1-fr04-users-me.md`; không stage hoặc commit.

## 2026-12-09T11:01:34+07:00 — FR-04 execution review

- Tool: Codex
- Prompt: Record user-confirmed automated results for TC-001–026 and manual observations/evidence for TC-027–034.
- Output: Updated `HW06/test-cases/api1-fr04-users-me.md` with separate execution statuses, evidence and outstanding TC-032/034 verification; no Git staging or commit.

## 2026-12-08T23:48:43+07:00 — T16 API 1

- Tool: Codex
- Prompt: Automate the 38 FR-04 cases with Postman, Newman data and a compact report parser; identify manual checks.
- Output: Collection, local environment, data file, run instructions and parser; isolated run: 38 iterations, 418 requests, 420 assertions, 27 failures.

## 2026-12-08T23:30:41+07:00 — T13b

- Tool: Codex
- Prompt: Consolidate the 61 FR-04 cases into 36–38 non-redundant cases while retaining required coverage and pending audit status.
- Output: Reduced `HW06/test-cases/api1-fr04-users-me.md` to 38 re-indexed cases across domain, persistence, security and contract dimensions.

## 2026-12-08T22:52:15+07:00 — T13

- Tool: Codex
- Prompt: Generate at least 38 FR-04 profile API cases from the specifications, with explicit assumptions and pending human audit.
- Output: `HW06/test-cases/api1-fr04-users-me.md` — 61 cases covering partitions, persistence, security and contract; no execution.

## 2026-12-08 - 22:46 - T13

- Tool: Gemini 4 Hydrogen
- Prompt: "
```
Bây giờ bạn hãy giúp tôi viết prompt để nhờ Coding Agent sinh ra 35 test cases cho PUT/api/users/me nhé


- [ ] **T13 (Generate with AI):** Dẫn dắt AI từng bước sinh **$\ge 35$ test case** cho `PUT /api/users/me` (phân hoạch miền, BVA `phone` 10–11 số bắt đầu bằng `0`, bất biến `email`, thiếu/sai JWT `SEC-02`, XSS `SEC-04`, leo thang đặc quyền `role: "admin"` `SEC-06`, schema). Tạo Git commit.
```
"
- Output: Prompt used in the next above (## 2026-12-08T22:52:15+07:00 — T13)

## 2026-12-08 - 22:07 - T08-09-10
- Tool: Gemini 4 Hydrogen
- Prompt: "
```text
ok tôi duyệt kiến trúc chi tiết của bạn, bạn hãy gen ra đoạn mã mermaid để tôi lấy sơ đồ nhé. Tôi sẽ thực hiện kiểm tra trực tiếp trên đó thêm lần nữa.
```
"
- Output (brief): HW06/skills/test_generator_model.md

## 2026-12-08 - 21:48 - T08-09-10
- Tool: Gemini 4 Hydrogen
- Prompt: "
```text
bạn sẽ thực hiện các bước như sau:
- phác thảo kiến trúc chi tiết của AI-driven API Test Generator (đầu vào, các bộ phân tích miền/biên/trạng thái/bảo mật, cổng tự kiểm toán, đầu ra) kèm mã giả (pseudocode).
- Và tôi có cần thực hiện bổ sung thêm thông tin nào cho bạn nữa không ? "
```
- Output (brief): "
```text
1. Kiến trúc Chi tiết: AI-driven API Test Generator (4 Giai đoạn + Vòng lặp Kiểm toán)
```plaintext
[1. INPUTS] ──► [2. SPEC PARSER] ──► [3. TEST SYNTHESIZER (4 Modules)] ──► [4. SELF-AUDIT GATE] ──► [5. OUTPUTS & HUMAN LOOP]
```
```
- Chi tiết từng khối, AI đưa ra lời khuyên mỗi khối nên bao gồm các thành phần như thế nào.
2. Mã Giả (HW06/skills/test_generator_pseudocode.py) - AI-Driven API Test Generator for EShop SUT
3. Bạn có cần bổ sung thêm thông tin nào nữa không?
- Không cần bô sung gì thêm ở thời điểm hiện tại
```
"


## 2026-12-04T20:34:20+07:00 — T06

- Tool: Codex
- Prompt: Implement the baseline database reset script and commit related changes by topic.
- Output: Added a validated seed-based reset script; verified repeated resets on an isolated database; updated the checklist and Git log.

## 2026-12-04T20:20:33+07:00 — Atomic Step 2

- Tool: Codex
- Prompt: Replace API 2 FR-09 coupon scope with FR-08 checkout and align HW06 references.
- Output: Updated the skill, report templates, audit scope and working checklist; renamed the API 2 placeholder.

## 2026-12-04T17:13:48+07:00 — Atomic Step 1

- Tool (& Model used): Codex - GPT 6.1 Terra
- Prompt: Scaffold the HW06 submission structure and CI workflow placeholder.
- Output: Created empty HW06 deliverable files, tracking placeholders, and .github/workflows/api-tests.yml; preserved HW06/SKILLS.md.

