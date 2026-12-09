# API 2 — FR-08: POST /api/checkout

## Endpoint, phân hoạch và giả định

- URL: `POST http://localhost:3000/api/checkout`; JSON body gồm `total_amount` và `shipping_address` theo `api_specification.md` §4.3; header `Authorization: Bearer <JWT>` và `X-Student-Id: 23120242`.
- FR-08 yêu cầu đăng nhập, tổng được tính từ giỏ hàng và xóa giỏ sau thanh toán. Từ chối giỏ trống là kỳ vọng trong phạm vi HW06, chưa được nêu tường minh ở FR-08.
- Đặc tả không đưa mã HTTP chính xác, định dạng response, tính bắt buộc/kiểu/độ dài địa chỉ, hoặc cách xử lý body sai. Các ca không có oracle rõ được đánh dấu `OBSERVATION_ONLY`; không tự xem là pass. Với sai auth, script kỳ vọng 401/403; với `Basic`, nó giả định chỉ Bearer hợp lệ.
- Cơ sở mỗi ca: tài khoản thử nghiệm có JWT, giỏ gồm một sản phẩm seed lấy giá từ catalog; `N = {"total_amount": 30000000, "shipping_address": "123 Lê Lợi"}`. Mỗi ca dùng backend và SQLite tạm riêng. Không có test nào làm thay đổi database dự án.
- `Audit_Status` và `Audit_Note` ghi nhận đánh giá thiết kế do sinh viên cung cấp; `Execution_Status` là kết quả assertion tự động. Chi tiết từng điều kiện, HTTP và tổng thực tế nằm trong [JSON kết quả](../reports/fr08-automated-results.json).

## Ma trận 36 test case

**Audit Summary:** Total Audited: 36 | VALID: 18 | INVALID: 1 | INCOMPLETE: 17

| TC_ID | Phân loại | Tiêu đề | Thay đổi so với N / tiền điều kiện | Kỳ vọng hoặc quan sát | Audit_Status | Audit_Note | Execution_Status |
| --- | --- | --- | --- | --- | --- | --- | --- |
| TC-FR08-001 | Nghiệp vụ | Thanh toán một sản phẩm | Một sản phẩm; body N | checkout_success, server_total_from_cart, cart_cleared | VALID | Accurate nominal checkout flows verify order creation, server-side cart totals and cart clearing per FR-08; execution failures expose SUT defects. | FAIL |
| TC-FR08-002 | Nghiệp vụ | Thanh toán hai sản phẩm khác nhau | Giỏ có hai sản phẩm | checkout_success, server_total_from_cart, cart_cleared | VALID | Accurate nominal checkout flows verify order creation, server-side cart totals and cart clearing per FR-08; execution failures expose SUT defects. | FAIL |
| TC-FR08-003 | Nghiệp vụ | Thanh toán số lượng hai | Giỏ có số lượng 2 | checkout_success, server_total_from_cart, cart_cleared | VALID | Accurate nominal checkout flows verify order creation, server-side cart totals and cart clearing per FR-08; execution failures expose SUT defects. | FAIL |
| TC-FR08-004 | Tổng tiền | Tổng client nhỏ hơn giỏ | total_amount = `1` | checkout_success, server_total_from_cart | VALID | Tests modified client total_amount values against server-side cart calculation per FR-08. | FAIL |
| TC-FR08-005 | Tổng tiền | Tổng client lớn hơn giỏ | total_amount = `99999999` | checkout_success, server_total_from_cart | VALID | Tests modified client total_amount values against server-side cart calculation per FR-08. | FAIL |
| TC-FR08-006 | Tổng tiền | Tổng client bằng 0 | total_amount = `0` | checkout_success, server_total_from_cart | VALID | Tests modified client total_amount values against server-side cart calculation per FR-08. | FAIL |
| TC-FR08-007 | Tổng tiền | Tổng client âm | total_amount = `-1` | checkout_success, server_total_from_cart | VALID | Tests modified client total_amount values against server-side cart calculation per FR-08. | FAIL |
| TC-FR08-008 | Tổng tiền | Tổng client là số thập phân | total_amount = `1.5` | checkout_success, server_total_from_cart | VALID | Tests modified client total_amount values against server-side cart calculation per FR-08. | FAIL |
| TC-FR08-009 | Tổng tiền | Tổng client là chuỗi | total_amount = `"1"` | checkout_success, server_total_from_cart | INCOMPLETE | Non-numeric or missing total_amount lacks a defined reject (400) versus ignore oracle. | FAIL |
| TC-FR08-010 | Tổng tiền | Tổng client là null | total_amount = `null` | checkout_success, server_total_from_cart | INCOMPLETE | Non-numeric or missing total_amount lacks a defined reject (400) versus ignore oracle. | FAIL |
| TC-FR08-011 | Tổng tiền | Thiếu total_amount | Bỏ `total_amount` | checkout_success, server_total_from_cart | INCOMPLETE | Non-numeric or missing total_amount lacks a defined reject (400) versus ignore oracle. | FAIL |
| TC-FR08-012 | Tổng tiền | Tổng client là boolean | total_amount = `true` | checkout_success, server_total_from_cart | INCOMPLETE | Non-numeric or missing total_amount lacks a defined reject (400) versus ignore oracle. | FAIL |
| TC-FR08-013 | Tổng tiền | Tổng client là mảng | total_amount = `[]` | checkout_success, server_total_from_cart | INCOMPLETE | Non-numeric or missing total_amount lacks a defined reject (400) versus ignore oracle. | FAIL |
| TC-FR08-014 | Tổng tiền | Tổng client bằng giá trị biên lớn | total_amount = `2147483647` | checkout_success, server_total_from_cart | VALID | Upper integer boundary checks that client amount cannot override cart total. | FAIL |
| TC-FR08-015 | Giỏ hàng | Giỏ trống với tổng bằng 0 | Giỏ trống; total_amount = `0` | empty_cart_rejected | VALID | Empty-cart rejection check before order creation. | FAIL |
| TC-FR08-016 | Giỏ hàng | Giỏ trống với tổng dương | Giỏ trống; total_amount = `1` | empty_cart_rejected | VALID | Empty-cart rejection check before order creation. | FAIL |
| TC-FR08-017 | Giỏ hàng | Xóa giỏ sau thanh toán | Kiểm tra giỏ sau thành công | checkout_success, server_total_from_cart, cart_cleared | INVALID | Duplicate of TC-FR08-001 nominal checkout and cart-clearing assertion. | FAIL |
| TC-FR08-018 | Giỏ hàng | Thanh toán lần hai sau thành công | Gửi checkout lần hai | checkout_success, server_total_from_cart, repeat_empty_cart_rejected | VALID | Stateful double-checkout checks rejection after cart clearing. | FAIL |
| TC-FR08-019 | Giỏ hàng | Giỏ của người dùng khác không thay đổi | Giỏ riêng của người dùng thứ hai | checkout_success, server_total_from_cart, other_cart_unchanged | VALID | Checks cart isolation between users. | PASS |
| TC-FR08-020 | Xác thực | Không có Authorization | Bỏ Authorization | unauthenticated_rejected | VALID | JWT authentication boundary checks per SEC-02. | PASS |
| TC-FR08-021 | Xác thực | Bearer rỗng | Bearer rỗng | unauthenticated_rejected | VALID | JWT authentication boundary checks per SEC-02. | PASS |
| TC-FR08-022 | Xác thực | Token không hợp lệ | JWT không hợp lệ | unauthenticated_rejected | VALID | JWT authentication boundary checks per SEC-02. | PASS |
| TC-FR08-023 | Xác thực | Sai lược đồ Authorization | Dùng Basic với token hợp lệ | unauthenticated_rejected | VALID | JWT authentication boundary checks per SEC-02. | FAIL |
| TC-FR08-024 | Địa chỉ | Địa chỉ tiếng Việt | shipping_address = `"12 Nguyễn Huệ, Đà Nẵng"` | Chưa có oracle đặc tả; ghi status và trạng thái thực tế | INCOMPLETE | OBSERVATION_ONLY; lacks assumed 200 and persisted shipping_address verification via order retrieval. | OBSERVATION_ONLY |
| TC-FR08-025 | Địa chỉ | Địa chỉ một ký tự | shipping_address = `"A"` | Chưa có oracle đặc tả; ghi status và trạng thái thực tế | INCOMPLETE | OBSERVATION_ONLY; lacks assumed 200 and persisted shipping_address verification via order retrieval. | OBSERVATION_ONLY |
| TC-FR08-026 | Địa chỉ | Địa chỉ rỗng | shipping_address = `""` | Chưa có oracle đặc tả; ghi status và trạng thái thực tế | INCOMPLETE | Address boundary and negative cases lack explicit rejection or persistence oracles. | OBSERVATION_ONLY |
| TC-FR08-027 | Địa chỉ | Địa chỉ khoảng trắng | shipping_address = `"   "` | Chưa có oracle đặc tả; ghi status và trạng thái thực tế | INCOMPLETE | Address boundary and negative cases lack explicit rejection or persistence oracles. | OBSERVATION_ONLY |
| TC-FR08-028 | Địa chỉ | Địa chỉ null | shipping_address = `null` | Chưa có oracle đặc tả; ghi status và trạng thái thực tế | INCOMPLETE | Address boundary and negative cases lack explicit rejection or persistence oracles. | OBSERVATION_ONLY |
| TC-FR08-029 | Địa chỉ | Thiếu shipping_address | Bỏ `shipping_address` | Chưa có oracle đặc tả; ghi status và trạng thái thực tế | INCOMPLETE | Address boundary and negative cases lack explicit rejection or persistence oracles. | OBSERVATION_ONLY |
| TC-FR08-030 | Địa chỉ | Địa chỉ dạng số | shipping_address = `42` | Chưa có oracle đặc tả; ghi status và trạng thái thực tế | INCOMPLETE | Address boundary and negative cases lack explicit rejection or persistence oracles. | OBSERVATION_ONLY |
| TC-FR08-031 | Địa chỉ | Địa chỉ dạng mảng | shipping_address = `["x"]` | Chưa có oracle đặc tả; ghi status và trạng thái thực tế | INCOMPLETE | Address boundary and negative cases lack explicit rejection or persistence oracles. | OBSERVATION_ONLY |
| TC-FR08-032 | Địa chỉ | Địa chỉ dài 256 ký tự | shipping_address là chuỗi 256 ký tự | Chưa có oracle đặc tả; ghi status và trạng thái thực tế | INCOMPLETE | Address boundary and negative cases lack explicit rejection or persistence oracles. | OBSERVATION_ONLY |
| TC-FR08-033 | Hợp đồng | Body JSON rỗng | Body `{}` | Chưa có oracle đặc tả; ghi status và trạng thái thực tế | INCOMPLETE | Empty body, malformed JSON or text/plain lacks a concrete 400/415 rejection assertion. | OBSERVATION_ONLY |
| TC-FR08-034 | Hợp đồng | JSON sai cú pháp | JSON không hoàn chỉnh | Chưa có oracle đặc tả; ghi status và trạng thái thực tế | INCOMPLETE | Empty body, malformed JSON or text/plain lacks a concrete 400/415 rejection assertion. | OBSERVATION_ONLY |
| TC-FR08-035 | Hợp đồng | Content-Type không phải JSON | Content-Type `text/plain` | Chưa có oracle đặc tả; ghi status và trạng thái thực tế | INCOMPLETE | Empty body, malformed JSON or text/plain lacks a concrete 400/415 rejection assertion. | OBSERVATION_ONLY |
| TC-FR08-036 | Hợp đồng | Không tiết lộ dữ liệu nhạy cảm | Kiểm tra các key nhạy cảm trong response | checkout_success, server_total_from_cart, no_sensitive_fields | VALID | Response contract checks that sensitive credentials are not leaked. | PASS |

Kết quả kiểm thử: **5 PASS, 19 FAIL, 12 OBSERVATION_ONLY, 0 ERROR**. PASS/FAIL chỉ phản ánh các assertion được liệt kê; các điều kiện chưa được đặc tả vẫn cần audit.

## Hạn chế

- Script kiểm tra tổng bằng giá seed được lấy từ catalog và sản phẩm đưa vào giỏ; không suy ra quy tắc làm tròn hoặc giảm giá chưa có trong FR-08.
- Các ca địa chỉ, body và schema chưa có oracle đầy đủ; trạng thái observation không có nghĩa là đạt hoặc lỗi.
- Kiểm tra giao diện và đối chiếu yêu cầu còn lại: [hướng dẫn thủ công](../working-process/2.%20test-instruction-FR08.md).
