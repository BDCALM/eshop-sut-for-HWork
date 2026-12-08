# API 1 Postman / Newman

Run only against an isolated, disposable EShop database. The suite registers two new users per iteration (76 accounts in a complete run), updates profiles, attempts role escalation and sends an SQL injection payload; it does not clean up these accounts. The backend startup seeds its database and clears in-memory state. Do not run against valuable data.

The seeded `test@eshop.com` account is logged in first; each case then uses a newly registered User A and B so failed role escalation cannot contaminate later cases. Each iteration performs baseline reads, one PUT, verification reads, and a fresh login. To run all 38 rows:

```bash
newman run HW06/postman/eshop-hw06.postman_collection.json \
  -e HW06/postman/eshop-local.postman_environment.json \
  -d HW06/postman/data/api1-fr04-ddt.json \
  --env-var 'expiredJwt=<validly-signed-expired-JWT>' \
  --reporters cli,json --reporter-json-export HW06/reports/newman-report.json
python3 HW06/scripts/parse_newman.py
```

Set `expiredJwt` to an actually expired JWT signed with the test server's JWT secret, generated locally for a disposable account. A missing token causes a test script error; a merely tampered signature does not verify expiration. Avoid committing or sharing real tokens and raw reports: Newman reports can include credentials, tokens and responses.

All cases remain pending human audit. NS cases record their response and apply only the invariants documented in the test matrix; they do not claim an unspecified exact status or schema. TC-027–030 require a separate controlled UI rendering check, and TC-031–032 require later review of database parameterization. TC-034's exact response schema requires specification review. Assumed HTTP status ranges and the `400` malformed JSON expectation need human confirmation. Non-JSON server errors are recorded as failures of the requested JSON response contract.
