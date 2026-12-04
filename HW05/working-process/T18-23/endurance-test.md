harry@harry-ThinkPad-T14s-Gen-3:~/Documents/Course/software-testing/eshop-sut-for-HWork$ if node HW5/s
cripts/reset-pool-c.js; then
  k6 run --out csv=HW5/results/raw-logs/23120242_Endurance_20261130.csv HW5/test-plans/23120242_Endurance_20261130.js
  endurance_exit=$?
  echo "Endurance k6 exit code: $endurance_exit"
  node HW5/scripts/reset-pool-c.js
fi
Reset 30 admins and 5000 orders; deleted 0 Pool C products and 0 Endurance checkout orders.

         /\      Grafana   /‾‾/  
    /\  /  \     |\  __   /  /   
   /  \/    \    | |/ /  /   ‾‾\ 
  /          \   |   (  |  (‾)  |
 / __________ \  |_|\_\  \_____/ 


     execution: local
        script: HW5/test-plans/23120242_Endurance_20261130.js
        output: csv (HW5/results/raw-logs/23120242_Endurance_20261130.csv)

     scenarios: (100.00%) 1 scenario, 35 max VUs, 11m15s max duration (incl. graceful stop):
              * default: Up to 35 looping VUs for 10m45s over 4 stages (gracefulRampDown: 30s, gracefulStop: 30s)

HTTP requests: 32303. HTTP failure rate: 0.00%. Checks passed: 64606. Checks failed: 0.

running (10m48.2s), 00/35 VUs, 5329 complete and 0 interrupted iterations
default ✓ [======================================] 00/35 VUs  10m45s
Endurance k6 exit code: 0
Reset 30 admins and 5000 orders; deleted 5329 Pool C products and 329 Endurance checkout orders.


---

![CPU va RAM cua tien trinh backend ban dau](../../evidence/monitoring/Task1-EnduranceTest-bandau.png)
![CPU va RAM cua tien trinh backend o giua](../../evidence/monitoring/Task1-EnduranceTest-giua.png)
![CPU va RAM cua tien trinh backend ket thuc](../../evidence/monitoring/Task1-EnduranceTest-ketthuc.png)
![CPU va RAM cua tien trinh backend gan ket thuc](../../evidence/monitoring/Task1-EnduranceTest-ganketthuc.png)