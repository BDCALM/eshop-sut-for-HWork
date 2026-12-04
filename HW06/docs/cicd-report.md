# Báo Cáo Tích Hợp CI/CD Cho Kiểm Thử API — HW06

* **Sinh viên:** Nguyễn Văn Bình Dương — MSSV: `23120242` — Lớp: `CQ2023/3`
* **Repository:** `https://github.com/BDCALM/eshop-sut-for-HWork`
* **Tệp cấu hình Workflow:** `.github/workflows/api-tests.yml`
* **Công cụ thực thi:** GitHub Actions + Node.js `v22` + Newman (`cli`, `htmlextra`, `json`)

---

## 1. Kiến Trúc & Cấu Hình Pipeline (`.github/workflows/api-tests.yml`)

### 1.1 Cơ chế kích hoạt (Triggers)
* Pipeline tự động chạy khi có sự kiện `push` hoặc `pull_request` tác động tới mã nguồn backend (`backend/**`), bộ test API (`HW06/postman/**`), hoặc chính tệp workflow (`.github/workflows/api-tests.yml`).

### 1.2 Các bước thực thi chính (Pipeline Jobs & Steps)
1. **Checkout & Setup Runtime:** Tải mã nguồn repository và cài đặt Node.js `v22`.
2. **Install Dependencies:** Cài đặt các gói phụ thuộc cho `backend/` và cài đặt `newman` cùng `newman-reporter-htmlextra`.
3. **Reset & Start SUT in Background:** Khởi tạo lại dữ liệu SQLite sạch, khởi chạy `node backend/server.js` dưới nền (`&`) và chạy vòng lặp kiểm tra health-check tại `http://localhost:3000/api/products` cho tới khi backend sẵn sàng nhận request.
4. **Execute Newman API Suite:** Chạy bộ sưu tập `HW06/postman/eshop-hw06.postman_collection.json` kèm tệp môi trường `eshop-local.postman_environment.json` và dữ liệu DDT, truyền biến định danh `studentId=23120242` để tự động gắn header `X-Student-Id: 23120242`.
5. **Upload Test Artifacts:** Đính kèm tệp báo cáo `newman-report.html` và `newman-report.json` lên GitHub Actions Artifacts (sử dụng `if: always()` để lưu được log ngay cả khi pipeline thất bại).

### 1.3 Trích đoạn cấu hình Workflow
```yaml
# Dán nội dung thực tế của tệp .github/workflows/api-tests.yml tại đây

```

---

## 2. Bằng Chứng 2 Lần Chạy Mẫu (Sample Pipeline Runs)

### 2.1 Sample Run 1 — Toàn Bộ Test Case Đều Pass (All Passing)

* **Mục đích:** Chứng minh toàn bộ bộ kiểm thử API (đã hiệu chỉnh theo hành vi kiểm chứng) chạy thông suốt trên môi trường CI sạch.
* **Commit SHA:** `<commit_sha_pass>`
* **Link Commit trên GitHub:** `https://github.com/<username>/eshop-sut-for-HWork/commit/<commit_sha_pass>`
* **Link GitHub Actions Run:** `https://github.com/<username>/eshop-sut-for-HWork/actions/runs/<run_id_pass>`
* **Kết quả thực thi Newman:**
* Tổng số Requests / Iterations: `___`
* Tổng số Assertions: `___` — **Passed:** `___` — **Failed:** `0`
* Trạng thái Job: **Success (Green)**


* **Ảnh chụp màn hình GitHub Actions Run (All Passing):**


---

### 2.2 Sample Run 2 — Có Đúng 1 Test Case Fail (Single Failing Test)

* **Mục đích:** Chứng minh pipeline có khả năng phát hiện sai lệch (regression/defect) và chặn build thất bại khi có 1 assertion không đạt yêu cầu.
* **Commit SHA:** `<commit_sha_fail>`
* **Link Commit trên GitHub:** `https://github.com/<username>/eshop-sut-for-HWork/commit/<commit_sha_fail>`
* **Link GitHub Actions Run:** `https://github.com/<username>/eshop-sut-for-HWork/actions/runs/<run_id_fail>`
* **Chi tiết Test Case Fail:**
* **Tên Request / Test Case:** `TC-FR04-XXX` *(hoặc tên test case cụ thể làm fail)*
* **Nguyên nhân Fail:** *(Mô tả ngắn gọn assertion nào thất bại, ví dụ: kỳ vọng HTTP `403` khi user thường gửi `role: "admin"` nhưng SUT trả về HTTP `200`)*
* **Tổng số Assertions:** `___` — **Passed:** `___` — **Failed:** `1`
* Trạng thái Job: **Failure (Red)**


* **Ảnh chụp màn hình GitHub Actions Run (1 Test Failing):**

