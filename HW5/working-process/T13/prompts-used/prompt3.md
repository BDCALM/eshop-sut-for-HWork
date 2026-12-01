
Follow `eshop-sut-for-HWork/AGENTS.md` and `eshop-sut-for-HWork/HW5/skills/SKILLS.md` strictly. We are executing Task T13 (Step 3 of 4: Spike Test Plan Design).

Design and implement the **Spike Test** k6 script at `HW5/test-plans/23120242_Spike_20261130.js` using the same Pool C Admin E2E workflow and the 3 CSV files in `HW5/test-plans/data/`.

### Specific Spike Test Requirements:
1. **Sudden Traffic Surge & Recovery Stages:**
   - Stage 1: 15s baseline at `5 VUs` (normal quiet period)
   - Stage 2: 10s sudden surge from `5 VUs` to **`100 VUs`** (simulating emergency admin bulk operations during a flash-sale incident)
   - Stage 3: 30s sustained spike at `100 VUs`
   - Stage 4: 15s rapid drop back to `5 VUs`
   - Stage 5: 20s recovery observation at `5 VUs`, then 5s ramp-down to `0 VUs` (total 95s).
   - Set aggressive burst think-time: `0.2s–0.5s` (`sleep(Math.random() * 0.3 + 0.2)`).
2. **State-Safe Order & Product Handling:**
   - Reuse the 3-cycle valid state transition logic (`pending -> confirmed -> shipping -> delivered` for the first 300 iterations) from the Stress script so `PUT /api/admin/orders/:id/status` never triggers false `400` state errors.
   - Track custom k6 `Trend` and `Counter` metrics per endpoint group (`auth_duration`, `read_dashboard_duration`, `write_tx_duration`, `failed_requests_by_status`) to observe spike degradation and post-spike recovery.
3. **Spike Thresholds & Distinct Report View #3 (Detailed Per-Group & Status-Code Trace Report):**
   - Set thresholds: `http_req_duration: ['p(95)<2000']`, `http_req_failed: ['rate<0.10']`.
   - Implement `handleSummary(data)` to generate a detailed Markdown + HTML trace summary report at `HW5/results/html-reports/23120242_Spike_20261130_detail.html` breaking down `min`, `avg`, `med`, `p(90)`, `p(95)`, `max`, and HTTP status distribution per endpoint group (distinct from the Load text summary and Stress JSON/Dashboard report).

Complete the Spike test script, log the prompt, and commit this step.