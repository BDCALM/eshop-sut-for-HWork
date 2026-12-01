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

Reset trước khi chạy để các đơn hàng bắt đầu ở trạng thái đã seed:

```bash
node HW5/scripts/reset-pool-c.js || echo 'Reset before Endurance failed'
```

Chạy workflow Load ở mức 10 VU trong 10 phút. `--vus` và `--duration` thay thế stages của plan cho lần chạy này. Mỗi vòng đăng nhập lại để lấy token mới. Plan Load chỉ PUT cho tối đa 5.000 đơn hàng duy nhất, vì vậy cần kiểm tra `Order updates skipped` trong summary khi phân tích hỗn hợp tải.

Load và Endurance dùng cùng `handleSummary`, nên lần Endurance sẽ ghi đè `23120242_Load_20261130_summary.txt`. Trước khi chạy Endurance, sao chép file summary của Load sang tên khác:

```bash
# Thực hiện trước lệnh k6 Endurance ở trên.
cp HW5/results/html-reports/23120242_Load_20261130_summary.txt HW5/results/html-reports/23120242_Load_20261130_summary_saved.txt
```

```bash
K6_WEB_DASHBOARD=true K6_WEB_DASHBOARD_EXPORT=HW5/results/html-reports/23120242_Endurance_20261130_dashboard.html \
k6 run --vus 10 --duration 10m --out json=HW5/results/raw-logs/23120242_Endurance_20261130.json HW5/test-plans/23120242_Load_20261130.js
endurance_exit=$?
echo "Endurance k6 exit code: $endurance_exit"
```

Ghi nhận RPS theo từng khoảng thời gian từ raw JSON và dashboard, tỷ lệ lỗi, p95, CPU và RAM của tiến trình backend trong suốt 10 phút. Chụp các thời điểm đầu, giữa và cuối. Chỉ kết luận mức RPS ổn định cao nhất trong các mức tải đã đo. Một lần 10 VU cho biết mức đạt được tại cấu hình đó, cần các lần chạy thêm ở mức VU khác để xác định ngưỡng cao nhất. Sau mỗi lần chạy, reset lại Pool C:

```bash
node HW5/scripts/reset-pool-c.js || echo 'Reset after Endurance failed'
```

Các file raw ở đây là JSON gốc của k6, không phải file `.jtl` do JMeter tạo. Giữ nguyên định dạng và kiểm tra yêu cầu nộp bài đối với track k6 trước khi nộp.
