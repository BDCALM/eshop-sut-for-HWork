

```text
File structure  

HW5/
├── README.md                        # Bảng tự chấm điểm + tóm tắt số liệu + các link YouTube
├── docs/
│   ├── report.md                    # Báo cáo chính (Task 1, 2, 3)
│   ├── report.pdf                   # Bản xuất PDF của báo cáo chính
│   ├── ai-audit-report.md           # AI Critique (200-300 từ) + AI Audit Log
│   ├── ai-audit-report.pdf          # Bản xuất PDF của AI Audit Report
│   └── git-commit-log.txt           # Xuất bằng `git log --stat > docs/git-commit-log.txt` trước khi nộp
├── test-plans/
│   ├── data/                        # Các file CSV (users.csv, products.csv, orders.csv...)
│   ├── <StudentID>_Load_<YYYYMMDD>.jmx
│   ├── <StudentID>_Stress_<YYYYMMDD>.jmx
│   └── <StudentID>_Spike_<YYYYMMDD>.jmx
├── results/
│   ├── raw-logs/                    # 3 file .jtl thô (Load, Stress, Spike)
│   └── html-reports/                # 3 thư mục HTML report tương ứng
├── evidence/
│   ├── hardware/                    # Ảnh screenfetch / dxdiag (khớp hostname)
│   ├── monitoring/                  # Ảnh tool test + htop cùng khung hình cho từng kịch bản
│   └── issues/                      # Ảnh chụp màn hình GitHub Issues (nếu có)
├── skills/                          # Thư mục lưu Agent Skill tự xây dựng
└── working-process
    ├── prompt-log.md                # Nơi lưu prompt thuần và lịch sử prompt 

```