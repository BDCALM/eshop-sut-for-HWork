# T18–T23 — Lệnh thực thi kiểm thử Pool C

Chạy các lệnh Bash trong Ubuntu Terminal từ thư mục gốc `eshop-sut-for-HWork`. Cần Node.js, dependency của backend và k6. Các lệnh dưới đây tạo dữ liệu và chạy tải thực tế trên `http://localhost:3000`.

## Chuẩn bị

Mở một terminal backend và giữ terminal này chạy:

```bash
cd backend
npm install
node server.js
```

Backend hiện tại khởi tạo lại các bảng khi khởi động. Sau khi backend đã sẵn sàng, mở Ubuntu Terminal thứ hai tại thư mục gốc dự án và tạo lại dữ liệu Pool C:

```bash
mkdir -p HW5/results/raw-logs HW5/results/html-reports HW5/evidence/monitoring
node HW5/scripts/seed-pool-c.js && curl --fail --silent --show-error -o /dev/null http://localhost:3000/api/products
```

Mở System Monitor → Processes và tìm tiến trình `node` chạy `server.js` (dùng `pgrep -af "node server.js"` để xác định PID). Sắp xếp cửa sổ k6 và System Monitor để cùng xuất hiện trong ảnh chụp của từng bài. Ghi nhận thời gian, CPU và bộ nhớ của backend trong khi tải đang chạy.

Chạy lệnh bên dưới để seeding data phù hợp và chạy smoke test:
```bash
node HW5/scripts/seed-pool-c.js &&
k6 run --vus 1 --iterations 1 HW5/test-plans/23120242_Load_20261130.js
```

## T18 — Load Test

```bash
K6_WEB_DASHBOARD=true K6_WEB_DASHBOARD_EXPORT=HW5/results/html-reports/23120242_Load_20261130_dashboard.html \
k6 run --out json=HW5/results/raw-logs/23120242_Load_20261130.json HW5/test-plans/23120242_Load_20261130.js
load_exit=$?
echo "Load k6 exit code: $load_exit"
```

Chụp ảnh k6 và System Monitor cùng khung hình trong lúc chạy, lưu tại `HW5/evidence/monitoring/`. Lưu bảng tổng hợp do script tạo và dashboard HTML cùng raw JSON. Exit code khác 0 có thể phản ánh threshold thất bại, cần kiểm tra console và raw log.

## T19 — Reset sau Load

```bash
node HW5/scripts/reset-pool-c.js || echo 'Reset after Load failed'
```

Ghi thời gian, lệnh, số admin và đơn hàng đã reset, số sản phẩm đã xóa cùng kết quả thực tế vào `HW5/docs/report.md`.

## T20 — Stress Test

```bash
K6_WEB_DASHBOARD=true K6_WEB_DASHBOARD_EXPORT=HW5/results/html-reports/23120242_Stress_20261130_dashboard.html \
k6 run --out json=HW5/results/raw-logs/23120242_Stress_20261130.json HW5/test-plans/23120242_Stress_20261130.js
stress_exit=$?
echo "Stress k6 exit code: $stress_exit"
```

Chụp ảnh k6 và System Monitor cùng khung hình, đặc biệt khi đạt tải cao. Giữ raw JSON, JSON summary của script và dashboard HTML.

## T21 — Reset sau Stress

```bash
node HW5/scripts/reset-pool-c.js || echo 'Reset after Stress failed'
```

Ghi kết quả reset thực tế vào báo cáo trước khi chạy Spike.

## T22 — Spike Test

```bash
k6 run --out json=HW5/results/raw-logs/23120242_Spike_20261130.json HW5/test-plans/23120242_Spike_20261130.js
spike_exit=$?
echo "Spike k6 exit code: $spike_exit"
```

Chụp ảnh k6 và System Monitor cùng khung hình trong đợt tăng đột biến và giai đoạn phục hồi. Giữ raw JSON và báo cáo Markdown/HTML chi tiết do script tạo.

## T23 — Endurance / Soak Test

Dùng plan Endurance riêng. Plan tăng từ 0 lên 35 VU trong 30 giây, giữ 35 VU trong 10 phút rồi giảm về 0 trong 15 giây. Mỗi VU giữ token riêng và kiểm tra phiên qua `GET /api/users/me`. Sau khi hết dữ liệu CSV, plan tạo đơn thử nghiệm qua checkout rồi xác nhận đơn mới.

```bash
if node HW5/scripts/reset-pool-c.js; then
  k6 run --out csv=HW5/results/raw-logs/23120242_Endurance_20261130.csv HW5/test-plans/23120242_Endurance_20261130.js
  endurance_exit=$?
  echo "Endurance k6 exit code: $endurance_exit"
  node HW5/scripts/reset-pool-c.js
fi
```

Lưu CSV gốc và hai báo cáo `23120242_Endurance_20261130_report.html` và `23120242_Endurance_20261130_report.md` trong `HW5/results/html-reports/`. Chụp k6 và System Monitor cùng khung hình khi bắt đầu, giữa và cuối giai đoạn giữ tải. Các ảnh bên dưới là từ lần chạy baseline trước đó.


Đối chiếu RPS, độ trễ p95 và tỷ lệ lỗi theo từng phút với CPU và RAM của tiến trình backend. Một lần chạy cho biết mức tải ổn định quan sát được tại 35 VU. Cần so sánh thêm các mức tải để xác định ngưỡng cao nhất.

Raw log dùng định dạng gốc của k6: JSON cho Load, Stress và Spike, CSV cho Endurance.
