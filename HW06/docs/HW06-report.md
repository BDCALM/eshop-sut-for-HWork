### 4. Template `HW06/docs/HW06-report.md`

```markdown
# Báo Cáo Thực Hành Kiểm Thử API (HW06 – API Testing)

* **Môn học:** Kiểm thử phần mềm (`HW06-AI`)
* **Sinh viên:** Nguyễn Văn Bình Dương — **MSSV:** `23120242` — **Lớp:** `CQ2023/3` (HCMUS)
* **Hệ thống kiểm thử (SUT):** EShop (`https://github.com/ttbhanh/eshop-sut`)
* **Public GitHub Repository:** `https://github.com/BDCALM/eshop-sut-for-HWork`
* **Video Demo Agent Skill (YouTube):** `https://youtu.be/<video_id>`

---

## 1. Tổng Quan Môi Trường & Phạm Vi Kiểm Thử

### 1.1 Môi trường thực thi cục bộ
* **Thiết bị & Hệ điều hành:** `harry-ThinkPad-T14s-Gen-3` — Ubuntu 26.04 (Intel Core i7-1270P, 32 GB RAM)
* **Runtime & Database:** Node.js `v22.23.5`, Express, SQLite (`backend/server.js`, `backend/database.js`), Python 3
* **Base URL:** `http://localhost:3000`
* **Công cụ kiểm thử:** Postman, Newman CLI + `newman-reporter-htmlextra`, GitHub Actions

### 1.2 Tổ hợp 3 API được lựa chọn (Không trùng lặp trong nhóm)
| STT | Phân hệ (Pool) | Yêu cầu chức năng | Endpoint | Mục tiêu kiểm thử trọng tâm |
| :--- | :--- | :--- | :--- | :--- |
| 1 | **Pool A** | `FR-04` (Quản lý hồ sơ cá nhân) | `PUT /api/users/me` | Phân vùng dữ liệu `name`, `phone` (`0\d{9,10}`), `shipping_address`, bất biến `email`, xác thực JWT (`SEC-02`), chống leo thang quyền `role` (`SEC-06`) |
| 2 | **Pool B** | `FR-09` (Áp dụng mã giảm giá) | `POST /api/apply-coupon` | Đầy đủ 5 điều kiện `C1`–`C5`, giá trị biên `min_order_amount`, công thức tính `percent`/`fixed`, giới hạn lượt dùng/user |
| 3 | **Pool C** | `FR-18` & `FR-10` (Quản lý đơn hàng Admin) | `PUT /api/admin/orders/:id/status` | Máy trạng thái `pending` $\rightarrow$ `confirmed` $\rightarrow$ `shipping` $\rightarrow$ `delivered`, quy tắc hủy `canceled`, phân quyền Admin (`SEC-03`) |

---

## 2. Quy Trình Kiểm Thử Chi Tiết Cho 3 API

### 2.1 API 1 — Pool A: `PUT /api/users/me` (`FR-04`)

1. **Sinh Test Case bằng AI (Generate with AI — $\ge 35$ cases):**
   * *Phương pháp dẫn dắt:* Chia nhỏ theo từng bước (Phân tích đặc tả & phân hoạch miền $\rightarrow$ Phân tích giá trị biên BVA $\rightarrow$ Kiểm thử bảo mật `SEC-01`–`SEC-07` $\rightarrow$ Kiểm tra JSON Schema).
   * *Tổng số test case AI sinh ra:* `___` cases (chi tiết tại `HW06/test-cases/api1-fr04-users-me.md` và `HW06-test-cases.xlsx`).
2. **Kiểm Toán Thủ Công (Human Audit):**
   * Kết quả phân loại: **VALID:** `___` | **INVALID:** `___` | **INCOMPLETE:** `___`.
   * *Các điểm sai/thiếu tiêu biểu đã hiệu chỉnh:* *(Liệt kê các ca AI đặt sai mã trạng thái HTTP, thiếu kiểm tra persistence qua `GET /api/users/me`, hoặc hiểu nhầm quy tắc SĐT 10–11 chữ số bắt đầu bằng `0`)*.
3. **Mở Rộng Thủ Công (Extend — $\ge 5$ cases):**
   * Đã bổ sung `___` test case thủ công (`TC-FR04-EXT-01` đến `TC-FR04-EXT-05`).
   * *Lý do AI bỏ sót:* *(Phân tích nguyên nhân: ví dụ AI chỉ đọc `api_specification.md` mà bỏ qua ràng buộc `SEC-06` chống sửa `role` và định dạng SĐT trong `README.md`)*.
4. **Thực Thi & Bằng Chứng (Execute):**
   * Chạy qua Newman với header `X-Student-Id: 23120242`.
   * Kết quả: **Executed:** `___` | **Passed:** `___` | **Failed:** `___`.
5. **Lỗi Phát Hiện Được (Bugs):**
   * Liệt kê mã lỗi (`BUG-01`, ...) — xem chi tiết tại `HW06/docs/bug-report.md`.

---

### 2.2 API 2 — Pool B: `POST /api/apply-coupon` (`FR-09`)

1. **Sinh Test Case bằng AI ($\ge 35$ cases):**
   * *Tổng số test case AI sinh ra:* `___` cases (chi tiết tại `HW06/test-cases/api2-fr09-apply-coupon.md`).
2. **Kiểm Toán Thủ Công (Human Audit):**
   * Kết quả phân loại: **VALID:** `___` | **INVALID:** `___` | **INCOMPLETE:** `___`.
   * *Các điểm sai/thiếu tiêu biểu đã hiệu chỉnh:* *(Nêu rõ các ca AI tính sai công thức `percent`/`fixed`, bỏ sót biên `total_amount == min_order_amount`, hoặc sai điều kiện `C1`–`C5`)*.
3. **Mở Rộng Thủ Công (Extend — $\ge 5$ cases):**
   * Đã bổ sung `___` test case thủ công (`TC-FR09-EXT-01` đến `TC-FR09-EXT-05`).
   * *Lý do AI bỏ sót:* *(Ví dụ: trường hợp IDOR truyền `user_id` khác với chủ sở hữu JWT token, hoặc mã giảm giá cố định lớn hơn tổng giá trị đơn hàng)*.
4. **Thực Thi & Bằng Chứng (Execute):**
   * Kết quả: **Executed:** `___` | **Passed:** `___` | **Failed:** `___`.
5. **Lỗi Phát Hiện Được (Bugs):**
   * Liệt kê mã lỗi (`BUG-02`, ...) — xem chi tiết tại `HW06/docs/bug-report.md`.

---

### 2.3 API 3 — Pool C: `PUT /api/admin/orders/:id/status` (`FR-18` & `FR-10`)

1. **Sinh Test Case bằng AI ($\ge 35$ cases):**
   * *Tổng số test case AI sinh ra:* `___` cases (chi tiết tại `HW06/test-cases/api3-fr18-admin-order-status.md`).
2. **Kiểm Toán Thủ Công (Human Audit):**
   * Kết quả phân loại: **VALID:** `___` | **INVALID:** `___` | **INCOMPLETE:** `___`.
   * *Các điểm sai/thiếu tiêu biểu đã hiệu chỉnh:* *(Nêu rõ các ca AI không thiết lập trạng thái tiền điều kiện trước khi chuyển trạng thái, hoặc không gọi `GET /api/admin/orders` để xác minh dữ liệu lưu trong SQLite)*.
3. **Mở Rộng Thủ Công (Extend — $\ge 5$ cases):**
   * Đã bổ sung `___` test case thủ công (`TC-FR18-EXT-01` đến `TC-FR18-EXT-05`).
   * *Lý do AI bỏ sót:* *(Ví dụ: kiểm tra phân quyền dọc `SEC-03` dùng token user thường gọi endpoint Admin, hoặc chuyển đổi từ trạng thái kết thúc `delivered`/`canceled`)*.
4. **Thực Thi & Bằng Chứng (Execute):**
   * Kết quả: **Executed:** `___` | **Passed:** `___` | **Failed:** `___`.
5. **Lỗi Phát Hiện Được (Bugs):**
   * Liệt kê mã lỗi (`BUG-03`, ...) — xem chi tiết tại `HW06/docs/bug-report.md`.

---

## 3. Các Tính Năng Postman & Newman Đã Sử Dụng

1. **Collections & Folders:** Tổ chức theo 3 phân hệ (`API 1 - FR-04`, `API 2 - FR-09`, `API 3 - FR-18`) kèm thư mục Setup lấy JWT token tự động.
2. **Environments & Collection Variables:** Quản lý `baseUrl`, `studentId` (`23120242`), `userToken`, `adminToken`, `targetOrderId` linh hoạt giữa môi trường local và CI.
3. **Collection-level Pre-request Script:** Tự động chèn header `X-Student-Id: 23120242` vào 100% request và xuất log ra Postman Console.
4. **Test Assertion Scripts (`pm.test`):** Kiểm tra đa tầng gồm HTTP status code, `Content-Type`, JSON Schema/kiểu dữ liệu, bất biến nghiệp vụ và ranh giới bảo mật.
5. **Data-Driven Testing (Collection Runner + `--iteration-data`):** Chạy lặp dữ liệu biên và phân vùng từ các tệp `.csv` / `.json` trong `HW06/postman/data/`.
6. **Newman CLI & HTML Reporter (`htmlextra`):** Xuất báo cáo trực quan HTML và log JSON phục vụ phân tích tự động bằng Python (`parse_newman.py`).

### Bằng chứng Anti-Cheat (Header `X-Student-Id` & Hostname `localhost`)
* ![Postman Console X-Student-Id](../evidence/screenshots/postman-console-student-id.png)
* ![Newman Execution Localhost](../evidence/screenshots/newman-localhost-run.png)

---

## 4. Thiết Kế AI-Driven Test Generator Skill (G9.5)

* **Kiến trúc 4 giai đoạn:**
  1. *Spec & Constraint Extraction:* Trích xuất endpoint, schema đầu vào/đầu ra từ `api_specification.md` và đối chiếu quy tắc nghiệp vụ/bảo mật từ `README.md`.
  2. *Test Matrix Synthesis:* Sinh tự động các ca kiểm thử theo Phân hoạch tương đương, BVA 3 điểm, Máy trạng thái (`FR-10`) và Vector bảo mật (`SEC-01`–`SEC-07`).
  3. *Executable Artifact Emission:* Xuất bảng test case chuẩn hóa kèm assertion `pm.test` cho Postman/Newman.
  4. *Code-Grounded Self-Audit Gate:* Đối chiếu ngược với mã nguồn SUT để cảnh báo các giả định dễ gây dương tính giả trước khi thực thi.
* **Sơ đồ kiến trúc tự vẽ (Self-drawn Diagram):**
  * ![AI Test Generator Diagram](../evidence/diagrams/ai-test-generator-architecture.png)
* **Mã giả (Pseudocode):** Xem tệp `HW06/skills/test_generator_pseudocode.py`.
* **Video Demo:** `https://youtu.be/<video_id>`

---

## 5. Tích Hợp CI/CD (GitHub Actions)

* Workflow `.github/workflows/api-tests.yml` tự động khởi chạy backend EShop và thực thi bộ kiểm thử Newman trên mỗi lần đẩy mã nguồn.
* Chi tiết cấu hình và bằng chứng 2 lần chạy mẫu (1 All-Passing, 1 Single-Failing) được trình bày đầy đủ tại tệp `HW06/docs/cicd-report.md`.

---

## 6. Phụ Lục: Tuyên Bố Sử Dụng AI, AI Critique & Nhật Ký Kiểm Toán

* **Tuyên bố sử dụng AI:** *"I use AI tools for the following tasks: hỗ trợ phân tích đặc tả API, sinh bộ test case ban đầu theo từng bước, tạo script Postman/Newman, viết script Python phân tích báo cáo và tổng hợp bảng tính Excel. Toàn bộ kết quả đầu ra của AI đều được sinh viên rà soát, gắn nhãn kiểm toán, bổ sung trường hợp biên và kiểm chứng trên hệ thống thực."*
* **AI Critique (200–300 từ):** Xem chi tiết tại `HW06/docs/ai-critique.md` (và bản PDF đính kèm).
* **Nhật ký tương tác chi tiết (AI Audit Log):** Xem đầy đủ tại `HW06/docs/ai-audit-report.md` và `HW06/docs/prompt-log.md`.