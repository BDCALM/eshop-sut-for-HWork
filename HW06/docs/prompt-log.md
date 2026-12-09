## 2026-12-09T12:58:04+07:00 — T30–T31 AI audit và README

- Tool: Codex
- Prompt: Hoàn thiện AI Critique, AI Audit Report, README và Git log; xuất PDF và push.
- Output: Chuẩn bị báo cáo từ verdict hiện có và nhật ký; điểm tự đánh giá do sinh viên cung cấp là 60/100, không có link demo.

## 2026-12-09T12:54:28+07:00 — T27–T29 reports

- Tool: Codex
- Prompt: Xuất Excel test cases, hoàn thiện báo cáo chính, bug report và CI/CD có bằng chứng hai sample run.
- Output: Thêm script và workbook, cập nhật ba báo cáo, xác minh GitHub Actions và chụp hai trang run; PDF chưa xuất.

## 2026-12-09T12:41:26+07:00 — Chuẩn bị hai nhánh CI mẫu

- Tool: Codex
- Prompt: Commit thay đổi HW06 hiện tại và tạo hai nhánh mẫu CI xanh/đỏ cho assertion FR-08.
- Output: Chuẩn bị commit cơ sở, nhánh bỏ qua assertion FR-08 và nhánh giữ assertion FR-08; không push.

## 2026-12-09T12:37:55+07:00 — T25 GitHub Actions

- Tool: Codex
- Prompt: Cấu hình workflow khởi chạy backend nền, chờ health check và chạy Newman trên GitHub Actions.
- Output: Tạo workflow cho các bộ con chức năng; kiểm tra YAML/Bash và mô phỏng trên backend/SQLite tạm. FR-08 hiện có 3 assertion thất bại; GitHub Actions chưa được chạy.

## 2026-12-09T12:31:58+07:00 — T24 Newman chức năng

- Tool: Codex
- Prompt: Hoàn thiện collection, chạy Newman cho ba API, triage và tạo issues; bỏ qua observation-only.
- Output: Thêm folder FR-18 và chạy ba ca chức năng mỗi API trên backend/SQLite tạm; ghi báo cáo tóm tắt, tạo issue #34. T24 còn các phần chưa hoàn tất.

## 2026-12-09T12:28:33+07:00 — FR-18 kiểm thử bổ sung

- Tool: Codex
- Prompt: Đối chiếu các kịch bản Extend và kiểm tra tự động trên API trạng thái đơn.
- Output: Chạy EXT-01, EXT-03 và EXT-05 trên backend/SQLite tạm; ghi kết quả và các ca chưa chạy vào bảng FR-18.

## 2026-12-09T12:15:51+07:00 — T21 FR-18 / FR-10

- Tool: Codex
- Prompt: Sinh tối thiểu 35 test case trạng thái đơn, chạy tự động và viết hướng dẫn thủ công.
- Output: 38 ca; kiểm tra trạng thái trên backend/SQLite tạm; một ca phân quyền chưa chạy; lưu JSON và hướng dẫn.

## 2026-12-09T12:11:00+07:00 — T20 FR-08 phần chức năng

- Tool: Codex
- Prompt: Cập nhật collection/DDT API 2, chạy Newman, triage và tạo issues; bỏ qua ca observation-only.
- Output: Thêm và chạy TC-FR08-001–003 trong môi trường tạm; 3 assertion thất bại, tạo issue #33. Chưa hoàn tất các ca còn lại hoặc đính kèm ảnh trực tiếp.

## 2026-12-09T12:07:00+07:00 — FR-08 đề xuất Extend

- Tool: Codex
- Prompt: Đối chiếu năm kịch bản checkout bổ sung, cập nhật hướng dẫn và kiểm tra tự động.
- Output: Review mã và đặc tả cho năm ca; chạy EXT-03 với backend/SQLite tạm và ghi kết quả; bốn ca còn lại chưa chạy.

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

