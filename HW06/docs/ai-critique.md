# AI Critique — HW06

Trong bài tập này, AI hỗ trợ tôi phân tích đặc tả, đề xuất test case và viết công cụ tự động cho ba API. Phân hoạch dữ liệu, giá trị biên và chuyển trạng thái giúp tạo danh sách kiểm thử. Script Newman và Excel giúp giảm lỗi tổng hợp. Tuy nhiên, một danh sách dài không bảo đảm từng ca đều đúng hoặc không trùng lặp. Bộ FR-04 ban đầu có 61 ca; sau khi tôi yêu cầu rút gọn, số ca còn 38 và một số trường hợp biên cần được bổ sung lại.

Giới hạn đáng chú ý là AI có thể biến một giả định thành kết quả mong đợi. Đặc tả không nêu rõ mọi mã HTTP, ý nghĩa của partial PUT hay quy tắc đối với địa chỉ rỗng. Vì vậy, một assertion thất bại chỉ cho thấy hệ thống khác kỳ vọng đã viết, chưa đủ chứng minh hệ thống vi phạm yêu cầu. Với kiểm tra bảo mật và giao diện, response API cũng không tự chứng minh việc hiển thị an toàn; cần đối chiếu cách dữ liệu được xử lý và thu thập bằng chứng phù hợp.

Việc dùng AI hiệu quả hơn khi tôi giữ quyền quyết định đối với audit, kiểm tra nguồn và tách kết quả thực thi khỏi chất lượng thiết kế test. Dữ liệu tạm và script giúp đối chiếu có thể lặp lại. Trước khi nộp bài, tôi cần tiếp tục rà soát các verdict còn thiếu, những giả định và các bằng chứng chưa hoàn chỉnh; không nên xem kết quả AI hoặc pipeline xanh là xác nhận toàn bộ hệ thống đúng.
