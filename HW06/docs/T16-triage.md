# T16 — API 1: kết quả thực thi và triage

## Phạm vi và bằng chứng

- Collection: `HW06/postman/eshop-hw06.postman_collection.json`; dữ liệu 38 ca: `HW06/postman/data/api1-fr04-ddt.json`.
- Lần chạy lại trên bản sao backend, cổng riêng và SQLite tạm chỉ gồm TC-001, 006, 007, 033, 034, 035: 66 request, 65 assertion, 64 đạt và 1 thất bại. Header `X-Student-Id: 23120242` được ghi nhận trong request. Assertion thất bại: TC-035 yêu cầu response có content type JSON khi gửi JSON sai cú pháp; kỳ vọng này chưa được đặc tả API xác định rõ.
- Lần chạy 38 vòng trước đó: 418 request, 420 assertion, 393 đạt và 27 thất bại. Xem [số liệu tổng hợp](../reports/ground-truth-metrics.md); báo cáo thô của lần đó không còn được lưu nên không có status/response chi tiết cho từng assertion.
- Ca mở rộng và kết quả quan sát thủ công của sinh viên nằm trong [test case FR-04](../test-cases/api1-fr04-users-me.md). Ảnh trong `HW06/evidence/screenshots/FR04/` cần được kiểm tra và che thông tin cá nhân trước khi chia sẻ công khai.

## Các nhóm cần triage và đề xuất issue

| Nhóm | Bằng chứng và đối chiếu mã nguồn | Tình trạng |
| --- | --- | --- |
| Kiểm tra dữ liệu hồ sơ | Lần chạy trước ghi nhận assertion từ chối số điện thoại không hợp lệ và kiểm tra trạng thái sau request thất bại. FR-04 quy định số phải bắt đầu bằng 0 và có 10–11 chữ số. Handler tại [server.js:145](../../backend/server.js#L145) truyền các giá trị vào cập nhật mà không có kiểm tra định dạng trong đoạn handler. | Có cơ sở báo vấn đề xác thực; mã lỗi HTTP cụ thể vẫn là giả định. |
| Phân quyền thuộc tính hồ sơ | Các assertion về role và role trong JWT mới thất bại trong lần chạy trước; handler nhận `role` từ body và đưa vào cập nhật tại [server.js:146](../../backend/server.js#L146). FR-04/SEC-06 không cho phép tự thay đổi role. | Cần báo cáo bảo mật theo quy trình của kho và xác minh tác động trước khi công khai chi tiết. |
| Dữ liệu nhạy cảm trong profile | Assertion không lộ dữ liệu nhạy cảm của GET thất bại; sinh viên cung cấp ảnh cho thấy key nhạy cảm trong response. [server.js:139](../../backend/server.js#L139) dùng `SELECT *` và trả response trực tiếp. | Cần báo cáo bảo mật theo quy trình của kho; không đăng giá trị nhạy cảm. |
| Hiển thị dữ liệu hồ sơ | Sinh viên ghi nhận alert ở TC-029. [App.jsx:27](../../frontend-web/src/App.jsx#L27) chèn tên qua `dangerouslySetInnerHTML`. | Cần kiểm tra lại mối liên hệ với ảnh và báo cáo bảo mật có giới hạn; không công khai payload hay dữ liệu cá nhân. |
| Partial update / body trống | TC-003, 004 và 036 có assertion thất bại; handler cập nhật cả ba trường tại [server.js:148](../../backend/server.js#L148). | Cần xác nhận hợp đồng PUT và hành vi trường bị bỏ qua trước khi kết luận. |
| Content type của lỗi JSON | TC-035 thất bại trong hai lần chạy; response không đáp ứng assertion JSON. | Cần xác nhận hợp đồng response lỗi; không tự động kết luận lỗi đặc tả. |

GitHub Issues đã tạo: [#30](https://github.com/BDCALM/eshop-sut-for-HWork/issues/30) (định dạng số điện thoại), [#31](https://github.com/BDCALM/eshop-sut-for-HWork/issues/31) (dữ liệu nhạy cảm), [#32](https://github.com/BDCALM/eshop-sut-for-HWork/issues/32) (an toàn hiển thị). Vấn đề role đã có [#28](https://github.com/BDCALM/eshop-sut-for-HWork/issues/28), không tạo trùng. Các issue mới là tóm tắt công khai; chưa tải ảnh lên vì cần che thông tin cá nhân. Chưa tạo commit hoàn thành T16.
