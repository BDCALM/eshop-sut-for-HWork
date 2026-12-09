# Báo cáo thực hành kiểm thử API — HW06

- **Sinh viên:** Nguyễn Văn Bình Dương — MSSV `23120242` — lớp `CQ2023/3`.
- **Hệ thống:** EShop; môi trường kiểm thử local hoặc bản sao cô lập của backend Node.js/Express và SQLite.
- **Repository:** https://github.com/BDCALM/eshop-sut-for-HWork
- **Đặc tả:** `README.md`, `api_specification.md`; kết quả kiểm thử và audit được dẫn nguồn bên dưới.

## 1. Phạm vi

| API | Endpoint | Nội dung |
| --- | --- | --- |
| FR-04 | `PUT /api/users/me` | Hồ sơ, số điện thoại, xác thực và các trường hạn chế. |
| FR-08 | `POST /api/checkout` | Thanh toán, tổng tiền, giỏ hàng và xác thực. |
| FR-18 / FR-10 | `PUT /api/admin/orders/:id/status` | Chuyển trạng thái và phân quyền admin. |

## 2. Thiết kế test và audit

Bộ ca được lập từ đặc tả bằng phân hoạch tương đương, giá trị biên và máy trạng thái; số liệu dưới đây do `HW06/scripts/export_excel.py` tính từ các bảng hiện có. Các verdict là audit thiết kế, không phải kết quả thực thi.

| API | Ca chính | Ca mở rộng được ghi thành dòng | Audit ca chính |
| --- | ---: | ---: | --- |
| FR-04 | 38 | 5 | 23 VALID, 1 INVALID, 14 INCOMPLETE. |
| FR-08 | 36 | 5 | 18 VALID, 1 INVALID, 17 INCOMPLETE. |
| FR-18 / FR-10 | 38 | 3 | 32 VALID, 6 PENDING_HUMAN_AUDIT; không suy ra audit từ thực thi. |

FR-18 còn hai đề xuất EXT-02 và EXT-04 được nhắc trong tài liệu nhưng chưa có dòng test chi tiết. Năm mục FR-08 mở rộng nằm trong hướng dẫn công việc, không phải năm ca đã hoàn thiện đầy đủ oracle. Excel đánh dấu các trạng thái không có cột nguồn là `UNRECORDED`. Xem [bảng tính](../test-cases/HW06-test-cases.xlsx), [FR-04](../test-cases/api1-fr04-users-me.md), [FR-08](../test-cases/api2-fr08-checkout.md), [FR-18](../test-cases/api3-fr18-admin-order-status.md).

## 3. Thực thi và kết quả

### 3.1 FR-04

Lần chạy Newman cô lập đã ghi 38 vòng, 418 request, 420 assertion: 393 đạt và 27 thất bại; đây là số assertion, không phải số test case đạt/thất bại. Danh sách lỗi và các hạn chế của bằng chứng được ghi trong [số liệu Newman](../reports/ground-truth-metrics.md) và bảng test FR-04. Một số điều kiện về mã HTTP và partial PUT là giả định cần xác nhận.

### 3.2 FR-08

Script API cô lập ghi 36 ca: 5 PASS, 19 FAIL, 12 OBSERVATION_ONLY; chi tiết trong [kết quả JSON](../reports/fr08-automated-results.json). Kiểm tra UI cô lập được ghi riêng tại [báo cáo UI](../reports/fr08-ui/summary.md). Việc từ chối giỏ rỗng và một số status/điều kiện đầu vào chưa được FR-08 quy định tường minh, vì vậy cần xác nhận trước khi kết luận vi phạm đặc tả.

### 3.3 FR-18 / FR-10

Lần chạy trạng thái cô lập ghi 31 PASS, 1 FAIL, 5 OBSERVATION_ONLY và 1 NOT_RUN trong 38 ca chính; xem [kết quả trạng thái](../reports/fr18-state-results.json). Ca kiểm soát role admin chưa được chạy trong bộ đó. Các ca mở rộng được ghi và tách riêng trong bảng test; không coi code review là bằng chứng thực thi.

### 3.4 Newman ba API — phạm vi T24

Lần chạy gần nhất chỉ thực hiện ba ca chức năng mỗi API: 67 request, 73 assertion, 3 thất bại liên quan tới kiểm tra xóa giỏ FR-08. Kết quả này **không phải** tổng của toàn bộ 112 ca chính. Xem [tiến độ T24](T24-progress.md) và [tổng hợp JSON](../reports/t24-functional-summary.json). Collection có script định danh `X-Student-Id: 23120242`; các lần chạy cô lập đã kiểm tra header này.

## 4. Lỗi và bằng chứng

Các phát hiện và giới hạn bằng chứng được tổng hợp trong [bug report](bug-report.md). Kết quả được đối chiếu mã nguồn ở những điểm được nêu; chưa tự sửa SUT. Một số ảnh chứa dữ liệu cá nhân cần được rà soát trước khi chia sẻ.

## 5. CI/CD

Workflow `.github/workflows/api-tests.yml` chạy backend nền trên runner, chờ health check, chạy các **bộ con chức năng** bằng Newman và tải báo cáo tổng hợp đã loại thông tin nhạy cảm. Hai sample run, số assertion bị bỏ qua và giới hạn bằng chứng được trình bày tại [báo cáo CI/CD](cicd-report.md).

## 6. Tài liệu bổ trợ

- [AI Audit Report](ai-audit-report.md), [AI Critique](ai-critique.md), [prompt log](prompt-log.md) và [git commit log](git-commit-log.txt).
- Phần sơ đồ tự vẽ, demo và các mục đánh giá còn thiếu phải được sinh viên bổ sung theo yêu cầu bài tập. Báo cáo này không khẳng định các phần chưa có bằng chứng đã hoàn tất.
