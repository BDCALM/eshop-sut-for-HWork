# Checklist Thực Hiện HW05 – Performance Testing (v2)

* **Môn học:** Kiểm thử phần mềm (HW05-AI)
* **Luồng nghiệp vụ E2E đã chọn:** **Luồng 4 — Vận hành Quản trị viên (Pool C: Web Admin)**
  * **Auth-heavy:** Đăng nhập tài khoản Admin & kiểm tra phân quyền (`FR-02`, `FR-12`)
  * **Read-heavy:** Xem Dashboard thống kê (`FR-13`), danh sách sản phẩm (`FR-15`) và danh sách đơn hàng (`FR-18`)
  * **Transactional:** Tạo mới/cập nhật sản phẩm (`FR-15`) và cập nhật trạng thái đơn hàng (`FR-18`)
* **Deadline nộp bài Moodle:** **22:00 – 01/11** *(Không chấp nhận nộp trễ; thiếu bất kỳ tài liệu bắt buộc nào sẽ bị 0 điểm)*
* **Định dạng file nộp:** `<StudentID>_HW05_AI_Performance_<SelfAssessedGrade>.zip`
* **Mục tiêu điểm tự đánh giá:** `___ / 100`

---

## Giai đoạn 1: Khởi tạo Môi trường, Repository & Dữ liệu Pool C (Setup)

* [x] **T01:** Chốt **Luồng 4 — Vận hành Quản trị viên (Pool C)** và xác nhận với các thành viên trong nhóm để đảm bảo không bị trùng lặp luồng nghiệp vụ.
* [x] **T02:** Khởi tạo **Public GitHub Repository**, bật tính năng **GitHub Issues** và dựng sẵn cây thư mục chuẩn (`docs/`, `test-plans/data/`, `results/`, `evidence/`, `skills/`).
* [x] **T03:** Thiết lập quy tắc tự động ghi nhật ký AI (file `AGENTS.md` hoặc rule trong IDE) để tự động lưu *Tên AI tool, Ngày giờ, Prompt, Output* sau mỗi lượt tương tác.
* [x] **T04:** Clone SUT (`https://github.com/ttbhanh/eshop-sut`) về đúng máy tính có `hostname` trùng với các bài HW trước; chạy thử và khảo sát chi tiết các endpoint/port của Pool C (`FR-02`, `FR-12`, `FR-13`, `FR-15`, `FR-18`), cơ chế token/role Admin và chính sách khóa tài khoản sau 3 lần login sai.
* [x] **T05:** Chụp màn hình cấu hình phần cứng (`screenfetch` hoặc `dxdiag` hiển thị rõ `hostname`) và lập bảng thông số phần cứng của máy chạy test.
* [x] **T06:** Cài đặt và kiểm tra hoạt động của công cụ test (**JMeter** hoặc **k6**), trình giám sát tài nguyên (`htop` / Task Manager / Activity Monitor) và phần mềm quay màn hình (OBS Studio).
* [x] **T07:** Chuẩn bị dữ liệu nền Pool C trong database của EShop và xuất các file `.csv` đầu vào:
  * `admins.csv`: Seed sẵn 20–50 tài khoản có quyền Admin (tránh dùng 1 tài khoản duy nhất gây sập dây chuyền khi Stress/Spike).
  * `admin_products.csv`: Dữ liệu mẫu phục vụ tạo/cập nhật sản phẩm (`FR-15`).
  * `admin_orders.csv`: Danh sách `order_id` và trạng thái chuyển đổi hợp lệ cho `FR-18`.
  * Chuẩn bị sẵn script/câu lệnh SQL để **reset trạng thái khóa tài khoản** (`FR-02`) và **dọn dẹp dữ liệu sản phẩm/đơn hàng test** giữa các lần chạy.
* [x] **T08:** Tạo Git commit cho bước khởi tạo cấu trúc repository, file cấu hình và bộ dữ liệu CSV Pool C.

---

## Giai đoạn 2: Xây dựng & Demo Agent Skill (10 điểm)

* [x] **T09:** Thiết kế và đóng gói **Agent Skill** hỗ trợ quy trình thiết kế test plan hiệu năng và phân tích log `.jtl` để có thể tái sử dụng cho các nhóm endpoint khác.
* [x] **T10:** Chạy kiểm thử end-to-end **Agent Skill** trên trọn vẹn một nhóm endpoint (ví dụ: nhóm **Read-heavy của Pool C** gồm `FR-13` Dashboard, `FR-15` Product List, `FR-18` Order List) để xác nhận tính hoạt động.
* [ ] **T11:** Quay video demo quá trình sử dụng Agent Skill chạy trọn vẹn trên nhóm endpoint đó và tải lên YouTube (lưu lại link).
* [ ] **T12:** Tạo Git commit cho mã nguồn và tài liệu hướng dẫn của Agent Skill.

---

## Giai đoạn 3: Task 1 — Thiết kế, Review & Thực thi Kiểm thử Hiệu năng Pool C (70 điểm)

* [x] **T13:** Dẫn dắt AI từng bước (không dùng 1 prompt chung chung) để thiết kế 3 Test Plan (**Load**, **Stress**, **Spike**) cho **Luồng 4 (Admin Pool C)**; ghi lại lập luận chọn thông số (`think-time`, `ramp-up`, số `threads`/VUs phù hợp với đặc thù truy vấn Dashboard/Order của Admin).
* [x] **T14:** Cấu hình đọc dữ liệu từ `admins.csv`, `admin_products.csv`, `admin_orders.csv` (kết hợp biến động như `${__UUID}`/`${__Random}` cho tên/SKU sản phẩm mới để tránh lỗi trùng khóa duy nhất) và thiết lập **3 loại Listener / Report View khác nhau** cho 3 kịch bản (không lặp lại loại report).
* [x] **T15:** Đặt tên 3 file Test Plan tuân thủ đúng quy tắc: `{StudentID}_{ScenarioType}_{YYYYMMDD}`.
* [x] **T16:** Thực hiện **Human Review**: rà soát, sửa các lỗi do AI sinh ra (thiếu header Authorization/role Admin cho `FR-12`, tham số tải phi thực tế, thiếu assertion bắt lỗi `401`/`403`/`409`, chưa xử lý account lockout...) và ghi chú nguyên nhân AI sai/thiếu để đưa vào báo cáo.
* [x] **T17:** Tạo từng Git commit riêng biệt cho mỗi Test Plan (`Load`, `Stress`, `Spike`) sau khi hoàn tất rà soát và chỉnh sửa.
* [x] **T18:** Chạy kịch bản **Load Test (30đ)**: lưu toàn bộ file `.jtl` gốc, xuất thư mục HTML report, chụp ảnh màn hình tool test + resource monitor tiến trình backend **trong cùng một khung hình**.
* [x] **T19:** Chạy script **reset trạng thái khóa tài khoản (`FR-02`)** và **khôi phục trạng thái dữ liệu sản phẩm/đơn hàng (`FR-15`, `FR-18`)** sau đợt Load Test; ghi lại các bước thực hiện vào báo cáo.
* [x] **T20:** Chạy kịch bản **Stress Test (20đ)**: lưu toàn bộ file `.jtl` gốc, xuất thư mục HTML report, chụp ảnh màn hình tool test + resource monitor tiến trình backend **trong cùng một khung hình**.
* [x] **T21:** Chạy script **reset trạng thái khóa tài khoản** và **dọn dẹp dữ liệu DB** giữa đợt Stress Test và Spike Test.
* [x] **T22:** Chạy kịch bản **Spike Test (20đ)**: lưu toàn bộ file `.jtl` gốc, xuất thư mục HTML report, chụp ảnh màn hình tool test + resource monitor tiến trình backend **trong cùng một khung hình**.
* [x] **T23:** Chạy **Endurance / Soak Test** (10–15 phút ở mức tải duy trì trên luồng Admin — lưu ý xử lý làm mới token nếu phiên đăng nhập hết hạn giữa chừng) để xác định ngưỡng chịu tải thực tế trên phần cứng của bạn (ghi nhận số liệu cụ thể: max stable RPS, trần RAM/CPU...).
* [x] **T24:** Ghi nhận các lỗi chức năng hoặc vấn đề hiệu năng thực tế phát hiện được ở Pool C (ví dụ: nghẽn truy vấn thống kê `FR-13` Dashboard, race condition khi cập nhật trạng thái đơn hàng `FR-18`...) lên trang **GitHub Issues** kèm ảnh chụp màn hình bằng chứng.
* [ ] **T25:** Quay **video demo chính** (dài tối thiểu **6 phút**, quay rõ tool test và resource monitor trong cùng một khung hình, có **giọng thuyết minh tiếng Việt của chính bạn**) và tải lên YouTube ở chế độ **Unlisted**.

---

## Giai đoạn 4: Task 2 — Phân tích Log bằng AI & Săn lỗi Suy diễn sai (10 điểm)

* [ ] **T26:** Cung cấp các file `.jtl` gốc của Luồng 4 cho AI để phân tích kết quả hiệu năng từng endpoint (`FR-02`, `FR-12`, `FR-13`, `FR-15`, `FR-18`) và đề xuất các ngưỡng (thresholds).
* [ ] **T27:** Thực hiện **Misinterpretation Hunt**: kiểm tra chéo phân tích của AI với file `.jtl` thô, chỉ ra từng điểm AI đọc sai/hiểu nhầm chỉ số (ví dụ: nhầm lẫn lỗi `401/403` do lockout với lỗi server `500`, tính sai `p95`/throughput...) và trích dẫn giá trị chính xác từ log gốc để phản biện.
* [ ] **T28:** Yêu cầu AI đề xuất các giải pháp tối ưu hóa cho các API Admin (ví dụ: đánh index cho bảng Orders/Products để tăng tốc Dashboard `FR-13`, connection pool, SQLite WAL...) và phân loại từng đề xuất là **Feasible (Khả thi)** hay **Hallucinated (Ảo giác)** kèm lập luận kỹ thuật dựa trên kiến trúc thật của `eshop-sut`.
* [ ] **T29:** Tạo Git commit cho phần kết quả phân tích và phản biện AI.

---

## Giai đoạn 5: Task 3 — Đề xuất Continuous Performance Testing (10 điểm)

* [ ] **T30:** Đề xuất mô hình **Continuous Performance Testing** tự động theo dõi commit của SUT, quyết định khi nào kích hoạt chạy test hiệu năng (ví dụ: khi có thay đổi ở các controller/query của Admin/Orders/Products) và cảnh báo suy giảm độ trễ `p95`.
* [ ] **T31:** Vẽ sơ đồ luồng (**Flow Chart**) cho pipeline đề xuất và viết phần phân tích đánh đổi (**Trade-offs** giữa chi phí hạ tầng chạy test và báo động giả / *false alarms*).
* [ ] **T32:** Tạo Git commit cho phần đề xuất Continuous Performance Testing.

---

## Giai đoạn 6: Hoàn thiện Tài liệu, Kiểm tra Chéo & Nộp bài (Trước 22:00 – 01/11)

* [ ] **T33:** Hoàn thiện **Báo cáo chính (Main Report)** bao gồm đầy đủ nội dung Task 1 (Luồng 4 Pool C), Task 2 và Task 3; xuất ra cả 2 định dạng **Markdown (`.md`)** và **PDF (`.pdf`)**.
* [ ] **T34:** Viết đoạn **AI Critique** dài từ **200–300 từ** trả lời đầy đủ 3 câu hỏi quy định của đề bài.
* [ ] **T35:** Hoàn thiện **AI Audit Report** (lời tuyên bố dùng AI + nhật ký đầy đủ các tương tác + AI Critique) và xuất ra cả 2 định dạng **Markdown (`.md`)** và **PDF (`.pdf`)**.
* [ ] **T36:** Hoàn thiện file `README.md` gồm: bảng tự chấm điểm (mục 15), tóm tắt các kịch bản đã chạy, nhóm endpoint Pool C đã phủ, ngưỡng endurance kèm số liệu, số bug/vấn đề hiệu năng, link GitHub repo và đầy đủ các link video YouTube.
* [ ] **T37:** Xuất toàn bộ lịch sử commit ra file văn bản (`git log --stat > docs/git-commit-log.txt`) và push toàn bộ mã nguồn, tài liệu lên **Public GitHub Repository**.
* [ ] **T38:** Kiểm tra chéo toàn bộ điều kiện chống gian lận & quy định bắt buộc:
  * Tên 3 file test plan khớp chuẩn `{StudentID}_{ScenarioType}_{YYYYMMDD}`.
  * Đính kèm đầy đủ 3 file `.jtl` gốc (không chỉ file tóm tắt) và 3 thư mục HTML report.
  * Video demo chính >= 6 phút, chế độ Unlisted, có giọng thuyết minh tiếng Việt, hiển thị tool test + resource monitor cùng khung hình.
  * Ảnh phần cứng hiển thị `hostname` trùng khớp với các bài HW trước.
  * Main Report và AI Audit Report đều có đủ cả 2 bản `.md` và `.pdf`.
* [ ] **T39:** Đóng gói toàn bộ bài làm thành file `<StudentID>_HW05_AI_Performance_<SelfAssessedGrade>.zip` và nộp lên **Moodle** trước **22:00 ngày 01/11**.