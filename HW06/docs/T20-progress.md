# T20 — FR-08 tiến độ thực thi

- Đã thêm folder `02 - FR-08 functional` trong Postman Collection và DDT `api2-fr08-functional.json`, gồm TC-FR08-001–003.
- Lần chạy Newman cô lập: 3 vòng, 22 request, 28 assertion, 25 đạt và 3 thất bại; header `X-Student-Id: 23120242` được ghi nhận trong request. Chi tiết ở [báo cáo](../reports/fr08-newman-functional.md).
- Ba assertion thất bại kiểm tra giỏ được xóa sau checkout. Handler [server.js:324](../../backend/server.js#L324) không có thao tác xóa giỏ trong luồng checkout; UI test trước đó cũng ghi nhận giỏ còn hàng.
- Đã tạo [GitHub Issue #33](https://github.com/BDCALM/eshop-sut-for-HWork/issues/33). Ảnh UI `HW06/reports/fr08-ui/gio-sau-thanh-toan.png` có sẵn tại máy và được nhắc trong issue; chưa được đính kèm trực tiếp lên GitHub.
- T20 chưa hoàn tất: folder Newman này chỉ bao phủ ba ca chức năng; các ca còn lại có assertion xác định chưa được chạy bằng Newman trong bước này. Các ca `OBSERVATION_ONLY` được bỏ qua theo yêu cầu. Không kết luận tất cả các ca đã chạy hoặc tất cả issue đã được tạo.
