harry@harry-ThinkPad-T14s-Gen-3:~/Documents/Course/software-testing/eshop-sut-for-HWork$ K6_WEB_DASHBOARD=true K6_WEB_DASHBOARD_EXPORT=HW5/results/html-reports/23120242_Load_20261130_dashboard.html \
k6 run --out json=HW5/results/raw-logs/23120242_Load_20261130.json HW5/test-plans/23120242_Load_20261130.js
load_exit=$?
echo "Load k6 exit code: $load_exit"

         /\      Grafana   /‾‾/  
    /\  /  \     |\  __   /  /   
   /  \/    \    | |/ /  /   ‾‾\ 
  /          \   |   (  |  (‾)  |
 / __________ \  |_|\_\  \_____/ 


     execution: local
        script: HW5/test-plans/23120242_Load_20261130.js
 web dashboard: http://127.0.0.1:5665
        output: json (HW5/results/raw-logs/23120242_Load_20261130.json)

     scenarios: (100.00%) 1 scenario, 10 max VUs, 1m40s max duration (incl. graceful stop):
              * default: Up to 10 looping VUs for 1m10s over 3 stages (gracefulRampDown: 30s, gracefulStop: 30s)


Pool C Load Test — Aggregate Summary
Iterations                             149
HTTP requests                          894
HTTP request rate                      12.29 req/s
HTTP failures                          0.00%
HTTP duration avg                      10.51 ms
HTTP duration p(95)                    24.07 ms
Checks passed / failed                 1788 / 0
Order updates attempted                149
Order updates skipped (CSV exhausted)  0

running (1m12.7s), 00/10 VUs, 149 complete and 0 interrupted iterations
default ✓ [======================================] 00/10 VUs  1m10s
Load k6 exit code: 0

harry@harry-ThinkPad-T14s-Gen-3:~/Documents/Course/software-testing/eshop-sut-for-HWork$ node HW5/scripts/reset-pool-c.js || echo 'Reset after Load failed'
Reset 30 admins and 5000 orders; deleted 149 Pool C products.