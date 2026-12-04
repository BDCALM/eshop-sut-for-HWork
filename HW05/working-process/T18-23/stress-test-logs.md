harry@harry-ThinkPad-T14s-Gen-3:~/Documents/Course/software-testing/eshop-sut-for-HWork$ K6_WEB_DASHBOARD=true K6_WEB_DASHBOARD_EXPORT=HW5/results/html-reports/23120242_Stress_20261130_dashboard.html \
k6 run --out json=HW5/results/raw-logs/23120242_Stress_20261130.json HW5/test-plans/23120242_Stress_20261130.js
stress_exit=$?
echo "Stress k6 exit code: $stress_exit"

         /\      Grafana   /‾‾/  
    /\  /  \     |\  __   /  /   
   /  \/    \    | |/ /  /   ‾‾\ 
  /          \   |   (  |  (‾)  |
 / __________ \  |_|\_\  \_____/ 


     execution: local
        script: HW5/test-plans/23120242_Stress_20261130.js
 web dashboard: http://127.0.0.1:5665
        output: json (HW5/results/raw-logs/23120242_Stress_20261130.json)

     scenarios: (100.00%) 1 scenario, 90 max VUs, 2m50s max duration (incl. graceful stop):
              * default: Up to 90 looping VUs for 2m20s over 6 stages (gracefulRampDown: 30s, gracefulStop: 30s)


Pool C Stress Test: 2083 iterations; see JSON summary for metrics and thresholds.

running (2m21.3s), 00/90 VUs, 2083 complete and 0 interrupted iterations
default ✓ [======================================] 00/90 VUs  2m20s
Stress k6 exit code: 0


harry@harry-ThinkPad-T14s-Gen-3:~/Documents/Course/software-testing/eshop-sut-for-HWork$ node HW5/scripts/reset-pool-c.js || echo 'Reset after Stress failed'
Reset 30 admins and 5000 orders; deleted 2083 Pool C products.