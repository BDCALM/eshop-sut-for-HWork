# Checklist Thực Hiện HW06 – API Testing

* **Môn học:** Kiểm thử phần mềm (HW06-AI)
* **Sinh viên:** Nguyễn Văn Bình Dương — MSSV: `23120242` — Lớp: `CQ2023/3`
* **Tổ hợp 3 API đã chọn (Không trùng lặp trong nhóm):**
  * **API 1 — Pool A (`FR-04` — Quản lý hồ sơ cá nhân):** `PUT /api/users/me`
  * **API 2 — Pool B (`FR-08` — Thanh toán):** `POST /api/checkout`
  * **API 3 — Pool C (`FR-18` & `FR-10` — Quản lý đơn hàng Admin):** `PUT /api/admin/orders/:id/status`
* **Deadline nộp bài Moodle:** *Theo link nộp bài trên Moodle (Không chấp nhận nộp trễ; thiếu bất kỳ tài liệu bắt buộc nào sẽ bị 0 điểm)*
* **Định dạng file nộp:** `23120242_HW06_AI_API_<SelfAssessedGrade>.zip`
* **Mục tiêu điểm tự đánh giá:** `___ / 100`

---

## Giai đoạn 1: Khởi tạo Môi trường, Repository & Cơ sở dữ liệu Nền (Setup)

* [x] **T01:** Chốt tổ hợp 3 API (`FR-04`, `FR-08`, `FR-18`) với các thành viên trong nhóm để đảm bảo không bị trùng lặp.
* [x] **T02:** Khởi tạo cấu trúc thư mục `HW06/` (`docs/`, `test-cases/`, `postman/data/`, `scripts/`, `reports/`, `skills/`, `evidence/`) và `.github/workflows/api-tests.yml` trên **Public GitHub Repository** (đã bật **GitHub Issues**).
* [x] **T03:** Cập nhật `/HW06/skills/SKILLS.md` với chi tiết 3 API đã chốt và duy trì ghi nhật ký AI vào `HW06/docs/prompt-log.md` (*Tên AI tool, Ngày giờ UTC+7, Prompt, Output*) sau mỗi lượt tương tác.
* [x] **T04:** Khởi động backend EShop tại `http://localhost:3000` (`cd backend && node server.js`), khảo sát mã nguồn thực tế của 3 API trong `backend/server.js` và `backend/database.js`.
* [x] **T05:** Cài đặt và kiểm tra **Postman**, **Newman** (`newman` + `newman-reporter-htmlextra`), và **Python 3** (xử lý log & xuất `.xlsx`).
* [x] **T06:** Viết script khôi phục dữ liệu nền sạch (`HW06/scripts/reset_db.sh` hoặc `.py`) đảm bảo trạng thái SQLite đồng nhất trước và sau mỗi đợt chạy Newman.
* [x] **T07:** Tạo Git commit cho bước khởi tạo cấu trúc, cập nhật `SKILLS.md` và script reset DB; cập nhật `HW06/docs/git-commit-log.txt`.

---

## Giai đoạn 2: Thiết kế & Demo Agent Skill — AI Test Generator (G9.5 — 10 điểm)

* [x] **T08:** Thiết kế kiến trúc **AI-driven API Test Generator** (đầu vào: `api_specification.md` + `README.md` $\rightarrow$ đầu ra: ma trận test case phân vùng/biên/trạng thái/bảo mật & script Postman).
* [x] **T09:** Tự tay vẽ sơ đồ kiến trúc (**Self-drawn Diagram**, không dùng AI vẽ) bằng draw.io / Excalidraw/ ... và xuất ảnh lưu vào `HW06/evidence/diagrams/`.
* [x] **T10:** Viết mã giả (**Pseudocode**) mô tả thuật toán sinh test case tự động lưu tại `HW06/skills/test_generator_pseudocode.py`.
* [ ] **T11:** Chạy thử nghiệm Skill trên trọn vẹn 1 API và quay **video demo** (khuyến khích) đăng lên YouTube chế độ Unlisted, lưu lại link.
* [x] **T12:** Tạo Git commit cho sơ đồ, pseudocode và tài liệu Agent Skill; cập nhật `HW06/docs/git-commit-log.txt`.

---

## Giai đoạn 3: Pipeline API 1 — Pool A: `PUT /api/users/me` (`FR-04`) (30 điểm)

* [x] **T13 (Generate with AI):** Dẫn dắt AI từng bước sinh **$\ge 35$ test case** cho `PUT /api/users/me` (phân hoạch miền, BVA `phone` 10–11 số bắt đầu bằng `0`, bất biến `email`, thiếu/sai JWT `SEC-02`, XSS `SEC-04`, leo thang đặc quyền `role: "admin"` `SEC-06`, schema). Tạo Git commit.
* [x] **T14 (Human Audit):** Tự rà soát toàn bộ test case AI sinh ra, gắn nhãn `VALID` / `INVALID` / `INCOMPLETE` kèm lập luận, chỉnh sửa các ca sai/thiếu. Tạo Git commit.
* [x] **T15 (Extend):** Tự viết thêm **$\ge 5$ test case** nâng cao mà AI bỏ sót kèm giải thích nguyên nhân AI bỏ sót. Tạo Git commit.
* [x] **T16 (Execute & Bug Triage):** Đưa bộ test API 1 vào Postman Collection (kèm file DDT `.csv`/`.json`), chạy Newman với header `X-Student-Id: 23120242`, đối chiếu lỗi với `backend/server.js` và báo cáo lên **GitHub Issues** kèm ảnh chụp. Tạo Git commit.

---

## Giai đoạn 4: Pipeline API 2 — Pool B: `POST /api/checkout` (`FR-08`) (30 điểm)

* [x] **T17 (Generate with AI):** Dẫn dắt AI từng bước sinh **$\ge 35$ test case** cho `POST /api/checkout` (bao phủ `total_amount`, `shipping_address`, JWT `SEC-02`, tính lại tổng từ giỏ hàng, từ chối giỏ trống và xóa giỏ sau thanh toán). Tạo Git commit.
* [ ] **T18 (Human Audit):** Tự rà soát và gắn nhãn `VALID` / `INVALID` / `INCOMPLETE` kèm lập luận cho từng test case của API 2, sửa các ca sai/thiếu. Tạo Git commit.
* [x] **T19 (Extend):** Tự viết thêm **$\ge 5$ test case** mà AI bỏ sót (dựa trên các thiếu sót được sinh viên phát hiện khi kiểm toán) kèm giải thích. Tạo Git commit.
* [ ] **T20 (Execute & Bug Triage):** Cập nhật Postman Collection & file DDT cho API 2, chạy Newman với `X-Student-Id: 23120242`, đối chiếu lỗi thực tế trong `backend/server.js` và tạo **GitHub Issues** kèm ảnh chụp. Tạo Git commit.

---

## Giai đoạn 5: Pipeline API 3 — Pool C: `PUT /api/admin/orders/:id/status` (`FR-18` & `FR-10`) (30 điểm)

* [x] **T21 (Generate with AI):** Dẫn dắt AI từng bước sinh **$\ge 35$ test case** cho `PUT /api/admin/orders/:id/status` (luồng hợp lệ `pending` $\rightarrow$ `confirmed` $\rightarrow$ `shipping` $\rightarrow$ `delivered`, hủy từ `pending`/`confirmed`, nhảy cóc/đi lùi trạng thái, sửa trạng thái kết thúc `delivered`/`canceled`, phân quyền `SEC-03`, `:id` biên/không hợp lệ). Tạo Git commit.
* [ ] **T22 (Human Audit):** Tự rà soát và gắn nhãn `VALID` / `INVALID` / `INCOMPLETE` kèm lập luận cho từng test case của API 3, sửa các ca sai/thiếu. Tạo Git commit.
* [x] **T23 (Extend):** Tự viết thêm **$\ge 5$ test case** mà AI bỏ sót kèm giải thích nguyên nhân. Tạo Git commit.
* [ ] **T24 (Execute & Bug Triage):** Hoàn thiện Postman Collection cho cả 3 API, chạy Newman toàn cục, xuất báo cáo HTML/JSON, phân tích log bằng `parse_newman.py` và log các lỗi tìm được lên **GitHub Issues** kèm ảnh chụp. Tạo Git commit.

---

## Giai đoạn 6: Tích hợp CI/CD & Hoàn thiện Báo cáo, Bảng tính Excel

* [ ] **T25 (CI/CD Pipeline):** Cấu hình `.github/workflows/api-tests.yml` khởi chạy `backend/server.js` nền, đợi health-check và chạy Newman trên GitHub Actions.
* [ ] **T26 (CI/CD 2 Sample Runs):** Tạo và lưu bằng chứng (link commit, link GitHub Actions run, ảnh chụp log) cho **2 commit mẫu**:
  * **Sample Commit 1 (All Passing):** Pipeline chạy xanh 100% test case.
  * **Sample Commit 2 (Single Failing Test):** Pipeline chạy thất bại ở đúng 1 test case minh họa.
* [ ] **T27 (Excel Test Cases & Summary):** Chạy script `HW06/scripts/export_excel.py` xuất toàn bộ test case của 3 API và bảng tổng kết ra `HW06/test-cases/HW06-test-cases.xlsx`.
* [ ] **T28 (Main Report & Bug Report):** Hoàn thiện `HW06/docs/HW06-report.md` và `HW06/docs/bug-report.md`; xuất sang **PDF**.
* [ ] **T29 (CI/CD Report):** Hoàn thiện `HW06/docs/cicd-report.md` kèm ảnh chụp và link 2 sample runs; xuất sang **PDF**.
* [ ] **T30 (AI Audit Report & AI Critique):**
  * Viết đoạn **AI Critique** dài **200–300 từ** (`HW06/docs/ai-critique.md` + `.pdf`).
  * Hoàn thiện **AI Audit Report** (`HW06/docs/ai-audit-report.md` + `.pdf`) kèm lời tuyên bố dùng AI bắt buộc và bảng nhật ký chi tiết.
* [ ] **T31 (README & Git Commit Log):** Hoàn thiện `HW06/README.md` (bảng tự đánh giá điểm, bảng tổng kết số liệu, link GitHub Repo, link YouTube demo), cập nhật `HW06/docs/git-commit-log.txt` và push lên GitHub.

---

## Giai đoạn 7: Kiểm tra Chéo Anti-Cheat & Đóng gói Nộp bài
* [ ] **T11:** Chạy thử nghiệm Skill trên trọn vẹn 1 API và quay **video demo** (khuyến khích) đăng lên YouTube chế độ Unlisted, lưu lại link.
* [ ] **T32 (Kiểm tra bằng chứng chống gian lận):**
  * Ảnh chụp **Postman Console** hiển thị header `X-Student-Id: 23120242` từ Pre-request Script.
  * Báo cáo Newman hiển thị hostname `localhost` / `127.0.0.1` (hoặc CI runner).
  * Sơ đồ AI Test Generator (G9.5) là sơ đồ **tự vẽ**.
  * Đoạn AI Critique nằm đúng trong khoảng **200–300 từ**.
* [ ] **T33 (Kiểm tra đủ tệp bắt buộc trong `.zip`):** `README.md`, `HW06-report` (`.md` + `.pdf`), `cicd-report` (`.md` + `.pdf`), `bug-report` (`.md` + `.pdf`), `HW06-test-cases.xlsx`, Postman Collection (`.json`) + Newman HTML report, Sơ đồ tự vẽ + Pseudocode, `ai-audit-report` (`.md` + `.pdf`), `ai-critique` (`.md` + `.pdf`), `git-commit-log.txt`.
* [ ] **T34 (Nộp bài):** Nén thành `23120242_HW06_AI_API_<SelfAssessedGrade>.zip` và nộp lên **Moodle** đúng hạn.