# Báo cáo CI/CD kiểm thử API — HW06

- **Sinh viên:** Nguyễn Văn Bình Dương — MSSV `23120242`.
- **Repository:** https://github.com/BDCALM/eshop-sut-for-HWork
- **Workflow:** `.github/workflows/api-tests.yml`; Node.js 22, Newman 6.2.3, GitHub Actions.

## 1. Thiết kế pipeline

Workflow chạy trên `ubuntu-latest` khi push hoặc pull request thay đổi các đường dẫn được lọc, và hỗ trợ `workflow_dispatch`. Runner checkout repository, cài backend và Newman, chạy `backend/server.js` nền, chờ `GET /api/products` trả về danh sách seed, sau đó chạy các nhóm chức năng Newman của ba API. Script phân tích tạo báo cáo tóm tắt; artifact tải lên gồm Markdown và số liệu HTML/JSON đã loại thông tin nhạy cảm. Báo cáo JSON thô được đặt trong thư mục tạm của runner vì có thể chứa thông tin đăng nhập hoặc token.

Các sample hiện chạy **ba ca chức năng cho mỗi API**, không phải toàn bộ test suite. Số liệu dưới đây lấy từ artifact `hw06-newman-sanitized-metrics` của từng GitHub Actions run. Một assertion bị skip không được tính là pass.

## 2. Sample 1 — CI xanh, bỏ qua assertion FR-08

- **Nhánh / commit:** `hw06-ci-sample-green` / [`302adea`](https://github.com/BDCALM/eshop-sut-for-HWork/commit/302adea4f2b4861de53e7af679f75edcc356c331).
- **PR:** [#35](https://github.com/BDCALM/eshop-sut-for-HWork/pull/35).
- **GitHub Actions:** [Run 48238523740](https://github.com/BDCALM/eshop-sut-for-HWork/actions/runs/48238523740) — `success`.

| API | Request | Assertion tổng | Passed | Failed | Skipped |
| --- | ---: | ---: | ---: | ---: | ---: |
| FR-04 | 33 | 33 | 33 | 0 | 0 |
| FR-08 | 22 | 28 | 0 | 0 | 28 |
| FR-18 | 12 | 12 | 12 | 0 | 0 |
| **Tổng** | **67** | **73** | **45** | **0** | **28** |

Kết quả xanh không chứng minh các assertion FR-08 đã đạt, vì toàn bộ 28 assertion trong nhóm này được bỏ qua.

![Sample xanh — GitHub Actions](../evidence/screenshots/cicd/CI-sample-green-run.png)

[Ảnh PR và checks mẫu xanh](../evidence/screenshots/cicd/CI-sample-green.png)

## 3. Sample 2 — CI đỏ, bật assertion FR-08

- **Nhánh / commit:** `hw06-ci-sample-red` / [`d9e2b4a`](https://github.com/BDCALM/eshop-sut-for-HWork/commit/d9e2b4a1ba3987fb2a87f15e91708c1fbbe5f01b).
- **PR:** [#36](https://github.com/BDCALM/eshop-sut-for-HWork/pull/36).
- **GitHub Actions:** [Run 48238558075](https://github.com/BDCALM/eshop-sut-for-HWork/actions/runs/48238558075) — `failure`.

| API | Request | Assertion tổng | Passed | Failed | Skipped |
| --- | ---: | ---: | ---: | ---: | ---: |
| FR-04 | 33 | 33 | 33 | 0 | 0 |
| FR-08 | 22 | 28 | 25 | 3 | 0 |
| FR-18 | 12 | 12 | 12 | 0 | 0 |
| **Tổng** | **67** | **73** | **70** | **3** | **0** |

Ba assertion thất bại đều kiểm tra giỏ rỗng sau checkout ở TC-FR08-001–003; theo dõi tại [Issue #33](https://github.com/BDCALM/eshop-sut-for-HWork/issues/33). **Lần chạy này không phải minh chứng “chỉ một test thất bại”**: cần tạo và chạy sample riêng nếu yêu cầu bài tập bắt buộc đúng một lỗi.

![Sample đỏ — GitHub Actions](../evidence/screenshots/cicd/CI-sample-red.png)

## 4. Giới hạn và khả năng tái lập

- Hai run được xác minh qua metadata GitHub Actions và artifact của từng run. Kết quả phản ánh commit của từng nhánh, không suy ra mọi thay đổi trên `main`.
- Backend chạy trên runner GitHub Actions và dùng SQLite của runner; không cần chạy backend trên máy sinh viên cho job đó.
- Số liệu Newman là số **assertion**, không phải số lượng test case đã audit. Các báo cáo đã loại nội dung nhạy cảm, không phải báo cáo raw đầy đủ.
- Ảnh hai run thể hiện trạng thái tổng quan; chúng không thay thế ảnh chi tiết log nếu đề bài yêu cầu.
