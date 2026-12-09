# T24 — Kiểm thử Newman chức năng, chưa hoàn tất

Collection hiện có folder chức năng cho cả ba API. Lần chạy trên backend sao chép và SQLite tạm thực hiện ba vòng riêng cho mỗi API, dùng dữ liệu DDT tương ứng; đây **không phải** lần chạy toàn bộ các ca có oracle.

| API | Test case trong lần chạy | Request | Assertion | Thất bại |
| --- | --- | ---: | ---: | ---: |
| FR-04 | 001, 006, 007 | 33 | 33 | 0 |
| FR-08 | 001–003 | 22 | 28 | 3 |
| FR-18 | 002, 003, 005 | 12 | 12 | 0 |

Các request đều ghi nhận header `X-Student-Id: 23120242`. Ba assertion thất bại ở FR-08 kiểm tra xóa giỏ sau checkout; đã có [Issue #33](https://github.com/BDCALM/eshop-sut-for-HWork/issues/33). [Issue #34](https://github.com/BDCALM/eshop-sut-for-HWork/issues/34) ghi nhận TC-FR18-024 từ lần kiểm thử trước, không phải từ ba ca FR-18 trong lần này.

Các báo cáo tóm tắt Newman được tạo bằng `parse_newman.py`: [FR-04](../reports/t24-fr04-summary.md), [FR-08](../reports/t24-fr08-summary.md), [FR-18](../reports/t24-fr18-summary.md). [HTML](../reports/t24-functional-summary.html) và [JSON](../reports/t24-functional-summary.json) là bản tổng hợp đã loại dữ liệu nhạy cảm, không phải báo cáo Newman đầy đủ. Báo cáo thô được tạo trong thư mục tạm và đã xóa vì có thể chứa token và mật khẩu.

T24 còn thiếu: chạy toàn bộ các ca có oracle, báo cáo Newman HTML/JSON đầy đủ, triage đầy đủ và đính kèm ảnh vào issue. Các case `OBSERVATION_ONLY` không nằm trong lần chạy này. Không đánh dấu T24 hoàn thành.
