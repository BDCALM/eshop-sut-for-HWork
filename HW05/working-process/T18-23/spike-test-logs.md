harry@harry-ThinkPad-T14s-Gen-3:~/Documents/Course/software-testing/eshop-sut-for-HWork$ k6 run --out json=HW5/results/raw-logs/23120242_Spike_20261130.json HW5/test-plans/23120242_Spike_20261130.js
spike_exit=$?
echo "Spike k6 exit code: $spike_exit"

         /\      Grafana   /‾‾/  
    /\  /  \     |\  __   /  /   
   /  \/    \    | |/ /  /   ‾‾\ 
  /          \   |   (  |  (‾)  |
 / __________ \  |_|\_\  \_____/ 


     execution: local
        script: HW5/test-plans/23120242_Spike_20261130.js
        output: json (HW5/results/raw-logs/23120242_Spike_20261130.json)

     scenarios: (100.00%) 1 scenario, 100 max VUs, 2m5s max duration (incl. graceful stop):
              * default: Up to 100 looping VUs for 1m35s over 7 stages (gracefulRampDown: 30s, gracefulStop: 30s)

# Pool C Spike Test — Per-Group Summary

Durations are individual HTTP request durations in milliseconds, aggregated across the whole run.
For recovery over time, run with `--out json=HW5/results/raw-logs/23120242_Spike_20261130.json`.
Status 0 denotes a transport failure; Investigate any 400 order responses.

| Endpoint group | Min | Avg | Median | p(90) | p(95) | Max |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| auth | 0.70 | 311.60 | 365.86 | 549.63 | 614.66 | 881.58 |
| read_dashboard | 0.53 | 323.79 | 377.96 | 573.45 | 626.84 | 889.97 |
| write_tx | 9.41 | 439.62 | 468.74 | 832.39 | 912.30 | 1244.63 |

## HTTP status distribution

| Endpoint group | Status | Requests |
| --- | --- | ---: |
| auth | 200 | 1604 |
| read_dashboard | 200 | 4812 |
| write_tx | 200 | 3208 |

running (1m35.8s), 000/100 VUs, 1604 complete and 0 interrupted iterations
default ✓ [======================================] 000/100 VUs  1m35s
Spike k6 exit code: 0

harry@harry-ThinkPad-T14s-Gen-3:~/Documents/Course/software-testing/eshop-sut-for-HWork$ node HW5/scripts/reset-pool-c.js || echo 'Reset before Endurance failed'
Reset 30 admins and 5000 orders; deleted 1604 Pool C products.