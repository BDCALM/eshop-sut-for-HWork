# Báo cáo lỗi — HW06 API Testing

- **Sinh viên:** Nguyễn Văn Bình Dương — MSSV `23120242`.
- **Phạm vi:** kết quả hiện có từ kiểm thử cô lập, kiểm tra UI và các issue của repository.
- Kết quả dưới đây phân biệt lỗi so với đặc tả với các kỳ vọng cần xác nhận. Không đưa token, mật khẩu hoặc dữ liệu cá nhân vào báo cáo.

| ID | Phát hiện | Đặc tả / bằng chứng | Tình trạng |
| --- | --- | --- | --- |
| FR04-01 | Giá trị điện thoại không hợp lệ được lưu trong một số ca kiểm thử. | FR-04; TC-FR04-005, 008–014; [Issue #30](https://github.com/BDCALM/eshop-sut-for-HWork/issues/30). | Cần đối chiếu mã HTTP cụ thể vì đặc tả không nêu. |
| FR04-02 | Phản hồi hồ sơ có trường nhạy cảm không cần thiết. | TC-FR04-038; [Issue #31](https://github.com/BDCALM/eshop-sut-for-HWork/issues/31); `backend/server.js:139–141`. | Không công bố giá trị nhạy cảm. |
| FR04-03 | Dữ liệu hồ sơ hiển thị không an toàn trong một lần quan sát UI. | SEC-04; TC-FR04-029; [Issue #32](https://github.com/BDCALM/eshop-sut-for-HWork/issues/32). | Người dùng đã ghi nhận alert; cần xác nhận phạm vi và bảo vệ thông tin cá nhân trong ảnh. |
| FR04-04 | Kiểm soát thuộc tính quyền của hồ sơ cần được khắc phục. | FR-04 / SEC-06; TC-FR04-025–026; [Issue #28](https://github.com/BDCALM/eshop-sut-for-HWork/issues/28). | Đã có issue; không tạo trùng. |
| FR08-01 | Giỏ vẫn còn sản phẩm sau checkout thành công. | FR-08; TC-FR08-001–003; UI-05; [Issue #33](https://github.com/BDCALM/eshop-sut-for-HWork/issues/33). | Lặp lại trong Newman và kiểm tra UI cô lập. |
| FR08-02 | Tổng thanh toán trên UI có thể chỉnh sửa; các ca tổng client khác tổng giỏ không đạt assertion. | FR-08; [kết quả API](../reports/fr08-automated-results.json), [UI-03](../reports/fr08-ui/summary.md). | Cần sinh viên hoàn thiện minh chứng/issue nếu yêu cầu. |
| FR18-01 | Một chuyển đổi từ trạng thái kết thúc được chấp nhận. | FR-10; TC-FR18-024; [Issue #34](https://github.com/BDCALM/eshop-sut-for-HWork/issues/34). | Bằng chứng là lần chạy trạng thái trước; không thuộc nhóm Newman chức năng T24. |
| FR18-02 | Người dùng hủy được đơn của mình khi đang giao. | FR-10; TC-FR18-EXT-05; [Issue #25](https://github.com/BDCALM/eshop-sut-for-HWork/issues/25). | Đơn khác vẫn giữ trạng thái trong lần kiểm tra cô lập. |

## Các trường hợp cần xác nhận thêm

- Partial PUT, body rỗng, response lỗi không phải JSON và việc từ chối giỏ rỗng có các kỳ vọng chưa được đặc tả quy định rõ. Không tự kết luận mọi assertion thất bại là lỗi đặc tả.
- TC-FR18-038 về phân quyền admin chưa chạy trong bộ kiểm thử trạng thái; review code không thay thế bằng chứng thực thi.
- Ảnh minh chứng cục bộ FR-04 chưa được đính kèm công khai; cần rà soát và che thông tin cá nhân trước khi chia sẻ. Issue #33 và #34 chưa có ảnh đính kèm trực tiếp.
