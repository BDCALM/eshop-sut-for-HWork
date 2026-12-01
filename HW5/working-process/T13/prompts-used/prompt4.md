
Follow `eshop-sut-for-HWork/AGENTS.md` and `eshop-sut-for-HWork/HW5/skills/SKILLS.md` strictly. We are executing Task T13 (Step 4 of 4: Dry-Run Verification & Parameter Justification Documentation).

1. **Dry-Run Verification:**
   - Verify that `backend/server.js` is running on `http://localhost:3000` (start it temporarily if not running, or verify via curl).
   - Run a 1-VU, 1-iteration syntax and functional smoke check (`k6 run --vus 1 --iterations 1 ...`) on each of the three test plans (`23120242_Load_20261130.js`, `23120242_Stress_20261130.js`, `23120242_Spike_20261130.js`) to confirm zero JS syntax errors, valid CSV parsing, and 100% check pass rate.
   - Run `node HW5/scripts/reset-pool-c.js` afterward so the SQLite database is restored to its clean initial seeded state.
2. **Document Parameter Justification:**
   - Create `HW5/docs/test-plan-design.md` documenting:
     - How Workflow 4 maps to the 3 required endpoint groups (Auth-heavy, Read-heavy, Transactional).
     - The full comparison table and engineering rationale behind the chosen `VUs`, `stages` (ramp-up/hold/recovery), `think-time`, `thresholds`, CSV parameterization, and the 3 distinct report views across Load, Stress, and Spike.

Log this prompt and commit the verification and documentation step.