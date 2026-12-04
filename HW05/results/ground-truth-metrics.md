# k6 ground-truth metrics

Counts sum `http_reqs` values. HTTP failures sum `http_req_failed` values.
Latency is in milliseconds. Quantiles use linear interpolation on sorted raw samples.
RPS divides request count by the first-to-last HTTP request timestamp span for the run.
CSV timestamps have one-second resolution. k6 summaries can use a different duration denominator.

## 23120242_Load_20261130

Request span: **72.713 s**. Peak 10-second bucket: **153 requests**.

| Endpoint | Requests | RPS | Min | Avg | Med | p90 | p95 | Max | HTTP failures | Status counts |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| GET /api/admin/orders | 149 | 2.049 | 10.589 | 19.589 | 19.354 | 25.399 | 26.442 | 37.577 | 0 (0.00%) | 200: 149 |
| GET /api/admin/users | 149 | 2.049 | 1.121 | 3.085 | 2.447 | 3.349 | 8.343 | 22.303 | 0 (0.00%) | 200: 149 |
| GET /api/products | 149 | 2.049 | 0.454 | 2.130 | 1.797 | 2.565 | 2.948 | 21.934 | 0 (0.00%) | 200: 149 |
| POST /api/login | 149 | 2.049 | 0.889 | 3.301 | 2.182 | 4.337 | 13.325 | 22.390 | 0 (0.00%) | 200: 149 |
| POST /api/products | 149 | 2.049 | 11.892 | 19.777 | 20.650 | 22.504 | 25.005 | 42.301 | 0 (0.00%) | 200: 149 |
| PUT /api/admin/orders/:id/status | 149 | 2.049 | 10.413 | 15.194 | 13.234 | 23.121 | 25.153 | 43.285 | 0 (0.00%) | 200: 149 |
| All requests | 894 | 12.295 | 0.454 | 10.513 | 11.630 | 21.805 | 24.067 | 43.285 | 0 (0.00%) | 200: 894 |

## 23120242_Stress_20261130

Request span: **141.315 s**. Peak 10-second bucket: **1443 requests**.

| Endpoint | Requests | RPS | Min | Avg | Med | p90 | p95 | Max | HTTP failures | Status counts |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| GET /api/admin/orders | 2083 | 14.740 | 9.654 | 298.573 | 139.759 | 768.109 | 876.568 | 1423.482 | 0 (0.00%) | 200: 2083 |
| GET /api/admin/users | 2083 | 14.740 | 0.490 | 248.768 | 109.784 | 666.976 | 768.478 | 1258.388 | 0 (0.00%) | 200: 2083 |
| GET /api/products | 2083 | 14.740 | 0.529 | 256.693 | 114.427 | 696.942 | 805.796 | 1372.615 | 0 (0.00%) | 200: 2083 |
| POST /api/login | 2083 | 14.740 | 0.650 | 240.423 | 98.857 | 603.326 | 723.424 | 1244.497 | 0 (0.00%) | 200: 2083 |
| POST /api/products | 2083 | 14.740 | 9.927 | 285.552 | 130.115 | 732.263 | 853.670 | 1397.705 | 0 (0.00%) | 200: 2083 |
| PUT /api/admin/orders/:id/status | 2083 | 14.740 | 10.042 | 411.183 | 205.031 | 1070.923 | 1225.508 | 2176.467 | 0 (0.00%) | 200: 2083 |
| All requests | 12498 | 88.441 | 0.490 | 290.199 | 130.523 | 756.183 | 907.340 | 2176.467 | 0 (0.00%) | 200: 12498 |

## 23120242_Spike_20261130

Request span: **95.765 s**. Peak 10-second bucket: **1629 requests**.

| Endpoint | Requests | RPS | Min | Avg | Med | p90 | p95 | Max | HTTP failures | Status counts |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| GET /api/admin/orders | 1604 | 16.749 | 10.020 | 336.483 | 388.036 | 588.442 | 656.686 | 880.303 | 0 (0.00%) | 200: 1604 |
| GET /api/admin/users | 1604 | 16.749 | 0.799 | 321.761 | 372.094 | 567.062 | 632.521 | 889.974 | 0 (0.00%) | 200: 1604 |
| GET /api/products | 1604 | 16.749 | 0.527 | 313.133 | 374.801 | 559.835 | 606.221 | 801.176 | 0 (0.00%) | 200: 1604 |
| POST /api/login | 1604 | 16.749 | 0.703 | 311.603 | 365.863 | 549.630 | 614.662 | 881.580 | 0 (0.00%) | 200: 1604 |
| POST /api/products | 1604 | 16.749 | 10.342 | 346.948 | 402.499 | 608.843 | 673.882 | 939.359 | 0 (0.00%) | 200: 1604 |
| PUT /api/admin/orders/:id/status | 1604 | 16.749 | 9.415 | 532.292 | 647.507 | 912.041 | 1019.503 | 1244.629 | 0 (0.00%) | 200: 1604 |
| All requests | 9624 | 100.496 | 0.527 | 360.370 | 393.404 | 684.731 | 788.184 | 1244.629 | 0 (0.00%) | 200: 9624 |

## 23120242_Endurance_20261130

Request span: **648.000 s**. Peak 10-second bucket: **594 requests**.

| Endpoint | Requests | RPS | Min | Avg | Med | p90 | p95 | Max | HTTP failures | Status counts |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| GET /api/admin/orders | 5329 | 8.224 | 9.866 | 19.613 | 17.335 | 30.554 | 36.169 | 75.680 | 0 (0.00%) | 200: 5329 |
| GET /api/admin/users | 5329 | 8.224 | 0.546 | 6.407 | 2.803 | 16.889 | 22.422 | 67.340 | 0 (0.00%) | 200: 5329 |
| GET /api/products | 5329 | 8.224 | 0.473 | 15.097 | 13.718 | 26.815 | 32.701 | 96.817 | 0 (0.00%) | 200: 5329 |
| GET /api/users/me | 5294 | 8.170 | 0.427 | 8.179 | 2.114 | 22.286 | 28.212 | 89.516 | 0 (0.00%) | 200: 5294 |
| POST /api/checkout | 329 | 0.508 | 9.792 | 21.595 | 17.198 | 38.033 | 48.018 | 77.170 | 0 (0.00%) | 200: 329 |
| POST /api/login | 35 | 0.054 | 0.914 | 3.704 | 2.465 | 7.381 | 13.012 | 23.831 | 0 (0.00%) | 200: 35 |
| POST /api/products | 5329 | 8.224 | 9.742 | 18.111 | 15.586 | 27.347 | 32.034 | 89.564 | 0 (0.00%) | 200: 5329 |
| PUT /api/admin/orders/:id/status | 5329 | 8.224 | 9.575 | 21.051 | 15.074 | 36.318 | 44.829 | 110.300 | 0 (0.00%) | 200: 5329 |
| All requests | 32303 | 49.850 | 0.427 | 14.808 | 13.208 | 28.281 | 34.486 | 110.300 | 0 (0.00%) | 200: 32303 |

Trace sample: **150 points**, including **0 non-200 points**. Error points are prioritized and the remaining slots draw from each run's busiest 10-second bucket. Point counts differ from request counts. CSV rows are represented as Point records with their original timestamp string.
