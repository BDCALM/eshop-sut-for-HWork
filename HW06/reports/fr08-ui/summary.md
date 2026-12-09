# FR-08 — Kiểm thử giao diện tự động

Chrome headless, frontend/backend sao chép và SQLite tạm; kết quả là quan sát thực thi, không phải verdict audit. UI-09 là giả định HW06 vì FR-08 không nêu rõ việc từ chối giỏ trống.

| Mã | Kiểm tra | Kết quả | Quan sát |
| --- | --- | --- | --- |
| UI-01 | Checkout hiển thị hai sản phẩm | PASS | Giỏ 2 dòng; checkout 2 dòng. |
| UI-02 | Tổng bằng tổng các sản phẩm hiển thị | PASS | Tổng input 58000000; tổng các dòng 58000000. |
| UI-03 | Tổng thanh toán không chỉnh sửa được | FAIL | Trường tổng có thể chỉnh sửa. |
| UI-07 | Trường địa chỉ tại checkout | OBSERVATION_ONLY | Số trường địa chỉ quan sát được: 0; cần đối chiếu yêu cầu UI. |
| UI-04 | Hiển thị phản hồi thanh toán thành công | PASS | Thông báo thành công hiển thị: true. |
| UI-08 | Tổng đơn được lưu bằng tổng giỏ | PASS | GET lịch sử HTTP 200; tổng đơn khớp: true. |
| UI-05 | Giỏ giao diện được xóa sau thanh toán | FAIL | Giao diện giỏ rỗng: false. |
| UI-06 | Giỏ yêu cầu đăng nhập trước khi thanh toán | PASS | Chuyển tới trang đăng nhập: true; số hộp thoại: 1. |
| UI-09 | Giỏ rỗng không tạo đơn (giả định HW06) | FAIL | Cho phép bấm: true; HTTP: 200; số đơn trước/sau: 1/2. |

Ảnh: [Trước thanh toán](checkout-truoc-thanh-toan.png), [thành công](checkout-thanh-cong.png), [giỏ sau thanh toán](gio-sau-thanh-toan.png).

UI-08 chỉ đối chiếu đơn với tổng giỏ khi client gửi đúng tổng; không chứng minh backend luôn tự tính lại. UI-06 kiểm tra điều hướng từ giỏ, không kiểm tra mọi đường vào checkout. UI-07 chỉ ghi nhận không tìm thấy trường địa chỉ theo selector, chưa xác nhận yêu cầu UI.

Chạy lại: cài `playwright-core` riêng ngoài repository, đặt biến `HW06_PLAYWRIGHT_PATH` tới thư mục package nếu khác `/tmp/hw06-playwright/node_modules/playwright-core`, rồi chạy `python3 HW06/scripts/run_fr08_ui.py`. Cần Node, Chrome tại `/usr/bin/google-chrome`, dependencies backend và frontend.
