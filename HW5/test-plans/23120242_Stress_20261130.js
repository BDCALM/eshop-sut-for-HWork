// From the project root, after resetting Pool C and starting the backend:
// K6_WEB_DASHBOARD=true K6_WEB_DASHBOARD_EXPORT=HW5/results/html-reports/23120242_Stress_20261130.html k6 run HW5/test-plans/23120242_Stress_20261130.js
// Iteration numbers do not synchronize concurrent requests. Earlier transitions
// can still be pending or fail when later cycles begin; inspect 400s accordingly.
import http from 'k6/http';
import { check, group, sleep } from 'k6';
import { SharedArray } from 'k6/data';
import exec from 'k6/execution';
import { Counter } from 'k6/metrics';
import Papa from 'https://jslib.k6.io/papaparse/5.1.1/index.js';

// Run from the project root after seeding/resetting Pool C. k6 resolves open()
// relative to this script; the summary output path is relative to the cwd.
const baseUrl = 'http://localhost:3000';
const loadCsv = (name, filename) => new SharedArray(name, () => {
  const parsed = Papa.parse(open(filename), { header: true, skipEmptyLines: true });
  if (parsed.errors.length || !parsed.data.length) {
    throw new Error(`Invalid or empty ${name} CSV: ${JSON.stringify(parsed.errors)}`);
  }
  return parsed.data;
});
const admins = loadCsv('admins', './data/admins.csv');
const products = loadCsv('products', './data/admin_products.csv');
const orders = loadCsv('orders', './data/admin_orders.csv');
const orderUpdates = new Counter('pool_c_order_updates');
const skippedOrders = new Counter('pool_c_order_updates_skipped');
const invalidTransitions = new Counter('pool_c_order_update_http_400');

export const options = {
  stages: [
    { duration: '20s', target: 15 },
    { duration: '30s', target: 30 },
    { duration: '30s', target: 60 },
    { duration: '30s', target: 90 },
    { duration: '20s', target: 90 },
    { duration: '10s', target: 0 },
  ],
  thresholds: {
    http_req_duration: ['p(95)<1500'],
    http_req_failed: ['rate<0.05'],
  },
};

function json(response) {
  try { return response.json(); } catch (_) { return null; }
}
function think() { sleep(Math.random() * 0.5 + 0.5); }

export default function () {
  const admin = admins[(__VU - 1) % admins.length];
  let token = null;
  group('1 - Authentication', () => {
    const response = http.post(`${baseUrl}/api/login`, JSON.stringify({ email: admin.email, password: admin.password }), {
      headers: { 'Content-Type': 'application/json' },
      tags: { name: 'POST /api/login' },
    });
    const body = json(response);
    const valid = check(response, {
      'login returns 200': r => r.status === 200,
      'login returns token and admin role': () => !!(body && typeof body.token === 'string' && body.token.length && body.user && body.user.role === 'admin'),
    });
    if (valid) token = body.token;
  });
  // Do not create misleading downstream errors when authentication fails.
  if (!token) return;
  const params = { headers: { Authorization: `Bearer ${token}`, 'Content-Type': 'application/json' } };
  think();
  group('2 - Read operations', () => {
    for (const endpoint of ['/api/admin/users', '/api/products', '/api/admin/orders']) {
      const response = http.get(`${baseUrl}${endpoint}`, { ...params, tags: { name: `GET ${endpoint}` } });
      const body = json(response);
      check(response, {
        [`GET ${endpoint} returns 200`]: r => r.status === 200,
        [`GET ${endpoint} returns an array`]: () => Array.isArray(body),
      });
    }
  });
  think();
  group('3 - Transactional operations', () => {
    const product = products[exec.scenario.iterationInTest % products.length];
    const response = http.post(`${baseUrl}/api/products`, JSON.stringify({
      name: `${product.name}_${__VU}_${__ITER}`,
      price: Number(product.price), description: product.description,
      imageUrl: product.imageUrl, category_id: Number(product.category_id),
    }), { ...params, tags: { name: 'POST /api/products' } });
    const body = json(response);
    check(response, {
      'product creation returns 200': r => r.status === 200,
      'product creation returns id and message': () => !!(body && body.id && body.message),
    });
    const iter = exec.scenario.iterationInTest;
    const orderIdx = iter % orders.length;
    const cycle = Math.floor(iter / orders.length);
    const targetStatus = cycle === 0 ? 'confirmed' : (cycle === 1 ? 'shipping' : (cycle === 2 ? 'delivered' : null));
    if (targetStatus !== null) {
      const order = orders[orderIdx];
      orderUpdates.add(1);
      const update = http.put(`${baseUrl}/api/admin/orders/${order.order_id}/status`, JSON.stringify({ status: targetStatus }), {
        ...params, tags: { name: 'PUT /api/admin/orders/:id/status' },
      });
      if (update.status === 400) invalidTransitions.add(1);
      const result = json(update);
      check(update, {
        'order update returns 200': r => r.status === 200,
        'order update returns message': () => !!(result && result.message),
      });
    } else {
      skippedOrders.add(1);
    }
  });
}

export function handleSummary(data) {
  // Include all built-in and custom metrics, checks, groups and threshold results.
  return {
    stdout: `\nPool C Stress Test: ${data.metrics.iterations ? data.metrics.iterations.values.count : 0} iterations; see JSON summary for metrics and thresholds.\n`,
    'HW5/results/html-reports/23120242_Stress_20261130_summary.json': JSON.stringify(data, null, 2) + '\n',
  };
}
