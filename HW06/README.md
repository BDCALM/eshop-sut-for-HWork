# HW06 — Kiểm thử API EShop

**Sinh viên:** Nguyễn Văn Bình Dương — MSSV `23120242` — Lớp `CQ2023/3`

**Repository:** https://github.com/BDCALM/eshop-sut-for-HWork

**YouTube demo:** Chưa có link demo.

## Tự đánh giá

| Mục | Điểm tự đánh giá |
| --- | --- |
| Tổng điểm HW06 | **60/100** — do sinh viên cung cấp |
| Chi tiết từng mục | Sinh viên chưa cung cấp. |

Điểm trên là tự đánh giá, không phải kết quả chấm tự động.

## Phạm vi và bảng tổng kết

| API | Endpoint | Ca chính | Audit ca chính |
| --- | --- | ---: | --- |
| FR-04 | `PUT /api/users/me` | 38 | 23 VALID, 1 INVALID, 14 INCOMPLETE |
| FR-08 | `POST /api/checkout` | 36 | 18 VALID, 1 INVALID, 17 INCOMPLETE |
| FR-18 / FR-10 | `PUT /api/admin/orders/:id/status` | 38 | 32 VALID, 6 chờ audit |

Các ca mở rộng và trạng thái được ghi trong [Excel](test-cases/HW06-test-cases.xlsx), [bảng FR-04](test-cases/api1-fr04-users-me.md), [bảng FR-08](test-cases/api2-fr08-checkout.md) và [bảng FR-18](test-cases/api3-fr18-admin-order-status.md). Verdict audit mô tả thiết kế test, không phải kết quả thực thi.

| Kết quả thực thi đã ghi nhận | Bằng chứng |
| --- | --- |
| FR-04: 420 assertion, 393 đạt, 27 thất bại trong lần chạy 38 vòng cô lập. | [Metrics](reports/ground-truth-metrics.md) |
| FR-08: 36 ca API — 5 PASS, 19 FAIL, 12 OBSERVATION_ONLY. | [JSON](reports/fr08-automated-results.json), [UI](reports/fr08-ui/summary.md) |
| FR-18: 38 ca chính — 31 PASS, 1 FAIL, 5 OBSERVATION_ONLY, 1 NOT_RUN. | [JSON](reports/fr18-state-results.json) |
| T24: chỉ ba ca chức năng mỗi API; 73 assertion, 3 thất bại. | [T24 progress](docs/T24-progress.md) |

Các kết quả không nên cộng gộp thành tỷ lệ pass chung: phạm vi, đơn vị thống kê và lần chạy khác nhau. Những kỳ vọng chưa có oracle rõ vẫn cần sinh viên xác nhận.

## Tài liệu nộp bài

- [Báo cáo chính](docs/HW06-report.md), [Bug report](docs/bug-report.md), [Báo cáo CI/CD](docs/cicd-report.md).
- [AI Audit Report](docs/ai-audit-report.md), [AI Critique](docs/ai-critique.md), [nhật ký prompt](docs/prompt-log.md), [nhật ký commit](docs/git-commit-log.txt).
- [Postman / Newman](postman/README.md), [pseudocode và mô hình](skills/test_generator_model.md), [checklist](working-process/checklist.md).

## CI/CD và nội dung cần hoàn thiện

[Sample xanh](https://github.com/BDCALM/eshop-sut-for-HWork/actions/runs/48238523740) bỏ qua 28 assertion FR-08. [Sample đỏ](https://github.com/BDCALM/eshop-sut-for-HWork/actions/runs/48238558075) có 3 assertion FR-08 thất bại, chưa đáp ứng minh chứng đúng một assertion thất bại nếu đề yêu cầu. Báo cáo chi tiết và ảnh có trong [CI/CD report](docs/cicd-report.md).

Trước khi nộp, sinh viên cần duyệt nội dung AI Critique và disclosure, bổ sung verdict/chữ ký và các prompt/output gốc còn thiếu, kiểm tra yêu cầu sample CI, bổ sung bằng chứng/đồ án cá nhân chưa hoàn chỉnh và xuất các báo cáo còn lại sang PDF. Không công bố token, mật khẩu hoặc ảnh có dữ liệu cá nhân.
