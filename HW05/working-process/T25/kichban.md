
# Kịch Bản Quay Video Demo Chính — HW05 Performance Testing (T25)

- **Sinh viên:** MSSV `23120242` | **Hệ thống SUT:** EShop (`http://localhost:3000`)
- **Phạm vi kiểm thử:** Luồng 4 — Vận hành Quản trị viên (Web Admin — Pool C)
- **Thời lượng dự kiến:** ~7 phút 30 giây (Đạt chuẩn yêu cầu $\ge 6$ phút, video Unlisted YouTube, thuyết minh tiếng Việt)
- **Bố cục màn hình bắt buộc (Split-Screen):**
  - **Nửa trái màn hình:** Terminal chạy lệnh `k6` (và mở sẵn tab thứ 2 chạy `node server.js`).
  - **Nửa phải màn hình:** Cửa sổ **Ubuntu System Monitor** (tab *Processes*, lọc theo từ khóa `node` để thấy rõ tiến trình `node server.js` cùng chỉ số `% CPU` và `Memory`) hoặc Terminal chạy `htop -p $(pgrep -d',' -f "node server.js")`.

---

## Phân bổ thời lượng tổng thể

| Phân đoạn | Nội dung thực hiện trên màn hình | Thời lượng | Mốc thời gian |
| :--- | :--- | :---: | :---: |
| **Phần 1** | Giới thiệu tổng quan, cấu hình phần cứng & kiểm tra môi trường SUT + dữ liệu CSV | 01:00 | `00:00 – 01:00` |
| **Phần 2** | Chạy **Load Test** (`10 VUs`, `70s`) & thực hiện **Reset DB** | 01:40 | `01:00 – 02:40` |
| **Phần 3** | Chạy **Stress Test** (`15 → 90 VUs`, `140s`) & thực hiện **Reset DB** | 02:35 | `02:40 – 05:15` |
| **Phần 4** | Chạy **Spike Test** (`5 → 100 → 5 VUs`, `95s`) | 01:45 | `05:15 – 07:00` |
| **Phần 5** | Minh chứng **Endurance Test** (`35 VUs`, `10 phút`) đã chạy & tổng kết | 00:35 | `07:00 – 07:35` |

> **Mẹo quay mượt mà:** Vì **Load + Stress + Spike** cộng lại mất đúng `70s + 140s + 95s = 305 giây` (~5 phút 05 giây) chạy thực tế, bạn chỉ cần quay liền mạch 3 bài này kèm phần giới thiệu (1 phút) và phần mở báo cáo Endurance 10 phút đã chạy trước đó (35 giây) là video tự nhiên đạt **~7 phút 30 giây** mà không cần cắt ghép nhiều lần.

---

## Kịch bản chi tiết từng phân đoạn

### Phần 1: Giới thiệu & Kiểm tra môi trường (`00:00 – 01:00`)

**Thao tác màn hình:**
1. Hiển thị bố cục 2 cửa sổ: bên trái là Terminal tại thư mục gốc `eshop-sut-for-HWork`, bên phải là **System Monitor** đang highlight tiến trình `node server.js`.
2. Chạy nhanh lệnh kiểm tra sức khỏe API và dữ liệu:
   ```bash
   curl -s http://localhost:3000/api/products | head -c 120 && echo ""
   wc -l HW5/test-plans/data/*.csv


**Lời thoại thuyết minh:**

> "Xin chào thầy cô và các bạn. Mình là sinh viên có mã số `23120242`. Hôm nay mình sẽ demo quá trình thực thi kiểm thử hiệu năng cho hệ thống EShop trong bài tập HW05 bằng công cụ **k6**.
> Về môi trường thực thi, mình chạy trực tiếp trên máy cá nhân Ubuntu 26.04, hostname `harry-ThinkPad-T14s-Gen-3`, CPU Intel Core i7-1270P 16 luồng và 32 GB RAM. Ở nửa màn hình bên phải là công cụ System Monitor đang theo dõi trực tiếp mức tiêu thụ CPU và RAM của tiến trình backend `node server.js` chạy ở cổng 3000.
> Luồng nghiệp vụ mình lựa chọn là **Luồng 4 — Vận hành Quản trị viên (Pool C)**, bao phủ đủ 3 nhóm API: Auth-heavy với `POST /api/login`, Read-heavy với `GET /api/admin/users`, `/api/products`, `/api/admin/orders`, và Transactional với `POST /api/products` cùng `PUT /api/admin/orders/:id/status`. Toàn bộ dữ liệu được tham số hóa từ 3 file CSV gồm 30 tài khoản Admin, 50 mẫu sản phẩm và 5,000 đơn hàng chia đều theo các trạng thái chuyển đổi hợp lệ."

---

### Phần 2: Thực thi Load Test & Reset dữ liệu (`01:00 – 02:40`)

**Thao tác màn hình:**

1. Chạy lệnh **T18 — Load Test**:
```bash
K6_WEB_DASHBOARD=true K6_WEB_DASHBOARD_EXPORT=HW5/results/html-reports/23120242_Load_20261130_dashboard.html \
k6 run --out json=HW5/results/raw-logs/23120242_Load_20261130.json HW5/test-plans/23120242_Load_20261130.js
echo "Load k6 exit code: $?"

```


2. Trong lúc k6 chạy 70 giây, di chuyển chuột nhẹ qua cột `% CPU` và `Memory` của tiến trình `node` trên System Monitor.
3. Khi chạy xong, chạy ngay lệnh **T19 — Reset sau Load**:
```bash
node HW5/scripts/reset-pool-c.js

```



**Lời thoại thuyết minh:**

> "Đầu tiên, mình thực thi kịch bản **Load Test** (`23120242_Load_20261130.js`). Kịch bản này tăng tải trong 15 giây lên 10 Virtual Users, duy trì ổn định trong 45 giây với thời gian nghỉ `think-time` từ 1.5 đến 2.5 giây để mô phỏng thao tác duyệt đơn bình thường của đội ngũ quản trị viên.
> *(Trong lúc chờ k6 chạy)* Quan sát bên cửa sổ System Monitor, khi 10 người dùng ảo hoạt động đồng thời, tiến trình `node server.js` tiêu thụ mức CPU rất thấp, chỉ quanh mức vài phần trăm, và lượng RAM giữ ổn định, không có hiện tượng nghẽn cổ chai.
> *(Khi k6 kết thúc)* Kịch bản Load Test đã hoàn tất với `exit code: 0`, tỷ lệ lỗi 0% và độ trễ p95 nằm dưới ngưỡng 500ms. Bây giờ mình chạy script `reset-pool-c.js` để xóa các sản phẩm thử nghiệm vừa sinh ra và khôi phục trạng thái ban đầu cho các đơn hàng trước khi bước sang kịch bản tiếp theo."

---

### Phần 3: Thực thi Stress Test & Reset dữ liệu (`02:40 – 05:15`)

**Thao tác màn hình:**

1. Chạy lệnh **T20 — Stress Test**:
```bash
K6_WEB_DASHBOARD=true K6_WEB_DASHBOARD_EXPORT=HW5/results/html-reports/23120242_Stress_20261130_dashboard.html \
k6 run --out json=HW5/results/raw-logs/23120242_Stress_20261130.json HW5/test-plans/23120242_Stress_20261130.js
echo "Stress k6 exit code: $?"

```


2. Trong 140 giây chạy Stress Test, chỉ rõ sự thay đổi của CPU/RAM trên System Monitor khi VUs leo qua các nấc `15 → 30 → 60 → 90 VUs`.
3. Khi chạy xong, chạy lệnh **T21 — Reset sau Stress**:
```bash
node HW5/scripts/reset-pool-c.js

```



**Lời thoại thuyết minh:**

> "Tiếp theo là kịch bản **Stress Test** (`23120242_Stress_20261130.js`) kéo dài 140 giây. Mục tiêu của bài này là ép tải tăng bậc thang từ 15 lên 30, 60 và đạt đỉnh 90 Virtual Users, đồng thời rút ngắn `think-time` xuống còn 0.5 đến 1 giây để tìm điểm nghẽn của kiến trúc Node.js đơn luồng và cơ sở dữ liệu SQLite.
> *(Giai đoạn 60–90 VUs)* Mọi người có thể thấy trên System Monitor, khi tải chạm mốc 60 đến 90 VUs, mức sử dụng CPU của tiến trình `node` tăng vọt rõ rệt do phải xử lý liên tục các câu truy vấn `LEFT JOIN` trên bảng đơn hàng và tranh chấp khóa ghi đồng thời vào file SQLite. Nhờ việc thiết kế lại bộ dữ liệu 5,000 đơn hàng độc lập sau bước Human Review, kịch bản tránh được hoàn toàn lỗi xung đột trạng thái giả.
> *(Khi k6 kết thúc)* Stress Test đã hoàn thành, xuất ra file raw log JSON cùng báo cáo dashboard HTML. Mình tiếp tục chạy `reset-pool-c.js` để làm sạch cơ sở dữ liệu chuẩn bị cho Spike Test."

---

### Phần 4: Thực thi Spike Test (`05:15 – 07:00`)

**Thao tác màn hình:**

1. Chạy lệnh **T22 — Spike Test**:
```bash
k6 run --out json=HW5/results/raw-logs/23120242_Spike_20261130.json HW5/test-plans/23120242_Spike_20261130.js
echo "Spike k6 exit code: $?"

```


2. Theo dõi biểu đồ VUs nhảy vọt từ `5 → 100 VUs` trong 10 giây, giữ đỉnh 30 giây, sau đó hạ về `5 VUs` trong giai đoạn phục hồi (recovery).

**Lời thoại thuyết minh:**

> "Kịch bản thứ ba là **Spike Test** (`23120242_Spike_20261130.js`) trong 95 giây. Kịch bản bắt đầu với mức tải nền 5 VUs trong 15 giây, sau đó tạo cú sốc tăng đột biến lên 100 VUs chỉ trong vòng 10 giây với `think-time` rất ngắn từ 0.2 đến 0.5 giây, mô phỏng tình huống nhiều quản trị viên đồng loạt thao tác xử lý sự cố trong đợt Flash Sale.
> *(Khi đạt đỉnh 100 VUs)* Tại đỉnh 100 VUs, tiến trình backend chịu áp lực đột ngột khiến độ trễ trung bình và p95 tăng cao hơn so với Load Test. Sau 30 giây chịu đỉnh, tải được hạ nhanh về 5 VUs để quan sát khả năng phục hồi. Có thể thấy CPU của tiến trình `node` nhanh chóng hạ nhiệt và độ trễ các request sau đó trở lại mức ổn định bình thường, chứng tỏ hệ thống không bị treo hay rò rỉ tài nguyên sau cú sốc tải.
> *(Khi k6 kết thúc)* Kết thúc Spike Test, hàm `handleSummary` đã xuất ra báo cáo chi tiết độ trễ và phân phối mã trạng thái HTTP tách riêng cho từng nhóm API."

---

### Phần 5: Minh chứng Endurance Test 10 phút & Tổng kết (`07:00 – 07:35`)

**Thao tác màn hình:**

1. Hiển thị danh sách file kết quả đã xuất trong `HW5/results/raw-logs/` và `HW5/results/html-reports/`, sau đó mở nhanh báo cáo `HW5/results/html-reports/23120242_Endurance_20261130_report.md` (hoặc `.html`) trong Terminal/trình duyệt để cho thấy số liệu chạy 10 phút ở `35 VUs`:
```bash
ls -lh HW5/results/raw-logs/ HW5/results/html-reports/
cat HW5/results/html-reports/23120242_Endurance_20261130_report.md

```



**Lời thoại thuyết minh:**

> "Cuối cùng, đối với bài **Endurance Test** (`23120242_Endurance_20261130.js`) chạy duy trì 35 VUs liên tục trong 10 phút, mình đã thực thi hoàn tất trước đó để tiết kiệm thời gian video. Như trên màn hình báo cáo phân tích theo từng phút, hệ thống duy trì ổn định mức thông lượng RPS và bộ nhớ RAM của tiến trình Node.js không có dấu hiệu memory leak trong suốt 10 phút chịu tải.
> Toàn bộ raw logs, báo cáo HTML/Markdown và ảnh chụp giám sát tài nguyên đã được lưu trữ đầy đủ trong thư mục `HW5/results/` và `HW5/evidence/`. Cảm ơn thầy cô và các bạn đã theo dõi!"

```

---

### Checklist nhanh trước khi bấm nút Record (OBS Studio)
* [ ] Đã chạy `node HW5/scripts/reset-pool-c.js` để DB sạch trước khi bắt đầu quay.
* [ ] Đã chuyển **System Monitor** sang tab **Processes**, gõ `node` vào ô tìm kiếm (hoặc chọn `My Processes`) để dòng `node server.js` luôn nằm cố định trên màn hình, không bị nhảy vị trí.
* [ ] Đã kiểm tra micro thu âm rõ tiếng Việt và đặt chế độ video YouTube là **Unlisted** sau khi tải lên[cite: 1].

