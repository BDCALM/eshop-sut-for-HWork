# HW05 — EShop Performance Testing

**Student:** Nguyễn Văn Bình Dương (23120242)

**Scope:** Workflow 4 — Web Admin, Pool C

**Tool:** Grafana k6

**Repository:** [BDCALM/eshop-sut-for-HWork](https://github.com/BDCALM/eshop-sut-for-HWork)

**Main demo:** [YouTube](https://youtu.be/usUUr4DLP-c)

**Agent Skill demo:** [YouTube](https://youtu.be/bGb9Ek5z0MM)

## Section 15 self-assessment

Proposed self-assessment: **93/100**, subject to student review. This score reflects the available evidence and does not certify submission compliance while the PDF, raw-format and video checks remain open.

| No. | Criterion | Maximum | Self-assessed | Evidence |
| --- | --- | ---: | ---: | --- |
| 1 | Task 1 — Load testing | 30 | 28 | Load plan, native raw log, aggregate report and screenshot. |
| 2 | Task 1 — Stress testing | 20 | 18 | Stress plan, native raw log, dashboard and screenshot. |
| 3 | Task 1 — Spike testing | 20 | 18 | Spike plan, native raw log, detailed report and spike/recovery screenshots. |
| 4 | Task 2 — AI analysis and misinterpretation hunt | 10 | 10 | Reproducible metrics, endpoint gates and six feasibility classifications. |
| 5 | Task 3 — Continuous Performance Testing | 10 | 10 | Three-tier proposal, SLOs, flowchart and trade-off analysis. |
| 6 | Agent Skills | 10 | 9 | Reusable [skill instructions](skills/SKILLS.md) and demo link. Playback remains to be verified. |
| | **Total** | **100** | **93** | |

## Results

| Profile | Peak VUs | Requests | RPS | p95 (ms) | HTTP failures | Original log | Report view |
| --- | ---: | ---: | ---: | ---: | ---: | --- | --- |
| Load | 10 | 894 | 12.295 | 24.067 | 0 | [NDJSON](results/raw-logs/23120242_Load_20261130.json) | [Aggregate table](results/html-reports/23120242_Load_20261130_summary.txt) and [HTML](results/html-reports/23120242_Load_20261130_dashboard.html) |
| Stress | 90 | 12,498 | 88.441 | 907.340 | 0 | [NDJSON](results/raw-logs/23120242_Stress_20261130.json) | [Time-series dashboard](results/html-reports/23120242_Stress_20261130_dashboard.html) |
| Spike | 100 | 9,624 | 100.496 | 788.184 | 0 | [NDJSON](results/raw-logs/23120242_Spike_20261130.json) | [Per-group HTML](results/html-reports/23120242_Spike_20261130_detail.html) |
| Endurance | 35 | 32,303 | 49.850 | 34.486 | 0 | [CSV](results/raw-logs/23120242_Endurance_20261130.csv) | [Per-minute HTML](results/html-reports/23120242_Endurance_20261130_report.html) |

Whole-run RPS uses the first-to-last request timestamp span. The 35-VU Endurance hold sustained **50.83–55.15 RPS per minute for 10 minutes** at **28.41–45.43 ms p95**. The largest sampled Node.js resource readings were **1.8% CPU** and **169.86 MB memory**. The test establishes the observed sustained load at 35 VUs. The actual saturation point and resource ceiling remain unmeasured.

- **Authentication (FR-02, FR-12):** login and Endurance session checks.
- **Read-heavy (FR-13, FR-15, FR-18 and supporting FR-19):** orders dashboard, product catalog and user overview.
- **Transactional (FR-15, FR-18):** product creation and order status changes. Endurance also uses checkout fallback.

**Findings:** one source-confirmed error-handling defect on the order status PUT and one measured performance issue on the same route, which reached 1,225.508 ms p95 during Stress. All requests in the four submitted runs returned HTTP 200. The number of externally filed issues is unverified.

See the [main report](docs/report.md), [AI audit and critique](docs/ai-audit-report.md), [ground-truth metrics](results/ground-truth-metrics.md), [monitoring screenshots](evidence/monitoring/), and [submission cross-check](working-process/submission-check.md). The submission uses the full native k6 NDJSON and CSV exports. The assignment permits k6 and lists JMeter `.jtl` in its upload checklist, so confirm the accepted raw format with the course staff.
