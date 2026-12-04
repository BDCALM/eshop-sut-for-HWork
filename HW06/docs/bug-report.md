# Báo Cáo Lỗi (Bug Report) — HW06 API Testing

* **Sinh viên thực hiện:** Nguyễn Văn Bình Dương — MSSV: `23120242` — Lớp: `CQ2023/3`
* **Hệ thống kiểm thử (SUT):** EShop Backend API (`http://localhost:3000`)
* **Môi trường kiểm thử:** Ubuntu 26.04 (`harry-ThinkPad-T14s-Gen-3`), Node.js `v22.23.5`, SQLite, Postman / Newman
* **Trang quản lý Issues:** `https://github.com/BDCALM/eshop-sut-for-HWork/issues`

---

## 1. Bảng Tổng Hợp Các Lỗi Đã Phát Hiện

| Bug ID | Tiêu đề lỗi | API liên quan | Tham chiếu Spec | Mức độ (Severity) | AI có phát hiện? | Link GitHub Issue |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **BUG-01** | *(Tên lỗi ngắn gọn)* | `PUT /api/users/me` | `FR-04`, `SEC-06` | Critical / High / Medium | Không (Con người phát hiện) | `#1` |
| **BUG-02** | *(Tên lỗi ngắn gọn)* | `POST /api/apply-coupon` | `FR-09` (`C1`–`C5`) | High / Medium | Có / Không | `#2` |
| **BUG-03** | *(Tên lỗi ngắn gọn)* | `PUT /api/admin/orders/:id/status` | `FR-18`, `FR-10`, `SEC-03` | Critical / High | Không (Con người phát hiện) | `#3` |

---

## 2. Chi Tiết Từng Lỗi (Kèm Bằng Chứng GitHub Issues)

### BUG-01: [Tiêu đề lỗi]

* **API Endpoint:** `PUT /api/users/me`
* **Yêu cầu liên quan:** `FR-04` / `SEC-06`
* **Test Case phát hiện:** `TC-FR04-XXX`
* **Mức độ nghiêm trọng (Severity):** Critical / High / Medium / Low
* **Link GitHub Issue:** `https://github.com/<username>/eshop-sut-for-HWork/issues/1`
* **Điều kiện tiên quyết (Preconditions):**
  * Backend EShop đang chạy tại `http://localhost:3000`.
  * Đã đăng nhập bằng tài khoản user thường (`test@eshop.com`) và lấy được JWT token hợp lệ.
* **Các bước tái hiện (Request):**
  * **Method & URL:** `PUT http://localhost:3000/api/users/me`
  * **Headers:**
    ```text
    Authorization: Bearer <user_jwt_token>
    Content-Type: application/json
    X-Student-Id: 23120242
    ```
  * **Request Body:**
    ```json
    {
      "name": "Nguyen Van A"
    }
    ```
* **Kết quả mong đợi (Expected Result theo `README.md` & `api_specification.md`):**
  * *(Mô tả phản hồi HTTP status và dữ liệu mong đợi theo đặc tả)*
* **Kết quả thực tế (Actual Result):**
  * *(Mô tả HTTP status thực tế và nội dung JSON trả về)*
* **Phân tích nguyên nhân gốc rễ (Root Cause trong `backend/server.js`):**
  * *(Trích dẫn dòng code / logic xử lý trong `backend/server.js` gây ra sai lệch so với đặc tả)*
* **Ảnh chụp bằng chứng (GitHub Issue & Postman/Newman):**
  * ![BUG-01 GitHub Issue](../evidence/screenshots/bug-01-github-issue.png)
  * ![BUG-01 Postman Evidence](../evidence/screenshots/bug-01-execution.png)

---

*(Nhân bản mục `### BUG-0X` cho các lỗi tiếp theo)*