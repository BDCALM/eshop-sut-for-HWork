# AI Audit Report — HW06

**Khoa Công nghệ Thông tin — Trường Đại học Khoa học Tự nhiên, ĐHQG-HCM**

## 1. Thông tin sinh viên

| Mục | Giá trị |
| --- | --- |
| Họ tên | NGUYỄN VĂN BÌNH DƯƠNG |
| MSSV | 23120242 |
| Lớp | CQ2023/3 |
| Bài tập | HW06 — API Testing |
| Công cụ AI được ghi trong nhật ký | Codex; Gemini 4 Hydrogen |
| Giảng viên | Thầy Lâm Quang Vũ |

## 2. Phạm vi và xuất xứ dữ liệu

Báo cáo tổng hợp audit thiết kế của **112 test case chính**: 38 FR-04, 36 FR-08 và 38 FR-18. Verdict và ghi chú lấy từ bảng do sinh viên cung cấp hoặc xác nhận; các ca chưa có verdict được giữ `PENDING_HUMAN_AUDIT`. Ca mở rộng được ghi riêng trong tệp test và không tính vào bảng chính này.

Nhật ký [prompt-log.md](prompt-log.md) lưu thời gian, công cụ, prompt và output theo mức chi tiết hiện có; nhiều mục chỉ là **tóm tắt**, không phải toàn văn prompt hoặc bản gốc output. Các dòng bên dưới dẫn tới bản test hiện tại, có thể đã chỉnh sửa sau khi AI sinh, và không được trình bày là output gốc nguyên văn. Cần bổ sung prompt/output gốc hoặc ảnh có chú thích nếu biểu mẫu AI-02 yêu cầu.

## 3. Bảng audit test case

| Prompt + công cụ / ID | Output hiện có | Verdict sinh viên | Lý do ghi nhận | Bản sửa sinh viên |
| --- | --- | --- | --- | --- |
| [TC-FR04-001](../test-cases/api1-fr04-users-me.md) — Codex, xem prompt log | Update profile with all nominal fields | VALID | Accurate nominal update and follow-up GET persistence check per FR-04. | Xem bảng test hiện tại; thay đổi cụ thể chưa được ghi riêng. |
| [TC-FR04-002](../test-cases/api1-fr04-users-me.md) — Codex, xem prompt log | Update profile with only name provided | INCOMPLETE | Expected status is NS; partial versus full PUT semantics and exact HTTP status are unspecified. | Xem bảng test hiện tại; thay đổi cụ thể chưa được ghi riêng. |
| [TC-FR04-003](../test-cases/api1-fr04-users-me.md) — Codex, xem prompt log | Update profile with only shipping_address provided | INCOMPLETE | Expected status is NS; partial versus full PUT semantics and exact HTTP status are unspecified. | Xem bảng test hiện tại; thay đổi cụ thể chưa được ghi riêng. |
| [TC-FR04-004](../test-cases/api1-fr04-users-me.md) — Codex, xem prompt log | Update profile with only phone provided | INCOMPLETE | Expected status is NS; partial versus full PUT semantics and exact HTTP status are unspecified. | Xem bảng test hiện tại; thay đổi cụ thể chưa được ghi riêng. |
| [TC-FR04-005](../test-cases/api1-fr04-users-me.md) — Codex, xem prompt log | Update phone with 9 digits below lower bound | VALID | Correct BVA and phone format rules (0 prefix, 10–11 digits per FR-04); execution failures reflect a SUT validation defect. | Xem bảng test hiện tại; thay đổi cụ thể chưa được ghi riêng. |
| [TC-FR04-006](../test-cases/api1-fr04-users-me.md) — Codex, xem prompt log | Update phone with 10 digits at lower bound | VALID | Correct BVA and phone format rules (0 prefix, 10–11 digits per FR-04); execution failures reflect a SUT validation defect. | Xem bảng test hiện tại; thay đổi cụ thể chưa được ghi riêng. |
| [TC-FR04-007](../test-cases/api1-fr04-users-me.md) — Codex, xem prompt log | Update phone with 11 digits at upper bound | VALID | Correct BVA and phone format rules (0 prefix, 10–11 digits per FR-04); execution failures reflect a SUT validation defect. | Xem bảng test hiện tại; thay đổi cụ thể chưa được ghi riêng. |
| [TC-FR04-008](../test-cases/api1-fr04-users-me.md) — Codex, xem prompt log | Update phone with 12 digits above upper bound | VALID | Correct BVA and phone format rules (0 prefix, 10–11 digits per FR-04); execution failures reflect a SUT validation defect. | Xem bảng test hiện tại; thay đổi cụ thể chưa được ghi riêng. |
| [TC-FR04-009](../test-cases/api1-fr04-users-me.md) — Codex, xem prompt log | Update phone with nonzero first digit | VALID | Correct BVA and phone format rules (0 prefix, 10–11 digits per FR-04); execution failures reflect a SUT validation defect. | Xem bảng test hiện tại; thay đổi cụ thể chưa được ghi riêng. |
| [TC-FR04-010](../test-cases/api1-fr04-users-me.md) — Codex, xem prompt log | Update phone with international prefix | VALID | Correct BVA and phone format rules (0 prefix, 10–11 digits per FR-04); execution failures reflect a SUT validation defect. | Xem bảng test hiện tại; thay đổi cụ thể chưa được ghi riêng. |
| [TC-FR04-011](../test-cases/api1-fr04-users-me.md) — Codex, xem prompt log | Update phone with alphabetic character | VALID | Correct BVA and phone format rules (0 prefix, 10–11 digits per FR-04); execution failures reflect a SUT validation defect. | Xem bảng test hiện tại; thay đổi cụ thể chưa được ghi riêng. |
| [TC-FR04-012](../test-cases/api1-fr04-users-me.md) — Codex, xem prompt log | Update phone with special character | VALID | Correct BVA and phone format rules (0 prefix, 10–11 digits per FR-04); execution failures reflect a SUT validation defect. | Xem bảng test hiện tại; thay đổi cụ thể chưa được ghi riêng. |
| [TC-FR04-013](../test-cases/api1-fr04-users-me.md) — Codex, xem prompt log | Update phone with empty string | VALID | Correct BVA and phone format rules (0 prefix, 10–11 digits per FR-04); execution failures reflect a SUT validation defect. | Xem bảng test hiện tại; thay đổi cụ thể chưa được ghi riêng. |
| [TC-FR04-014](../test-cases/api1-fr04-users-me.md) — Codex, xem prompt log | Update phone with null value | VALID | Correct BVA and phone format rules (0 prefix, 10–11 digits per FR-04); execution failures reflect a SUT validation defect. | Xem bảng test hiện tại; thay đổi cụ thể chưa được ghi riêng. |
| [TC-FR04-015](../test-cases/api1-fr04-users-me.md) — Codex, xem prompt log | Update name with integer | INCOMPLETE | Uses NS instead of asserting HTTP 400 rejection for non-string JSON types. | Xem bảng test hiện tại; thay đổi cụ thể chưa được ghi riêng. |
| [TC-FR04-016](../test-cases/api1-fr04-users-me.md) — Codex, xem prompt log | Update name with boolean | INCOMPLETE | Uses NS instead of asserting HTTP 400 rejection for non-string JSON types. | Xem bảng test hiện tại; thay đổi cụ thể chưa được ghi riêng. |
| [TC-FR04-017](../test-cases/api1-fr04-users-me.md) — Codex, xem prompt log | Update name with array | INCOMPLETE | Uses NS instead of asserting HTTP 400 rejection for non-string JSON types. | Xem bảng test hiện tại; thay đổi cụ thể chưa được ghi riêng. |
| [TC-FR04-018](../test-cases/api1-fr04-users-me.md) — Codex, xem prompt log | Verify only own profile changes after update | INVALID | Duplicates TC-FR04-001 nominal payload N without a cross-user IDOR attack vector. | Xem bảng test hiện tại; thay đổi cụ thể chưa được ghi riêng. |
| [TC-FR04-019](../test-cases/api1-fr04-users-me.md) — Codex, xem prompt log | Update profile while attempting to change email | INCOMPLETE | Uses NS; does not specify whether the API must reject (400) or ignore (200) email modification. | Xem bảng test hiện tại; thay đổi cụ thể chưa được ghi riêng. |
| [TC-FR04-020](../test-cases/api1-fr04-users-me.md) — Codex, xem prompt log | Reject profile update with missing Authorization header | VALID | Complete JWT authentication boundary checks per SEC-02. | Xem bảng test hiện tại; thay đổi cụ thể chưa được ghi riêng. |
| [TC-FR04-021](../test-cases/api1-fr04-users-me.md) — Codex, xem prompt log | Reject profile update with empty bearer token | VALID | Complete JWT authentication boundary checks per SEC-02. | Xem bảng test hiện tại; thay đổi cụ thể chưa được ghi riêng. |
| [TC-FR04-022](../test-cases/api1-fr04-users-me.md) — Codex, xem prompt log | Reject profile update with malformed JWT | VALID | Complete JWT authentication boundary checks per SEC-02. | Xem bảng test hiện tại; thay đổi cụ thể chưa được ghi riêng. |
| [TC-FR04-023](../test-cases/api1-fr04-users-me.md) — Codex, xem prompt log | Reject profile update with expired JWT | VALID | Complete JWT authentication boundary checks per SEC-02. | Xem bảng test hiện tại; thay đổi cụ thể chưa được ghi riêng. |
| [TC-FR04-024](../test-cases/api1-fr04-users-me.md) — Codex, xem prompt log | Reject profile update with tampered JWT signature | VALID | Complete JWT authentication boundary checks per SEC-02. | Xem bảng test hiện tại; thay đổi cụ thể chưa được ghi riêng. |
| [TC-FR04-025](../test-cases/api1-fr04-users-me.md) — Codex, xem prompt log | Prevent role mass assignment to admin | VALID | Tests role mass assignment per FR-04 and SEC-06 with fresh token verification; execution failure confirms a SUT vulnerability. | Xem bảng test hiện tại; thay đổi cụ thể chưa được ghi riêng. |
| [TC-FR04-026](../test-cases/api1-fr04-users-me.md) — Codex, xem prompt log | Prevent role mass assignment to moderator | VALID | Tests role mass assignment per FR-04 and SEC-06 with fresh token verification; execution failure confirms a SUT vulnerability. | Xem bảng test hiện tại; thay đổi cụ thể chưa được ghi riêng. |
| [TC-FR04-027](../test-cases/api1-fr04-users-me.md) — Codex, xem prompt log | Handle name with script payload | INCOMPLETE | API-level assertions alone cannot prove SEC-04 XSS mitigation; UI rendering verification is required. | Xem bảng test hiện tại; thay đổi cụ thể chưa được ghi riêng. |
| [TC-FR04-028](../test-cases/api1-fr04-users-me.md) — Codex, xem prompt log | Handle shipping_address with script payload | INCOMPLETE | API-level assertions alone cannot prove SEC-04 XSS mitigation; UI rendering verification is required. | Xem bảng test hiện tại; thay đổi cụ thể chưa được ghi riêng. |
| [TC-FR04-029](../test-cases/api1-fr04-users-me.md) — Codex, xem prompt log | Handle name with image event payload | INCOMPLETE | API-level assertions alone cannot prove SEC-04 XSS mitigation; UI rendering verification is required. | Xem bảng test hiện tại; thay đổi cụ thể chưa được ghi riêng. |
| [TC-FR04-030](../test-cases/api1-fr04-users-me.md) — Codex, xem prompt log | Handle shipping_address with image event payload | INCOMPLETE | API-level assertions alone cannot prove SEC-04 XSS mitigation; UI rendering verification is required. | Xem bảng test hiện tại; thay đổi cụ thể chưa được ghi riêng. |
| [TC-FR04-031](../test-cases/api1-fr04-users-me.md) — Codex, xem prompt log | Handle SQL injection in name with predicate | INCOMPLETE | Uses NS and lacks cross-user (User B) integrity checks to verify SQLi non-impact. | Xem bảng test hiện tại; thay đổi cụ thể chưa được ghi riêng. |
| [TC-FR04-032](../test-cases/api1-fr04-users-me.md) — Codex, xem prompt log | Handle SQL injection in shipping_address with DDL payload | INCOMPLETE | Uses NS and lacks cross-user (User B) integrity checks to verify SQLi non-impact. | Xem bảng test hiện tại; thay đổi cụ thể chưa được ghi riêng. |
| [TC-FR04-033](../test-cases/api1-fr04-users-me.md) — Codex, xem prompt log | Verify profile update response JSON content type | VALID | Contract checks for JSON Content-Type, response schema keys/types, and malformed JSON (400). | Xem bảng test hiện tại; thay đổi cụ thể chưa được ghi riêng. |
| [TC-FR04-034](../test-cases/api1-fr04-users-me.md) — Codex, xem prompt log | Inspect profile response keys and value types | VALID | Contract checks for JSON Content-Type, response schema keys/types, and malformed JSON (400). | Xem bảng test hiện tại; thay đổi cụ thể chưa được ghi riêng. |
| [TC-FR04-035](../test-cases/api1-fr04-users-me.md) — Codex, xem prompt log | Reject profile update with malformed JSON | VALID | Contract checks for JSON Content-Type, response schema keys/types, and malformed JSON (400). | Xem bảng test hiện tại; thay đổi cụ thể chưa được ghi riêng. |
| [TC-FR04-036](../test-cases/api1-fr04-users-me.md) — Codex, xem prompt log | Update profile with an empty JSON object | INCOMPLETE | Uses NS for empty object; expected rejection (400) or no-op status is undefined. | Xem bảng test hiện tại; thay đổi cụ thể chưa được ghi riêng. |
| [TC-FR04-037](../test-cases/api1-fr04-users-me.md) — Codex, xem prompt log | Exclude sensitive data from profile update response | VALID | Security check against leaking password/resetToken. | Xem bảng test hiện tại; thay đổi cụ thể chưa được ghi riêng. |
| [TC-FR04-038](../test-cases/api1-fr04-users-me.md) — Codex, xem prompt log | Inspect profile retrieval for sensitive data leakage | VALID | Security check against leaking password/resetToken; TC-FR04-038 failure exposes a GET profile data leak. | Xem bảng test hiện tại; thay đổi cụ thể chưa được ghi riêng. |
| [TC-FR08-001](../test-cases/api2-fr08-checkout.md) — Codex, xem prompt log | Thanh toán một sản phẩm | VALID | Accurate nominal checkout flows verify order creation, server-side cart totals and cart clearing per FR-08; execution failures expose SUT defects. | Xem bảng test hiện tại; thay đổi cụ thể chưa được ghi riêng. |
| [TC-FR08-002](../test-cases/api2-fr08-checkout.md) — Codex, xem prompt log | Thanh toán hai sản phẩm khác nhau | VALID | Accurate nominal checkout flows verify order creation, server-side cart totals and cart clearing per FR-08; execution failures expose SUT defects. | Xem bảng test hiện tại; thay đổi cụ thể chưa được ghi riêng. |
| [TC-FR08-003](../test-cases/api2-fr08-checkout.md) — Codex, xem prompt log | Thanh toán số lượng hai | VALID | Accurate nominal checkout flows verify order creation, server-side cart totals and cart clearing per FR-08; execution failures expose SUT defects. | Xem bảng test hiện tại; thay đổi cụ thể chưa được ghi riêng. |
| [TC-FR08-004](../test-cases/api2-fr08-checkout.md) — Codex, xem prompt log | Tổng client nhỏ hơn giỏ | VALID | Tests modified client total_amount values against server-side cart calculation per FR-08. | Xem bảng test hiện tại; thay đổi cụ thể chưa được ghi riêng. |
| [TC-FR08-005](../test-cases/api2-fr08-checkout.md) — Codex, xem prompt log | Tổng client lớn hơn giỏ | VALID | Tests modified client total_amount values against server-side cart calculation per FR-08. | Xem bảng test hiện tại; thay đổi cụ thể chưa được ghi riêng. |
| [TC-FR08-006](../test-cases/api2-fr08-checkout.md) — Codex, xem prompt log | Tổng client bằng 0 | VALID | Tests modified client total_amount values against server-side cart calculation per FR-08. | Xem bảng test hiện tại; thay đổi cụ thể chưa được ghi riêng. |
| [TC-FR08-007](../test-cases/api2-fr08-checkout.md) — Codex, xem prompt log | Tổng client âm | VALID | Tests modified client total_amount values against server-side cart calculation per FR-08. | Xem bảng test hiện tại; thay đổi cụ thể chưa được ghi riêng. |
| [TC-FR08-008](../test-cases/api2-fr08-checkout.md) — Codex, xem prompt log | Tổng client là số thập phân | VALID | Tests modified client total_amount values against server-side cart calculation per FR-08. | Xem bảng test hiện tại; thay đổi cụ thể chưa được ghi riêng. |
| [TC-FR08-009](../test-cases/api2-fr08-checkout.md) — Codex, xem prompt log | Tổng client là chuỗi | INCOMPLETE | Non-numeric or missing total_amount lacks a defined reject (400) versus ignore oracle. | Xem bảng test hiện tại; thay đổi cụ thể chưa được ghi riêng. |
| [TC-FR08-010](../test-cases/api2-fr08-checkout.md) — Codex, xem prompt log | Tổng client là null | INCOMPLETE | Non-numeric or missing total_amount lacks a defined reject (400) versus ignore oracle. | Xem bảng test hiện tại; thay đổi cụ thể chưa được ghi riêng. |
| [TC-FR08-011](../test-cases/api2-fr08-checkout.md) — Codex, xem prompt log | Thiếu total_amount | INCOMPLETE | Non-numeric or missing total_amount lacks a defined reject (400) versus ignore oracle. | Xem bảng test hiện tại; thay đổi cụ thể chưa được ghi riêng. |
| [TC-FR08-012](../test-cases/api2-fr08-checkout.md) — Codex, xem prompt log | Tổng client là boolean | INCOMPLETE | Non-numeric or missing total_amount lacks a defined reject (400) versus ignore oracle. | Xem bảng test hiện tại; thay đổi cụ thể chưa được ghi riêng. |
| [TC-FR08-013](../test-cases/api2-fr08-checkout.md) — Codex, xem prompt log | Tổng client là mảng | INCOMPLETE | Non-numeric or missing total_amount lacks a defined reject (400) versus ignore oracle. | Xem bảng test hiện tại; thay đổi cụ thể chưa được ghi riêng. |
| [TC-FR08-014](../test-cases/api2-fr08-checkout.md) — Codex, xem prompt log | Tổng client bằng giá trị biên lớn | VALID | Upper integer boundary checks that client amount cannot override cart total. | Xem bảng test hiện tại; thay đổi cụ thể chưa được ghi riêng. |
| [TC-FR08-015](../test-cases/api2-fr08-checkout.md) — Codex, xem prompt log | Giỏ trống với tổng bằng 0 | VALID | Empty-cart rejection check before order creation. | Xem bảng test hiện tại; thay đổi cụ thể chưa được ghi riêng. |
| [TC-FR08-016](../test-cases/api2-fr08-checkout.md) — Codex, xem prompt log | Giỏ trống với tổng dương | VALID | Empty-cart rejection check before order creation. | Xem bảng test hiện tại; thay đổi cụ thể chưa được ghi riêng. |
| [TC-FR08-017](../test-cases/api2-fr08-checkout.md) — Codex, xem prompt log | Xóa giỏ sau thanh toán | INVALID | Duplicate of TC-FR08-001 nominal checkout and cart-clearing assertion. | Xem bảng test hiện tại; thay đổi cụ thể chưa được ghi riêng. |
| [TC-FR08-018](../test-cases/api2-fr08-checkout.md) — Codex, xem prompt log | Thanh toán lần hai sau thành công | VALID | Stateful double-checkout checks rejection after cart clearing. | Xem bảng test hiện tại; thay đổi cụ thể chưa được ghi riêng. |
| [TC-FR08-019](../test-cases/api2-fr08-checkout.md) — Codex, xem prompt log | Giỏ của người dùng khác không thay đổi | VALID | Checks cart isolation between users. | Xem bảng test hiện tại; thay đổi cụ thể chưa được ghi riêng. |
| [TC-FR08-020](../test-cases/api2-fr08-checkout.md) — Codex, xem prompt log | Không có Authorization | VALID | JWT authentication boundary checks per SEC-02. | Xem bảng test hiện tại; thay đổi cụ thể chưa được ghi riêng. |
| [TC-FR08-021](../test-cases/api2-fr08-checkout.md) — Codex, xem prompt log | Bearer rỗng | VALID | JWT authentication boundary checks per SEC-02. | Xem bảng test hiện tại; thay đổi cụ thể chưa được ghi riêng. |
| [TC-FR08-022](../test-cases/api2-fr08-checkout.md) — Codex, xem prompt log | Token không hợp lệ | VALID | JWT authentication boundary checks per SEC-02. | Xem bảng test hiện tại; thay đổi cụ thể chưa được ghi riêng. |
| [TC-FR08-023](../test-cases/api2-fr08-checkout.md) — Codex, xem prompt log | Sai lược đồ Authorization | VALID | JWT authentication boundary checks per SEC-02. | Xem bảng test hiện tại; thay đổi cụ thể chưa được ghi riêng. |
| [TC-FR08-024](../test-cases/api2-fr08-checkout.md) — Codex, xem prompt log | Địa chỉ tiếng Việt | INCOMPLETE | OBSERVATION_ONLY; lacks assumed 200 and persisted shipping_address verification via order retrieval. | Xem bảng test hiện tại; thay đổi cụ thể chưa được ghi riêng. |
| [TC-FR08-025](../test-cases/api2-fr08-checkout.md) — Codex, xem prompt log | Địa chỉ một ký tự | INCOMPLETE | OBSERVATION_ONLY; lacks assumed 200 and persisted shipping_address verification via order retrieval. | Xem bảng test hiện tại; thay đổi cụ thể chưa được ghi riêng. |
| [TC-FR08-026](../test-cases/api2-fr08-checkout.md) — Codex, xem prompt log | Địa chỉ rỗng | INCOMPLETE | Address boundary and negative cases lack explicit rejection or persistence oracles. | Xem bảng test hiện tại; thay đổi cụ thể chưa được ghi riêng. |
| [TC-FR08-027](../test-cases/api2-fr08-checkout.md) — Codex, xem prompt log | Địa chỉ khoảng trắng | INCOMPLETE | Address boundary and negative cases lack explicit rejection or persistence oracles. | Xem bảng test hiện tại; thay đổi cụ thể chưa được ghi riêng. |
| [TC-FR08-028](../test-cases/api2-fr08-checkout.md) — Codex, xem prompt log | Địa chỉ null | INCOMPLETE | Address boundary and negative cases lack explicit rejection or persistence oracles. | Xem bảng test hiện tại; thay đổi cụ thể chưa được ghi riêng. |
| [TC-FR08-029](../test-cases/api2-fr08-checkout.md) — Codex, xem prompt log | Thiếu shipping_address | INCOMPLETE | Address boundary and negative cases lack explicit rejection or persistence oracles. | Xem bảng test hiện tại; thay đổi cụ thể chưa được ghi riêng. |
| [TC-FR08-030](../test-cases/api2-fr08-checkout.md) — Codex, xem prompt log | Địa chỉ dạng số | INCOMPLETE | Address boundary and negative cases lack explicit rejection or persistence oracles. | Xem bảng test hiện tại; thay đổi cụ thể chưa được ghi riêng. |
| [TC-FR08-031](../test-cases/api2-fr08-checkout.md) — Codex, xem prompt log | Địa chỉ dạng mảng | INCOMPLETE | Address boundary and negative cases lack explicit rejection or persistence oracles. | Xem bảng test hiện tại; thay đổi cụ thể chưa được ghi riêng. |
| [TC-FR08-032](../test-cases/api2-fr08-checkout.md) — Codex, xem prompt log | Địa chỉ dài 256 ký tự | INCOMPLETE | Address boundary and negative cases lack explicit rejection or persistence oracles. | Xem bảng test hiện tại; thay đổi cụ thể chưa được ghi riêng. |
| [TC-FR08-033](../test-cases/api2-fr08-checkout.md) — Codex, xem prompt log | Body JSON rỗng | INCOMPLETE | Empty body, malformed JSON or text/plain lacks a concrete 400/415 rejection assertion. | Xem bảng test hiện tại; thay đổi cụ thể chưa được ghi riêng. |
| [TC-FR08-034](../test-cases/api2-fr08-checkout.md) — Codex, xem prompt log | JSON sai cú pháp | INCOMPLETE | Empty body, malformed JSON or text/plain lacks a concrete 400/415 rejection assertion. | Xem bảng test hiện tại; thay đổi cụ thể chưa được ghi riêng. |
| [TC-FR08-035](../test-cases/api2-fr08-checkout.md) — Codex, xem prompt log | Content-Type không phải JSON | INCOMPLETE | Empty body, malformed JSON or text/plain lacks a concrete 400/415 rejection assertion. | Xem bảng test hiện tại; thay đổi cụ thể chưa được ghi riêng. |
| [TC-FR08-036](../test-cases/api2-fr08-checkout.md) — Codex, xem prompt log | Không tiết lộ dữ liệu nhạy cảm | VALID | Response contract checks that sensitive credentials are not leaked. | Xem bảng test hiện tại; thay đổi cụ thể chưa được ghi riêng. |
| [TC-FR18-001](../test-cases/api3-fr18-admin-order-status.md) — Codex, xem prompt log | pending → pending | PENDING_HUMAN_AUDIT | Sinh viên chưa ghi lý do riêng trong bảng test. | Xem bảng test hiện tại; thay đổi cụ thể chưa được ghi riêng. |
| [TC-FR18-002](../test-cases/api3-fr18-admin-order-status.md) — Codex, xem prompt log | pending → confirmed | VALID | Sinh viên chưa ghi lý do riêng trong bảng test. | Xem bảng test hiện tại; thay đổi cụ thể chưa được ghi riêng. |
| [TC-FR18-003](../test-cases/api3-fr18-admin-order-status.md) — Codex, xem prompt log | pending → shipping | VALID | Sinh viên chưa ghi lý do riêng trong bảng test. | Xem bảng test hiện tại; thay đổi cụ thể chưa được ghi riêng. |
| [TC-FR18-004](../test-cases/api3-fr18-admin-order-status.md) — Codex, xem prompt log | pending → delivered | VALID | Sinh viên chưa ghi lý do riêng trong bảng test. | Xem bảng test hiện tại; thay đổi cụ thể chưa được ghi riêng. |
| [TC-FR18-005](../test-cases/api3-fr18-admin-order-status.md) — Codex, xem prompt log | pending → canceled | VALID | Sinh viên chưa ghi lý do riêng trong bảng test. | Xem bảng test hiện tại; thay đổi cụ thể chưa được ghi riêng. |
| [TC-FR18-006](../test-cases/api3-fr18-admin-order-status.md) — Codex, xem prompt log | confirmed → pending | VALID | Sinh viên chưa ghi lý do riêng trong bảng test. | Xem bảng test hiện tại; thay đổi cụ thể chưa được ghi riêng. |
| [TC-FR18-007](../test-cases/api3-fr18-admin-order-status.md) — Codex, xem prompt log | confirmed → confirmed | PENDING_HUMAN_AUDIT | Sinh viên chưa ghi lý do riêng trong bảng test. | Xem bảng test hiện tại; thay đổi cụ thể chưa được ghi riêng. |
| [TC-FR18-008](../test-cases/api3-fr18-admin-order-status.md) — Codex, xem prompt log | confirmed → shipping | VALID | Sinh viên chưa ghi lý do riêng trong bảng test. | Xem bảng test hiện tại; thay đổi cụ thể chưa được ghi riêng. |
| [TC-FR18-009](../test-cases/api3-fr18-admin-order-status.md) — Codex, xem prompt log | confirmed → delivered | VALID | Sinh viên chưa ghi lý do riêng trong bảng test. | Xem bảng test hiện tại; thay đổi cụ thể chưa được ghi riêng. |
| [TC-FR18-010](../test-cases/api3-fr18-admin-order-status.md) — Codex, xem prompt log | confirmed → canceled | VALID | Sinh viên chưa ghi lý do riêng trong bảng test. | Xem bảng test hiện tại; thay đổi cụ thể chưa được ghi riêng. |
| [TC-FR18-011](../test-cases/api3-fr18-admin-order-status.md) — Codex, xem prompt log | shipping → pending | VALID | Sinh viên chưa ghi lý do riêng trong bảng test. | Xem bảng test hiện tại; thay đổi cụ thể chưa được ghi riêng. |
| [TC-FR18-012](../test-cases/api3-fr18-admin-order-status.md) — Codex, xem prompt log | shipping → confirmed | VALID | Sinh viên chưa ghi lý do riêng trong bảng test. | Xem bảng test hiện tại; thay đổi cụ thể chưa được ghi riêng. |
| [TC-FR18-013](../test-cases/api3-fr18-admin-order-status.md) — Codex, xem prompt log | shipping → shipping | PENDING_HUMAN_AUDIT | Sinh viên chưa ghi lý do riêng trong bảng test. | Xem bảng test hiện tại; thay đổi cụ thể chưa được ghi riêng. |
| [TC-FR18-014](../test-cases/api3-fr18-admin-order-status.md) — Codex, xem prompt log | shipping → delivered | VALID | Sinh viên chưa ghi lý do riêng trong bảng test. | Xem bảng test hiện tại; thay đổi cụ thể chưa được ghi riêng. |
| [TC-FR18-015](../test-cases/api3-fr18-admin-order-status.md) — Codex, xem prompt log | shipping → canceled | VALID | Sinh viên chưa ghi lý do riêng trong bảng test. | Xem bảng test hiện tại; thay đổi cụ thể chưa được ghi riêng. |
| [TC-FR18-016](../test-cases/api3-fr18-admin-order-status.md) — Codex, xem prompt log | delivered → pending | VALID | Sinh viên chưa ghi lý do riêng trong bảng test. | Xem bảng test hiện tại; thay đổi cụ thể chưa được ghi riêng. |
| [TC-FR18-017](../test-cases/api3-fr18-admin-order-status.md) — Codex, xem prompt log | delivered → confirmed | VALID | Sinh viên chưa ghi lý do riêng trong bảng test. | Xem bảng test hiện tại; thay đổi cụ thể chưa được ghi riêng. |
| [TC-FR18-018](../test-cases/api3-fr18-admin-order-status.md) — Codex, xem prompt log | delivered → shipping | VALID | Sinh viên chưa ghi lý do riêng trong bảng test. | Xem bảng test hiện tại; thay đổi cụ thể chưa được ghi riêng. |
| [TC-FR18-019](../test-cases/api3-fr18-admin-order-status.md) — Codex, xem prompt log | delivered → delivered | PENDING_HUMAN_AUDIT | Sinh viên chưa ghi lý do riêng trong bảng test. | Xem bảng test hiện tại; thay đổi cụ thể chưa được ghi riêng. |
| [TC-FR18-020](../test-cases/api3-fr18-admin-order-status.md) — Codex, xem prompt log | delivered → canceled | VALID | Sinh viên chưa ghi lý do riêng trong bảng test. | Xem bảng test hiện tại; thay đổi cụ thể chưa được ghi riêng. |
| [TC-FR18-021](../test-cases/api3-fr18-admin-order-status.md) — Codex, xem prompt log | canceled → pending | VALID | Sinh viên chưa ghi lý do riêng trong bảng test. | Xem bảng test hiện tại; thay đổi cụ thể chưa được ghi riêng. |
| [TC-FR18-022](../test-cases/api3-fr18-admin-order-status.md) — Codex, xem prompt log | canceled → confirmed | VALID | Sinh viên chưa ghi lý do riêng trong bảng test. | Xem bảng test hiện tại; thay đổi cụ thể chưa được ghi riêng. |
| [TC-FR18-023](../test-cases/api3-fr18-admin-order-status.md) — Codex, xem prompt log | canceled → shipping | VALID | Sinh viên chưa ghi lý do riêng trong bảng test. | Xem bảng test hiện tại; thay đổi cụ thể chưa được ghi riêng. |
| [TC-FR18-024](../test-cases/api3-fr18-admin-order-status.md) — Codex, xem prompt log | canceled → delivered | VALID | Sinh viên chưa ghi lý do riêng trong bảng test. | Xem bảng test hiện tại; thay đổi cụ thể chưa được ghi riêng. |
| [TC-FR18-025](../test-cases/api3-fr18-admin-order-status.md) — Codex, xem prompt log | canceled → canceled | PENDING_HUMAN_AUDIT | Sinh viên chưa ghi lý do riêng trong bảng test. | Xem bảng test hiện tại; thay đổi cụ thể chưa được ghi riêng. |
| [TC-FR18-026](../test-cases/api3-fr18-admin-order-status.md) — Codex, xem prompt log | status không thuộc tập | VALID | Sinh viên chưa ghi lý do riêng trong bảng test. | Xem bảng test hiện tại; thay đổi cụ thể chưa được ghi riêng. |
| [TC-FR18-027](../test-cases/api3-fr18-admin-order-status.md) — Codex, xem prompt log | status rỗng | VALID | Sinh viên chưa ghi lý do riêng trong bảng test. | Xem bảng test hiện tại; thay đổi cụ thể chưa được ghi riêng. |
| [TC-FR18-028](../test-cases/api3-fr18-admin-order-status.md) — Codex, xem prompt log | status null | VALID | Sinh viên chưa ghi lý do riêng trong bảng test. | Xem bảng test hiện tại; thay đổi cụ thể chưa được ghi riêng. |
| [TC-FR18-029](../test-cases/api3-fr18-admin-order-status.md) — Codex, xem prompt log | status dạng số | VALID | Sinh viên chưa ghi lý do riêng trong bảng test. | Xem bảng test hiện tại; thay đổi cụ thể chưa được ghi riêng. |
| [TC-FR18-030](../test-cases/api3-fr18-admin-order-status.md) — Codex, xem prompt log | status dạng mảng | VALID | Sinh viên chưa ghi lý do riêng trong bảng test. | Xem bảng test hiện tại; thay đổi cụ thể chưa được ghi riêng. |
| [TC-FR18-031](../test-cases/api3-fr18-admin-order-status.md) — Codex, xem prompt log | thiếu status | VALID | Sinh viên chưa ghi lý do riêng trong bảng test. | Xem bảng test hiện tại; thay đổi cụ thể chưa được ghi riêng. |
| [TC-FR18-032](../test-cases/api3-fr18-admin-order-status.md) — Codex, xem prompt log | ID zero | VALID | Sinh viên chưa ghi lý do riêng trong bảng test. | Xem bảng test hiện tại; thay đổi cụ thể chưa được ghi riêng. |
| [TC-FR18-033](../test-cases/api3-fr18-admin-order-status.md) — Codex, xem prompt log | ID âm | VALID | Sinh viên chưa ghi lý do riêng trong bảng test. | Xem bảng test hiện tại; thay đổi cụ thể chưa được ghi riêng. |
| [TC-FR18-034](../test-cases/api3-fr18-admin-order-status.md) — Codex, xem prompt log | ID không tồn tại | VALID | Sinh viên chưa ghi lý do riêng trong bảng test. | Xem bảng test hiện tại; thay đổi cụ thể chưa được ghi riêng. |
| [TC-FR18-035](../test-cases/api3-fr18-admin-order-status.md) — Codex, xem prompt log | ID không phải số | VALID | Sinh viên chưa ghi lý do riêng trong bảng test. | Xem bảng test hiện tại; thay đổi cụ thể chưa được ghi riêng. |
| [TC-FR18-036](../test-cases/api3-fr18-admin-order-status.md) — Codex, xem prompt log | Thiếu Authorization | VALID | Sinh viên chưa ghi lý do riêng trong bảng test. | Xem bảng test hiện tại; thay đổi cụ thể chưa được ghi riêng. |
| [TC-FR18-037](../test-cases/api3-fr18-admin-order-status.md) — Codex, xem prompt log | Luồng đầy đủ pending → confirmed → shipping → delivered | VALID | Sinh viên chưa ghi lý do riêng trong bảng test. | Xem bảng test hiện tại; thay đổi cụ thể chưa được ghi riêng. |
| [TC-FR18-038](../test-cases/api3-fr18-admin-order-status.md) — Codex, xem prompt log | Kiểm soát quyền admin theo SEC-03 | PENDING_HUMAN_AUDIT | Sinh viên chưa ghi lý do riêng trong bảng test. | Xem bảng test hiện tại; thay đổi cụ thể chưa được ghi riêng. |

## 4. Tổng kết verdict

| Chỉ số | Số lượng | Tỉ lệ trên 112 ca |
| --- | ---: | ---: |
| VALID | 73 | 65.18% |
| INVALID | 2 | 1.79% |
| INCOMPLETE | 31 | 27.68% |
| PENDING_HUMAN_AUDIT | 6 | 5.36% |

Đây là phân bố verdict theo từng **test case**, không phải độ chính xác theo artifact hoặc tỷ lệ test thực thi thành công. Không tính các ca chờ audit là đúng.

## 5. Nhận xét

Bản [AI Critique](ai-critique.md) dài 281 từ (đếm theo khoảng trắng) được chuẩn bị từ bằng chứng hiện có; sinh viên cần đọc, điều chỉnh và xác nhận quan điểm cá nhân.

## 6. Mandatory Disclosure — bản nháp để sinh viên xác nhận

> Test case, script và tài liệu này có sử dụng Codex và Gemini 4 Hydrogen trong quá trình tạo hoặc hỗ trợ. Sinh viên đã cung cấp verdict audit cho các ca được ghi nhận, rà soát một phần kết quả và bổ sung các kịch bản mở rộng. Các verdict và bằng chứng còn thiếu cần được sinh viên hoàn thiện trước khi ký xác nhận.

Mẫu lời tuyên bố bắt buộc (giữ nguyên để sinh viên tự điền và ký):

> [Test case / script / dataset / báo cáo] này được sinh phiên bản đầu bởi [tên công cụ AI]; tôi đã rà soát và chỉnh sửa [phần X], bổ sung [edge case Y, Z]; [phần W] do tôi tự viết. AI Audit Report chi tiết đính kèm ở Phụ lục A. Tôi cam đoan không dùng AI để sinh bất kỳ artifact nào thuộc danh mục bị cấm.

Mẫu lời cam đoan gốc của biểu mẫu cần được sinh viên tự kiểm tra, hoàn thiện và ký; không giả định việc tuân thủ các điều khoản cá nhân chưa được xác nhận.

## 7. Nhật ký tương tác chi tiết

Nội dung dưới đây là bản sao của nhật ký hiện có tại thời điểm tạo báo cáo; mức độ nguyên văn phụ thuộc từng mục. Các tương tác sau thời điểm này nằm trong [prompt-log.md](prompt-log.md).

---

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

## 8. Xác nhận của sinh viên

- Họ tên: NGUYỄN VĂN BÌNH DƯƠNG
- MSSV: 23120242 — Lớp: CQ2023/3
- Ngày và chữ ký: sinh viên tự bổ sung.
