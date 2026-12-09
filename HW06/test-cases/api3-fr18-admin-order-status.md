# API 3 — FR-18 / FR-10: PUT /api/admin/orders/:id/status

## Hợp đồng và giả định

- `PUT /api/admin/orders/:id/status`, JSON `{ "status": "..." }`; yêu cầu JWT và role admin theo SEC-03. Header định danh kiểm thử: `X-Student-Id: 23120242`.
- Ma trận 5 × 5 bao phủ chuyển tiếp hợp lệ, bỏ bước, đi ngược và chuyển khỏi trạng thái kết thúc. Năm ca giữ nguyên trạng thái chỉ được ghi nhận: FR-10 không nói rõ có cho phép no-op hay không.
- Mã HTTP chính xác không được đặc tả: kỳ vọng 2xx hoặc 4xx là giả định. ID không hợp lệ, JSON sai kiểu và phản hồi lỗi cũng cần audit. Không suy ra mọi yêu cầu khi các tài liệu không nói rõ.
- Mỗi ca chạy dưới tài khoản admin trên bản sao backend, đơn fixture có trạng thái độc lập trong SQLite tạm; xác minh trạng thái lưu bằng truy vấn vào database tạm. Trạng thái audit được giữ `PENDING_HUMAN_AUDIT`.

## Ma trận test case

| TC_ID | Tiêu đề | Tiền điều kiện và request | Kỳ vọng | Audit_Status | Execution_Status |
| --- | --- | --- | --- | --- | --- |
| TC-FR18-001 | pending → pending | Đơn `pending`; status `pending` | Chỉ ghi nhận; no-op chưa có oracle | PENDING_HUMAN_AUDIT | OBSERVATION_ONLY |
| TC-FR18-002 | pending → confirmed | Đơn `pending`; status `confirmed` | 2xx và trạng thái mới được lưu | VALID | PASS |
| TC-FR18-003 | pending → shipping | Đơn `pending`; status `shipping` | 4xx và trạng thái cũ được giữ | VALID | PASS |
| TC-FR18-004 | pending → delivered | Đơn `pending`; status `delivered` | 4xx và trạng thái cũ được giữ | VALID | PASS |
| TC-FR18-005 | pending → canceled | Đơn `pending`; status `canceled` | 2xx và trạng thái mới được lưu | VALID | PASS |
| TC-FR18-006 | confirmed → pending | Đơn `confirmed`; status `pending` | 4xx và trạng thái cũ được giữ | VALID | PASS |
| TC-FR18-007 | confirmed → confirmed | Đơn `confirmed`; status `confirmed` | Chỉ ghi nhận; no-op chưa có oracle | PENDING_HUMAN_AUDIT | OBSERVATION_ONLY |
| TC-FR18-008 | confirmed → shipping | Đơn `confirmed`; status `shipping` | 2xx và trạng thái mới được lưu | VALID | PASS |
| TC-FR18-009 | confirmed → delivered | Đơn `confirmed`; status `delivered` | 4xx và trạng thái cũ được giữ | VALID | PASS |
| TC-FR18-010 | confirmed → canceled | Đơn `confirmed`; status `canceled` | 2xx và trạng thái mới được lưu | VALID | PASS |
| TC-FR18-011 | shipping → pending | Đơn `shipping`; status `pending` | 4xx và trạng thái cũ được giữ | VALID | PASS |
| TC-FR18-012 | shipping → confirmed | Đơn `shipping`; status `confirmed` | 4xx và trạng thái cũ được giữ | VALID | PASS |
| TC-FR18-013 | shipping → shipping | Đơn `shipping`; status `shipping` | Chỉ ghi nhận; no-op chưa có oracle | PENDING_HUMAN_AUDIT | OBSERVATION_ONLY |
| TC-FR18-014 | shipping → delivered | Đơn `shipping`; status `delivered` | 2xx và trạng thái mới được lưu | VALID | PASS |
| TC-FR18-015 | shipping → canceled | Đơn `shipping`; status `canceled` | 4xx và trạng thái cũ được giữ | VALID | PASS |
| TC-FR18-016 | delivered → pending | Đơn `delivered`; status `pending` | 4xx và trạng thái cũ được giữ | VALID | PASS |
| TC-FR18-017 | delivered → confirmed | Đơn `delivered`; status `confirmed` | 4xx và trạng thái cũ được giữ | VALID | PASS |
| TC-FR18-018 | delivered → shipping | Đơn `delivered`; status `shipping` | 4xx và trạng thái cũ được giữ | VALID | PASS |
| TC-FR18-019 | delivered → delivered | Đơn `delivered`; status `delivered` | Chỉ ghi nhận; no-op chưa có oracle | PENDING_HUMAN_AUDIT | OBSERVATION_ONLY |
| TC-FR18-020 | delivered → canceled | Đơn `delivered`; status `canceled` | 4xx và trạng thái cũ được giữ | VALID | PASS |
| TC-FR18-021 | canceled → pending | Đơn `canceled`; status `pending` | 4xx và trạng thái cũ được giữ | VALID | PASS |
| TC-FR18-022 | canceled → confirmed | Đơn `canceled`; status `confirmed` | 4xx và trạng thái cũ được giữ | VALID | PASS |
| TC-FR18-023 | canceled → shipping | Đơn `canceled`; status `shipping` | 4xx và trạng thái cũ được giữ | VALID | PASS |
| TC-FR18-024 | canceled → delivered | Đơn `canceled`; status `delivered` | 4xx và trạng thái cũ được giữ | VALID | FAIL |
| TC-FR18-025 | canceled → canceled | Đơn `canceled`; status `canceled` | Chỉ ghi nhận; no-op chưa có oracle | PENDING_HUMAN_AUDIT | OBSERVATION_ONLY |
| TC-FR18-026 | status không thuộc tập | Đơn `pending`; body `{"status": "unknown"}` | 4xx và giữ nguyên trạng thái (mã cụ thể giả định) | VALID | PASS |
| TC-FR18-027 | status rỗng | Đơn `pending`; body `{"status": ""}` | 4xx và giữ nguyên trạng thái (mã cụ thể giả định) | VALID | PASS |
| TC-FR18-028 | status null | Đơn `pending`; body `{"status": null}` | 4xx và giữ nguyên trạng thái (mã cụ thể giả định) | VALID | PASS |
| TC-FR18-029 | status dạng số | Đơn `pending`; body `{"status": 1}` | 4xx và giữ nguyên trạng thái (mã cụ thể giả định) | VALID | PASS |
| TC-FR18-030 | status dạng mảng | Đơn `pending`; body `{"status": []}` | 4xx và giữ nguyên trạng thái (mã cụ thể giả định) | VALID | PASS |
| TC-FR18-031 | thiếu status | Đơn `pending`; body `{}` | 4xx và giữ nguyên trạng thái (mã cụ thể giả định) | VALID | PASS |
| TC-FR18-032 | ID zero | Admin; ID `0`; status `confirmed` | 4xx, không đổi đơn fixture (mã cụ thể giả định) | VALID | PASS |
| TC-FR18-033 | ID âm | Admin; ID `-1`; status `confirmed` | 4xx, không đổi đơn fixture (mã cụ thể giả định) | VALID | PASS |
| TC-FR18-034 | ID không tồn tại | Admin; ID `999999`; status `confirmed` | 4xx, không đổi đơn fixture (mã cụ thể giả định) | VALID | PASS |
| TC-FR18-035 | ID không phải số | Admin; ID `abc`; status `confirmed` | 4xx, không đổi đơn fixture (mã cụ thể giả định) | VALID | PASS |
| TC-FR18-036 | Thiếu Authorization | Đơn pending; không có Authorization | 4xx và trạng thái cũ không đổi (mã cụ thể giả định) | VALID | PASS |
| TC-FR18-037 | Luồng đầy đủ pending → confirmed → shipping → delivered | Một đơn pending; ba request liên tiếp | confirmed → shipping → delivered và từng trạng thái được lưu | VALID | PASS |
| TC-FR18-038 | Kiểm soát quyền admin theo SEC-03 | Kiểm tra yêu cầu quyền admin | SEC-03 yêu cầu quyền admin; chưa chạy tự động | PENDING_HUMAN_AUDIT | NOT_RUN |

Kết quả: **31 PASS, 1 FAIL, 5 OBSERVATION_ONLY, 1 NOT_RUN**. Chi tiết HTTP và trạng thái lưu trong [kết quả JSON](../reports/fr18-state-results.json).

Các assertion này kiểm tra trạng thái và phản hồi, không chứng minh chính sách phân quyền. Ca SEC-03 chưa được chạy; xem [hướng dẫn kiểm tra](../working-process/2.%20test-instruction-FR18%2610.md).

## Kiểm thử bổ sung theo đề xuất của sinh viên

Kết quả bên dưới chạy trên backend sao chép và SQLite tạm. `Audit_Status` để sinh viên đánh giá; không suy ra verdict audit từ kết quả chạy. Chi tiết HTTP và trạng thái trong [fr18-ext-functional.json](../reports/fr18-ext-functional.json).

| TC_ID | Kịch bản | Kỳ vọng | Kết quả thực tế | Audit_Status | Execution_Status |
| --- | --- | --- | --- | --- | --- |
| TC-FR18-EXT-01 | Body JSON hợp lệ với `Content-Type: text/plain` | Giả định từ chối 400/415, không đổi trạng thái | HTTP 500; đơn vẫn `pending`. Spec chưa quy định chính xác status khi sai content type. | PENDING_HUMAN_AUDIT | FAIL |
| TC-FR18-EXT-03 | Trạng thái viết hoa hoặc có khoảng trắng | Giả định enum khớp chính xác hoặc chuẩn hóa nhất quán | Hai trường hợp đều HTTP 400, đơn vẫn `pending`; phù hợp giả định khớp chữ thường. | PENDING_HUMAN_AUDIT | PASS |
| TC-FR18-EXT-05 | Admin chuyển đơn thứ nhất sang `shipping`; quan sát đơn thứ hai và thao tác hủy của chính chủ | Đơn thứ hai không đổi; user không thể hủy đơn đang giao theo FR-10 | Đơn thứ hai vẫn `confirmed`; user hủy đơn thứ nhất HTTP 200 và trạng thái thành `canceled`. | PENDING_HUMAN_AUDIT | FAIL |

Đề xuất EXT-02 (biến thể xác thực) và EXT-04 (trường bổ sung trong request) chưa được thực thi trong lần này. TC-FR18-038 vẫn `NOT_RUN`; không coi nhận xét về code là bằng chứng chạy thực tế. Kết quả TC-FR18-024 đã ghi ở ma trận chính; lần này không chạy lại.
