## 1. Giải thích từ đầu: 3 vấn đề trong 3 file k6 đang hoạt động thế nào?

Để hiểu rõ 3 lỗi này, bạn chỉ cần nắm **2 khái niệm gốc của k6**:

* **VU (Virtual User — Người dùng ảo):** Mỗi VU giống như một nhân viên Admin độc lập đang ngồi bấm máy. Khi chạy 10 VUs tức là có 10 người cùng thao tác song song.
* **Iteration (Vòng lặp) & `exec.scenario.iterationInTest`:** Mỗi lần một VU chạy trọn vẹn 1 lượt từ đầu đến cuối (**Đăng nhập -> Xem Dashboard/Đơn hàng -> Tạo sản phẩm -> Duyệt 1 đơn hàng**) được tính là **1 iteration**. Biến `exec.scenario.iterationInTest` là bộ đếm dùng chung toàn cục cho tất cả VUs: VU nào bắt đầu lượt mới trước thì nhận số `0`, người tiếp theo nhận `1`, `2`, `3`...

Từ cơ chế trên, 3 file script hiện tại gặp 3 vấn đề sau:

### Vấn đề 1: Bài Load bị "đói dữ liệu" đơn hàng (~30% vòng lặp cuối bỏ qua bước duyệt đơn)

* **Chuyện gì đang xảy ra trong code?**
Trong file `23120242_Load_20261130.js`, kịch bản chạy tổng cộng 70 giây (15s tăng dần từ 0 lên 10 VUs, 45s giữ 10 VUs, 10s giảm về 0).


* Tổng "sức người × thời gian" (VU-seconds) là:

$$(15 \times 5) + (45 \times 10) + (10 \times 5) = 575 \text{ VU-giây}$$


* Mỗi vòng lặp, VU phải dừng nghỉ (`think()`) **2 lần**, mỗi lần ngẫu nhiên từ `1.5s` đến `2.5s` (tức trung bình `4 giây` tiền nghỉ cho 1 vòng lặp).


* Lấy tổng `575 VU-giây` chia cho `4 giây/vòng`, k6 sẽ chạy được khoảng **135–145 vòng lặp**.


* **Mâu thuẫn ở đâu?**
File `admin_orders.csv` của bạn chỉ có **100 đơn hàng** (`order_id` từ 1 đến 100), và code đang chặn bằng điều kiện `if (exec.scenario.iterationInTest < orders.length)`.


* **100 vòng đầu (`0` -> `99`):** Chạy đủ cả tạo sản phẩm lẫn duyệt đơn hàng.
* **35–45 vòng cuối (`100` -> `144`):** Hết đơn trong CSV nên code nhảy vào nhánh `else { skippedOrders.add(1) }` — tức là **vẫn tạo sản phẩm mới nhưng bỏ qua hoàn toàn bước cập nhật đơn hàng**.




* **Hậu quả:** Khoảng **26%–31%** số vòng lặp ở giai đoạn cuối bài Load bị mất một nửa khối lượng giao dịch ghi (Write), làm tỷ lệ tải giữa các API bị méo mó so với thiết kế ban đầu.

### Vấn đề 2: Xung đột trạng thái (Race Condition) & Cạn dữ liệu ở bài Stress và Spike

Ở 2 file `23120242_Stress_20261130.js` và `23120242_Spike_20261130.js`, để tận dụng 100 đơn hàng cho nhiều hơn 100 vòng lặp, script chia vòng lặp thành 3 chu kỳ (`cycle`):

* Vòng `0`–`99` (`cycle = 0`): Đẩy 100 đơn từ `pending` -> `confirmed`.
* Vòng `100`–`199` (`cycle = 1`): Đẩy lại 100 đơn đó từ `confirmed` -> `shipping`.
* Vòng `200`–`299` (`cycle = 2`): Đẩy tiếp 100 đơn đó từ `shipping` -> `delivered`.



Cách chia này phát sinh **2 lỗi nghiêm trọng** khi chạy thực tế ở tải cao (90–100 VUs):

1. **Đua tốc độ giữa các VU (Race Condition):**
Số thứ tự `iterationInTest` được cấp **ngay lúc VU bắt đầu vòng lặp**, chứ không phải lúc request `PUT` chạm tới server.
* *Ví dụ thực tế:* VU #1 nhận `iter = 99` (đơn số `100`, chuyển `pending` -> `confirmed`), nhưng đúng lúc đó máy hơi khựng nên VU #1 gửi request chậm mất 0.5 giây. Trong tích tắc đó, VU #50 bắt đầu `iter = 100` (cũng nhắm vào đơn số `100`, nhưng gửi lệnh `confirmed` -> `shipping`) và đến server **trước** VU #1.
* Server kiểm tra thấy đơn `100` trong SQLite vẫn đang là `pending` mà lại đòi lên `shipping` -> báo lỗi **`400 Invalid state transition`**. Tương tự, nếu `iter = 0` bị lỗi đăng nhập (`!token` nên thoát sớm), đơn số `1` mãi mãi nằm ở `pending`, kéo theo `iter = 100` và `iter = 200` đều dính lỗi `400` dây chuyền.




2. **Cạn sạch đơn hàng sau mốc 300 vòng (Điểm Coding Agent chưa nhắc tới nhưng rất quan trọng):**
* Bài Stress chạy 140 giây lên tới 90 VUs (~`6,675 VU-giây`, nghỉ ~`1.5s/vòng`) sẽ sinh ra khoảng **3,000–4,400 vòng lặp**.


* Bài Spike chạy 95 giây vọt lên 100 VUs (~`4,500 VU-giây`, nghỉ ~`0.7s/vòng`) sẽ sinh ra khoảng **4,000–6,400 vòng lặp**.


* Vì code dừng ở `cycle = 2` (tức **vòng thứ 300**), từ vòng `301` đến vòng `4,000+` (`targetStatus === null`), **hơn 90% thời gian chạy Stress và Spike sẽ bỏ qua hoàn toàn API cập nhật trạng thái đơn hàng**!





### Vấn đề 3: Phụ thuộc thư viện ngoài qua Internet (`PapaParse`)

* Cả 3 file đều có dòng:
```javascript
import Papa from 'https://jslib.k6.io/papaparse/5.1.1/index.js';

```





* **Chuyện gì xảy ra?** Trước khi gửi bất kỳ request nào tới EShop, k6 phải kết nối Internet lên máy chủ `jslib.k6.io` để tải file thư viện đọc CSV này về.
* **Hậu quả:** Nếu lúc bạn chạy test hoặc đang quay video demo mà mạng chập chờn, đứt kết nối, hoặc `jslib.k6.io` phản hồi chậm, k6 sẽ báo lỗi mạng và **chết ngay từ lúc khởi động** dù server EShop đang chạy hoàn toàn bình thường trên `localhost`.

---

## 2. Đánh giá giải pháp của Coding Agent: Có phù hợp không?

Nhìn chung, Coding Agent đã **bắt đúng bệnh và phân tích rất trung thực** (thậm chí chỉ rõ từng số dòng code gây lỗi). Tuy nhiên, xét trên tiêu chí chấm điểm của **HW05** và khối lượng vòng lặp thực tế của Stress/Spike, mức độ phù hợp của từng giải pháp như sau:

| Vấn đề | Giải pháp của Coding Agent | Đánh giá & Mức độ phù hợp |
| --- | --- | --- |
| **1. Load thiếu đơn hàng** | Giữ nguyên thời gian chạy (`stages`) và `think-time`, chỉ cần **seed thêm khoảng 200 đơn hàng `pending**` vào `admin_orders.csv` (vì `575 / 3s ≈ 192` vòng lặp tối đa) và giữ bộ đếm `skippedOrders` để phòng hờ. | **Rất phù hợp.** Giải pháp này giữ nguyên biểu đồ tải chuẩn của bài Load mà không làm mất bước cập nhật đơn ở 30% cuối bài. |
| **2. Race Condition & Cạn đơn ở Stress/Spike** | Đề xuất 2 hướng: *(a)* Seed sẵn **3 nhóm đơn hàng tách biệt** (`pending`, `confirmed`, `shipping`), mỗi đơn chỉ dùng 1 lần; hoặc *(b)* Giao mỗi đơn cho 1 VU sở hữu cố định và chỉ chuyển tiếp khi bước trước trả về `200`. | **Đúng về logic nhưng cần nâng số lượng đơn.** Nếu dùng hướng *(a)* mà chỉ seed 300 đơn thì bài Stress/Spike (~4,000 vòng lặp) vẫn sẽ hết sạch đơn sau 10 giây đầu! Để hướng *(a)* chạy mượt từ đầu đến cuối Stress/Spike, bạn cần seed khoảng **5,000 đơn hàng** (chia đều `pending`, `confirmed`, `shipping` — SQLite tạo 5,000 dòng chỉ mất ~0.1 giây) để mỗi iteration lấy một `order_id` độc nhất vô nhị. |
| **3. Phụ thuộc `PapaParse` online** | Tải file `papaparse` về lưu cục bộ trong repo (**vendoring** vào `HW5/test-plans/lib/papaparse.js`) và `import` từ đường dẫn local thay vì HTTPS. | **Phù hợp và an toàn nhất.** Vừa chạy offline 100% không bao giờ sợ rớt mạng lúc quay video, vừa giữ nguyên khả năng xử lý các ký tự đặc biệt (dấu phẩy, ngoặc kép) trong CSV mà không lo lỗi parser tự viết tay. |

---

### Bạn nên làm gì tiếp theo cho Task T16 (Human Review)?

Bạn đang có một bộ bằng chứng cực kỳ chất lượng cho **T16 (Human Review)** vì chính bạn đã phát hiện ra 3 điểm yếu này và kiểm chứng lại cùng AI. Khi gửi prompt yêu cầu Coding Agent sửa code cho T16, bạn chỉ cần chốt 3 yêu cầu gọn sau:

1. **Tải `papaparse.min.js` về lưu cục bộ** tại `HW5/test-plans/lib/papaparse.js` và đổi `import` trong cả 3 file script sang đường dẫn local.
2. **Nâng cấp `seed-pool-c.js` và `reset-pool-c.js**` để tạo sẵn **5,000 đơn hàng** chia 3 trạng thái gốc (`pending`, `confirmed`, `shipping`) xuất ra `admin_orders.csv` — giải quyết triệt để cả tình trạng thiếu đơn ở **Load** lẫn lỗi Race Condition và cạn đơn sau 300 vòng ở **Stress/Spike**.
3. **Ghi lại toàn bộ quá trình phát hiện 3 lỗi trên** vào mục **Human Review (Task 1)** trong báo cáo `docs/report.md` để ăn trọn điểm phần phản biện lỗi của AI.