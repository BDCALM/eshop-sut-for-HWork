// Run from project root after seeding/resetting Pool C and starting the backend.
// Concurrent order cycles can overlap; 400 responses need investigation.
import http from 'k6/http';
import { check, group, sleep } from 'k6';
import { SharedArray } from 'k6/data';
import exec from 'k6/execution';
import { Counter, Trend } from 'k6/metrics';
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
const groupNames = ['auth', 'read_dashboard', 'write_tx'];
const durations = {
  auth: new Trend('auth_duration', true),
  read_dashboard: new Trend('read_dashboard_duration', true),
  write_tx: new Trend('write_tx_duration', true),
};
const failedRequests = new Counter('failed_requests_by_status');
// Separate counters retain exact status/group distributions in handleSummary.
// k6 creates metric definitions in init context; only observed counters emit samples.
const statusCounters = {};
for (const name of groupNames) {
  statusCounters[name] = {};
  for (let code = 100; code <= 599; code++) {
    statusCounters[name][code] = new Counter(`spike_${name}_status_${code}`);
  }
  statusCounters[name][0] = new Counter(`spike_${name}_status_0`);
  statusCounters[name].other = new Counter(`spike_${name}_status_other`);
}
function record(name, response) {
  const status = response.status || 0;
  durations[name].add(response.timings.duration);
  (statusCounters[name][status] || statusCounters[name].other).add(1);
  // Mirrors k6's default expected-response rule: only 2xx and 3xx succeed.
  if (status < 200 || status >= 400) failedRequests.add(1, { endpoint_group: name, status: String(status) });
}


export const options = {
  stages: [
    { duration: '0s', target: 5 },
    { duration: '15s', target: 5 },
    { duration: '10s', target: 100 },
    { duration: '30s', target: 100 },
    { duration: '15s', target: 5 },
    { duration: '20s', target: 5 },
    { duration: '5s', target: 0 },
  ],
  summaryTrendStats: ['min', 'avg', 'med', 'p(90)', 'p(95)', 'max'],
  thresholds: {
    http_req_duration: ['p(95)<2000'],
    http_req_failed: ['rate<0.10'],
  },
};

function json(response) {
  try { return response.json(); } catch (_) { return null; }
}
function think() { sleep(Math.random() * 0.3 + 0.2); }

export default function () {
  const admin = admins[(__VU - 1) % admins.length];
  let token = null;
  group('1 - Authentication', () => {
    const response = http.post(`${baseUrl}/api/login`, JSON.stringify({ email: admin.email, password: admin.password }), {
      headers: { 'Content-Type': 'application/json' },
      tags: { name: 'POST /api/login' },
    });
    record('auth', response);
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
      record('read_dashboard', response);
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
    record('write_tx', response);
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
      record('write_tx', update);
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

// Aggregated request timings are not a time series; use --out json for
// timestamped samples when comparing spike and recovery windows.
export function handleSummary(data) {
  const columns = ['min', 'avg', 'med', 'p(90)', 'p(95)', 'max'];
  const metrics = data.metrics;
  const fmt = value => typeof value === 'number' ? value.toFixed(2) : 'N/A';
  const lines = [
    '# Pool C Spike Test — Per-Group Summary', '',
    'Durations are individual HTTP request durations in milliseconds, aggregated across the whole run.',
    'For recovery over time, run with `--out json=HW5/results/raw-logs/23120242_Spike_20261130.json`.',
    'Status 0 denotes a transport failure; 400 order responses may reflect overlapping or failed earlier transitions.', '',
    '| Endpoint group | Min | Avg | Median | p(90) | p(95) | Max |',
    '| --- | ---: | ---: | ---: | ---: | ---: | ---: |',
  ];
  for (const name of groupNames) {
    const metric = metrics[`${name}_duration`];
    const values = metric ? metric.values : {};
    lines.push(`| ${name} | ${columns.map(key => fmt(values[key])).join(' | ')} |`);
  }
  lines.push('', '## HTTP status distribution', '', '| Endpoint group | Status | Requests |', '| --- | --- | ---: |');
  for (const name of groupNames) {
    const prefix = `spike_${name}_status_`;
    const entries = Object.keys(metrics).filter(key => key.startsWith(prefix)).sort();
    if (!entries.length) lines.push(`| ${name} | No requests | 0 |`);
    for (const key of entries) lines.push(`| ${name} | ${key.slice(prefix.length)} | ${metrics[key].values.count} |`);
  }
  const markdown = lines.join('\n') + '\n';
  // HTML tables and Markdown are generated from the same fixed, numeric data.
  const escape = value => String(value).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
  const html = `<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Pool C Spike Test</title><style>body{font:16px system-ui;max-width:960px;margin:2rem auto;padding:0 1rem}table{border-collapse:collapse;width:100%}td,th{border:1px solid #ccc;padding:.45rem;text-align:left}pre{white-space:pre-wrap}</style></head><body><h1>Pool C Spike Test — Per-Group Summary</h1><p>Durations are individual HTTP request durations in milliseconds, aggregated across the whole run. Use raw JSON output for time-based recovery analysis. Status 0 denotes a transport failure; order 400s can reflect overlapping or failed earlier transitions.</p>` +
    `<h2>Request duration (ms)</h2><table><thead><tr><th>Endpoint group</th>${columns.map(x => `<th>${escape(x)}</th>`).join('')}</tr></thead><tbody>` +
    groupNames.map(name => { const values = metrics[`${name}_duration`] ? metrics[`${name}_duration`].values : {}; return `<tr><td>${escape(name)}</td>${columns.map(key => `<td>${fmt(values[key])}</td>`).join('')}</tr>`; }).join('') +
    `</tbody></table><h2>HTTP status distribution</h2><table><thead><tr><th>Endpoint group</th><th>Status</th><th>Requests</th></tr></thead><tbody>` +
    groupNames.map(name => { const prefix = `spike_${name}_status_`; const entries = Object.keys(metrics).filter(key => key.startsWith(prefix)).sort(); return entries.length ? entries.map(key => `<tr><td>${escape(name)}</td><td>${escape(key.slice(prefix.length))}</td><td>${metrics[key].values.count}</td></tr>`).join('') : `<tr><td>${escape(name)}</td><td>No requests</td><td>0</td></tr>`; }).join('') +
    '</tbody></table></body></html>\n';
  return {
    stdout: markdown,
    'HW5/results/html-reports/23120242_Spike_20261130_detail.md': markdown,
    'HW5/results/html-reports/23120242_Spike_20261130_detail.html': html,
  };
}
