# HW05 – Performance Testing Report

- **Student ID:** `23120242`
- **Full Name:** `Nguyễn Văn Bình Dương`
- **SUT:** EShop (`backend/` REST API on `http://localhost:3000`)
- **Tool:** K6
- **GitHub Repository:** `https://github.com/BDCALM/eshop-sut-for-HWork`
- **Demo Video (Unlisted YouTube):** `https://youtu.be/usUUr4DLP-c`

---

## 1. Environment & Hardware Specification

- **Hardware Screenshot:** `../evidence/hardware/`
- **Specs Table:**

| Component | Specification |
| --- | --- |
| Hostname | `harry-ThinkPad-T14s-Gen-3` |
| OS | Ubuntu 26.04 resolute (`x86_64 Linux 7.0.0-44-generic`) |
| CPU | 12th Gen Intel Core i7-1270P @ 16x 4.8GHz |
| RAM | 31,243 MiB (~32 GB) |
| Disk | 196 GB (Used: 38 GB / 21%) |
| Node.js | `v22.23.5` |
| JMeter / k6 | `k6 v2.3.0+dirty (go1.27.1, linux/amd64)` |

---

## 2. Scope & End-to-End Workflow Selection

| Endpoint Group | Selected Endpoints | Justification |
| --- | --- | --- |
| Auth-heavy | | |
| Read-heavy | | |
| Transactional | | |

- **CSV Data Files (`../test-plans/data/`):**
  - `users.csv`
  - `products.csv`
  - `orders.csv`

---

## 3. Task 1 — AI-Assisted Test Design & Execution

### 3.1 Scenario Parameters & Report Views

| Scenario | Test Plan Filename | Virtual Users (Threads) | Ramp-up | Duration / Loops | Think Time | Listener / Report View (Unique) |
| --- | --- | --- | --- | --- | --- | --- |
| Load | `<StudentID>_Load_<YYYYMMDD>.jmx` | | | | | |
| Stress | `<StudentID>_Stress_<YYYYMMDD>.jmx` | | | | | |
| Spike | `<StudentID>_Spike_<YYYYMMDD>.jmx` | | | | | |

### 3.2 Human Review & Fixes (AI-Generated Test Plans)

**Load order-update starvation.** The original 100-order pool was exhausted during an estimated 135–145 iterations. The profile provides approximately 575 VU-seconds and two sleeps average four seconds per iteration, so about 26–31% of those iterations could skip the order PUT. Actual counts depend on response times. The AI sized the pool without comparing it to the workload estimate. The reviewed plan uses 5,000 unique orders while preserving the profile.

**Stress and Spike transition race and exhaustion.** The original scripts reused each of 100 orders in three global iteration cycles. Concurrent iterations can reach the API out of sequence, producing 400 responses when an earlier transition has not completed or failed. Updates also stopped after iteration 300. The AI assumed iteration assignment implied request completion order and underestimated iteration volume. The reviewed scripts assign each iteration one distinct order with its own valid initial and next status. A guard records skipped updates if 5,000 orders are exhausted. Actual exhaustion must be assessed from run metrics.

**External runtime dependency.** The HTTPS PapaParse import made initialization dependent on the remote host. The AI used CDN boilerplate without accounting for offline execution. PapaParse 5.1.1 is now vendored locally and imported by each plan.

| Concern | AI-generated baseline | Human-reviewed version |
| --- | --- | --- |
| Load order pool | 100 pending orders | 5,000 single-use orders |
| Stress and Spike transitions | Three cycles over shared orders, followed by skips | Disjoint orders seeded in three valid states |
| CSV parser | Remote HTTPS import | Local pinned PapaParse module |

The 5,000 records divide into 1,667 pending, 1,667 confirmed and 1,666 shipping orders. Reset restores each original state. One-iteration smoke runs passed all 12 checks per plan against an isolated backend. Full-load capacity and the number of iterations remain to be measured.

### 3.3 Execution Results & Resource Monitoring

- **Account Lockout Reset Procedure (if triggered):**
- **Load Test:** Raw `.jtl` (`../results/raw-logs/`), HTML report (`../results/html-reports/`), Screenshot (`../evidence/monitoring/`)
- **Stress Test:** Raw `.jtl` (`../results/raw-logs/`), HTML report (`../results/html-reports/`), Screenshot (`../evidence/monitoring/`)
- **Spike Test:** Raw `.jtl` (`../results/raw-logs/`), HTML report (`../results/html-reports/`), Screenshot (`../evidence/monitoring/`)

### 3.4 Endurance / Soak Test Threshold

- **Test Duration:** 10–15 minutes
- **Maximum Stable RPS:**
- **Memory / CPU Ceiling:**
- **Observations:**

### 3.5 Issues & Bugs Logged

- Links and screenshots in `../evidence/issues/`.

---

## 4. Task 2 — AI Analysis & Misinterpretation Hunt

### 4.1 AI Raw Analysis Summary

### 4.2 Misinterpretation Hunt (Human Review vs Raw `.jtl`)

| # | AI Claim / Metric | Actual Value from Raw `.jtl` | Explanation of Error |
| --- | --- | --- | --- |
| 1 | | | |

### 4.3 Evaluation of AI Optimization Recommendations

| # | AI Recommendation | Classification (Feasible / Hallucinated) | Reasoning (Based on SUT Architecture) |
| --- | --- | --- | --- |
| 1 | | | |

---

## 5. Task 3 — Continuous Performance Testing Proposal (G9.6)

### 5.1 Architecture & Flowchart

```mermaid
flowchart TD
    A[Git Commit / PR] --> B{Relevant Backend/DB Change?}
    B -- No --> C[Skip Perf Test]
    B -- Yes --> D[Run Smoke / Load Perf Test]
    D --> E{p95 Regression > Threshold?}
    E -- Yes --> F[Flag PR & Notify]
    E -- No --> G[Pass & Archive Baseline]
```

### 5.2 Trade-offs (Cost, False Alarms, Environment Noise)

---

## 6. Agent Skill

- **Skill Location:** `HW5/skills/SKILLS.md`
- **Skill Demo Video (YouTube):** `https://youtu.be/bGb9Ek5z0MM`
