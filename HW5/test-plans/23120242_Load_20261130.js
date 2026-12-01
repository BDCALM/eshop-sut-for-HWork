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

export const options = {
  stages: [
    { duration: '15s', target: 10 },
    { duration: '45s', target: 10 },
    { duration: '10s', target: 0 },
  ],
  thresholds: {
    http_req_duration: ['p(95)<500'],
    http_req_failed: ['rate<0.01'],
  },
};

function json(response) {
  try { return response.json(); } catch (_) { return null; }
}
function think() { sleep(Math.random() * 1 + 1.5); }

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
    if (exec.scenario.iterationInTest < orders.length) {
      const order = orders[exec.scenario.iterationInTest];
      orderUpdates.add(1);
      const update = http.put(`${baseUrl}/api/admin/orders/${order.order_id}/status`, JSON.stringify({ status: order.next_status }), {
        ...params, tags: { name: 'PUT /api/admin/orders/:id/status' },
      });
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
  const metrics = data.metrics;
  const value = (metric, key) => metrics[metric] && metrics[metric].values[key];
  const fmt = (n, digits = 2) => typeof n === 'number' ? n.toFixed(digits) : 'N/A';
  const count = name => fmt(value(name, 'count') || 0, 0);
  const checks = metrics.checks ? metrics.checks.values : {};
  const rows = [
    ['Iterations', count('iterations')],
    ['HTTP requests', count('http_reqs')],
    ['HTTP request rate', `${fmt(value('http_reqs', 'rate'))} req/s`],
    ['HTTP failures', `${fmt((value('http_req_failed', 'rate') || 0) * 100)}%`],
    ['HTTP duration avg', `${fmt(value('http_req_duration', 'avg'))} ms`],
    ['HTTP duration p(95)', `${fmt(value('http_req_duration', 'p(95)'))} ms`],
    ['Checks passed / failed', `${checks.passes || 0} / ${checks.fails || 0}`],
    ['Order updates attempted', count('pool_c_order_updates')],
    ['Order updates skipped (CSV exhausted)', count('pool_c_order_updates_skipped')],
  ];
  const summary = '\nPool C Load Test — Aggregate Summary\n' +
    rows.map(([label, result]) => `${label.padEnd(38)} ${result}`).join('\n') + '\n';
  return { stdout: summary, 'HW5/results/html-reports/23120242_Load_20261130_summary.txt': summary };
}
