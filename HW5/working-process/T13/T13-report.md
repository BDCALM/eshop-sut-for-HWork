Dựa trên dữ liệu thực tế bạn vừa nạp ở T07 (**30 tài khoản Admin**, **50 sản phẩm mẫu**, **100 đơn hàng `pending**`) và cấu trúc `backend/server.js`, đây là chiến lược thiết kế thông số và **bộ 4 Prompt từng bước (Step-by-Step)** để bạn dẫn dắt Coding Agent trên Antigravity hoàn thành **Task T13** đúng chuẩn **AI-First Strategy** của đề bài.

---

### Phần 1: Cơ sở tính toán & Lập luận thông số (Dựa trên dữ liệu thật của bạn)

Trước khi chạy prompt, bạn cần nắm rõ **3 ràng buộc kỹ thuật** từ dữ liệu CSV của bạn và mã nguồn `backend/server.js` để các kịch bản không sinh ra lỗi giả:

1. **Giới hạn 100 đơn hàng `pending` (`admin_orders.csv` = 100 dòng):**
* Trong `server.js` (`PUT /api/admin/orders/:id/status`), một đơn hàng chỉ chuyển `pending` $\rightarrow$ `confirmed` được **1 lần duy nhất**. Nếu kịch bản chạy quá 100 vòng lặp (iterations) mà vẫn gửi `confirmed` cho đơn đã xác nhận, backend sẽ trả về `400 Invalid state transition`.


* **Giải pháp:**
* **Load Test:** Khống chế tổng số iterations $\le 90$ (dưới ngưỡng 100 đơn) và lấy đơn theo chỉ số duy nhất `orders[exec.scenario.iterationInTest]` để đảm bảo 100% đơn đều là `pending`.
* **Stress & Spike Test** (tổng iterations chắc chắn $> 100$): Áp dụng cơ chế **xoay vòng 3 chặng State Machine** (`cycle = Math.floor(iter / 100)`): lượt 1–100 chuyển `pending` $\rightarrow$ `confirmed`; lượt 101–200 chuyển `confirmed` $\rightarrow$ `shipping`; lượt 201–300 chuyển `shipping` $\rightarrow$ `delivered`. Nhờ đó bạn có tới **300 lượt chuyển trạng thái hợp lệ** mà không dính lỗi `400` giả.




2. **Phân bổ 30 Admin (`admins.csv` = 30 dòng) & 50 Sản phẩm (`admin_products.csv` = 50 dòng):**
* Gán tài khoản Admin theo VU (`admins[(__VU - 1) % 30]`) để tránh 1 tài khoản bị dồn quá nhiều token cùng lúc.
* Tạo sản phẩm mới (`POST /api/products`) nối thêm hậu tố động (`_${__VU}_${__ITER}`) vào tên sản phẩm đọc từ `admin_products.csv` để tránh trùng lặp dữ liệu.


3. 3 kiểu Report View khác nhau cho 3 kịch bản (Bắt buộc theo Mục 6 đề bài):


* **Load:** Xuất **Summary Table (Console/Text)** + raw CSV (`--out csv=...`) *(tương đương Aggregate Report)*.
* **Stress:** Xuất **HTML Web Dashboard** (`K6_WEB_DASHBOARD=true K6_WEB_DASHBOARD_EXPORT=...`) + raw JSON (`--out json=...`) *(tương đương Summary Report / Dashboard)*.
* **Spike:** Xuất **Detailed Per-Endpoint Percentile & Error Trace JSON** qua `handleSummary()` + raw CSV (`--out csv=...`) *(tương đương View Results Tree / Detailed Trace)*.



| Tham số | Load (`23120242_Load_20261130.js`) | Stress (`23120242_Stress_20261130.js`) | Spike (`23120242_Spike_20261130.js`) |
| --- | --- | --- | --- |
| **Mục tiêu** | Đo hiệu năng vận hành bình thường của đội ngũ Admin | Tìm điểm gãy (bottleneck) của SQLite & Event Loop | Kiểm tra khả năng chịu sốc & phục hồi sau đột biến |
| **Virtual Users (VUs)** | `10 VUs` ổn định (tối đa 10/30 admin hoạt động đồng thời) | Tăng bậc thang: `15` $\rightarrow$ `30` $\rightarrow$ `60` $\rightarrow$ `90 VUs` | Nhảy vọt: `5 VUs` $\rightarrow$ **`100 VUs`** trong 10s $\rightarrow$ `5 VUs` |
| **Ramp-up / Stages** | `15s` ramp-up $\rightarrow$ `45s` giữ tải $\rightarrow$ `10s` ramp-down (`70s`) | 4 nấc tăng tải mỗi 30s, giữ đỉnh 30s, giảm tải 20s (`140s`) | `15s` nền $\rightarrow$ `10s` tăng vọt $\rightarrow$ `30s` giữ đỉnh $\rightarrow$ `15s` hạ $\rightarrow$ `20s` phục hồi (`90s`) |
| **Think-time (`sleep`)** | `1.5s – 2.5s` giữa các bước (mô phỏng Admin đọc Dashboard & duyệt đơn) | `0.5s – 1.0s` (giảm thời gian nghỉ để ép nghẽn I/O SQLite) | `0.2s – 0.5s` (bắn dồn dập khi mở đợt Flash Sale / xử lý sự cố) |
| **Ngưỡng (Thresholds)** | `p(95) < 500ms`, `http_req_failed < 1%` | `p(95) < 1500ms`, `http_req_failed < 5%` | `p(95) < 2000ms`, `http_req_failed < 10%` |

---

### Phần 2: Bộ 4 Prompt từng bước gửi cho Coding Agent (Antigravity)

> **Cách dùng:** Bạn gửi **lần lượt từng prompt** (xong Prompt 1 mới gửi Prompt 2...). Làm như vậy Coding Agent sẽ tự động tạo **4 mục nhật ký riêng biệt** trong `prompt-log.md` và **4 Git commit riêng biệt** trong `git-commit-log.txt` — đáp ứng tuyệt đối quy tắc *"Drive an AI tool — step by step, not with a single generic prompt"* và *"Create a new Git commit for each step"*.
> 
> 
#### Bước 1: file prompts-used/prompt1.md Thiết kế luồng E2E Pool C & Kịch bản Load Test

#### Bước 2: file prompts-used/prompt2.md Thiết kế kịch bản Stress Test (kèm xử lý xoay vòng State Machine)

#### Bước 3: file prompts-used/prompt3.md Thiết kế kịch bản Spike Test

#### Bước 4: file prompts-used/prompt4.md Kiểm thử cú pháp (Smoke Dry-run) & Xuất bảng lập luận thông số

---

### Lưu ý quan trọng sau khi chạy xong T13 (Để chuẩn bị cho T14 — Human Review)

Sau khi Coding Agent sinh xong 3 file kịch bản ở T13, bạn hãy mở đọc nhanh 3 file `.js` đó trước khi chạy thật ở T15–T17:

* Kiểm tra xem Agent có truyền đúng đường dẫn tương đối tới `HW5/test-plans/data/*.csv` từ vị trí file `.js` không (`open('./data/admins.csv')` thay vì `open('HW5/test-plans/data/admins.csv')` — vì trong k6, hàm `open()` tính đường dẫn **tương đối theo thư mục chứa file script `.js**`!).
* Nếu Agent viết sai đường dẫn `open()`, **đây chính là lỗi thực tế cực hay để bạn ghi vào mục Human Review (Task T14)** và tự tay sửa lại!