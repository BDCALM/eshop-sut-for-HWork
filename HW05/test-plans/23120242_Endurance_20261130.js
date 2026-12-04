// Run from the project root after resetting Pool C.
// k6 run --out csv=HW5/results/raw-logs/23120242_Endurance_20261130.csv HW5/test-plans/23120242_Endurance_20261130.js
import http from 'k6/http';
import { check, group, sleep } from 'k6';
import { SharedArray } from 'k6/data';
import exec from 'k6/execution';
import { Counter, Rate, Trend } from 'k6/metrics';
import Papa from './lib/papaparse.js';

const baseUrl = 'http://localhost:3000';
const reportPath = 'HW5/results/html-reports/23120242_Endurance_20261130_report';
const warmupMs = 30000;
const minuteMs = 60000;

function loadCsv(name, filename) {
  return new SharedArray(name, () => {
    const parsed = Papa.parse(open(filename), { header: true, skipEmptyLines: true });
    if (!parsed.data.length || parsed.errors.length) {
      throw new Error(`Invalid or empty CSV: ${filename}`);
    }
    return parsed.data;
  });
}

const admins = loadCsv('admins', './data/admins.csv');
const products = loadCsv('products', './data/admin_products.csv');
const orders = loadCsv('orders', './data/admin_orders.csv');

const windows = Array.from({ length: 10 }, (_, index) => {
  const name = `minute_${index + 1}`;
  return {
    name,
    requests: new Counter(name),
    latency: new Trend(`${name}_duration`, true),
    failures: new Rate(`${name}_failed`),
  };
});
const groupTrends = {
  auth: new Trend('endurance_auth_duration', true),
  read: new Trend('endurance_read_duration', true),
  write: new Trend('endurance_write_duration', true),
};
let cachedToken = null;

export const options = {
  stages: [
    { duration: '0s', target: 0 },
    { duration: '30s', target: 35 },
    { duration: '10m', target: 35 },
    { duration: '15s', target: 0 },
  ],
  summaryTrendStats: ['avg', 'p(95)'],
  thresholds: {
    http_req_duration: ['p(95)<800'],
    http_req_failed: ['rate<0.01'],
  },
};

function request(kind, method, path, payload = null, name = `${method} ${path}`) {
  const startMs = exec.instance.currentTestRunDuration;
  const headers = { 'Content-Type': 'application/json' };
  if (cachedToken) headers.Authorization = `Bearer ${cachedToken}`;
  const response = http.request(method, baseUrl + path, payload === null ? null : JSON.stringify(payload), {
    headers, tags: { name },
  });
  groupTrends[kind].add(response.timings.duration);
  const window = windows[Math.floor((startMs - warmupMs) / minuteMs)];
  if (window) {
    window.requests.add(1);
    window.latency.add(response.timings.duration);
    window.failures.add(response.status < 200 || response.status >= 400);
  }
  if (response.status === 401 || response.status === 403) cachedToken = null;
  return response;
}

function json(response) {
  try { return response.json(); } catch (_) { return null; }
}

function think() {
  sleep(Math.random() * 1 + 1.5);
}

export default function () {
  const admin = admins[(__VU - 1) % admins.length];
  const authenticated = group('1 - Authentication', () => {
    if (cachedToken) {
      const response = request('auth', 'GET', '/api/users/me');
      const body = json(response);
      return check(response, {
        'session returns 200': r => r.status === 200,
        'session matches assigned admin': () => body?.role === 'admin' && body.email === admin.email,
      });
    }

    const response = request('auth', 'POST', '/api/login', { email: admin.email, password: admin.password });
    const body = json(response);
    const valid = check(response, {
      'login returns 200': r => r.status === 200,
      'login returns token and admin role': () => body?.user?.role === 'admin' &&
        typeof body.token === 'string' && body.token.length > 0,
    });
    if (valid) cachedToken = body.token;
    return valid;
  });
  if (!authenticated) {
    sleep(2);
    return;
  }

  think();
  group('2 - Read operations', () => {
    for (const endpoint of ['/api/admin/users', '/api/products', '/api/admin/orders']) {
      if (!cachedToken) return;
      const response = request('read', 'GET', endpoint);
      check(response, {
        [`GET ${endpoint} returns 200`]: r => r.status === 200,
        [`GET ${endpoint} returns an array`]: r => Array.isArray(json(r)),
      });
    }
  });
  if (!cachedToken) return;

  think();
  group('3 - Transactional operations', () => {
    const iteration = exec.scenario.iterationInTest;
    const product = products[iteration % products.length];
    const response = request('write', 'POST', '/api/products', {
      ...product, name: `${product.name}_endurance_${__VU}_${__ITER}`,
      price: Number(product.price), category_id: Number(product.category_id),
    });
    check(response, {
      'product creation returns 200': r => r.status === 200,
      'product creation returns id': r => Number.isInteger(json(r)?.id),
    });
    if (!cachedToken) return;

    let order = orders[iteration];
    if (!order) {
      const checkout = request('write', 'POST', '/api/checkout', {
        total_amount: 150000, shipping_address: 'Endurance Test Addr',
      });
      const orderId = json(checkout)?.orderId;
      const created = check(checkout, {
        'fallback checkout returns 200': r => r.status === 200,
        'fallback checkout returns orderId': () => Number.isInteger(orderId) && orderId > 0,
      });
      if (!created) return;
      order = { order_id: orderId, next_status: 'confirmed' };
    }
    const update = request('write', 'PUT', `/api/admin/orders/${order.order_id}/status`, {
      status: order.next_status,
    }, 'PUT /api/admin/orders/:id/status');
    check(update, {
      'order update returns 200': r => r.status === 200,
      'order update returns success message': r => json(r)?.message === 'Order status updated',
    });
  });
}

export function handleSummary(data) {
  const value = (name, stat) => data.metrics[name]?.values[stat];
  const format = number => Number.isFinite(number) ? number.toFixed(2) : 'N/A';
  const percent = number => number === undefined ? 'N/A' : `${format(number * 100)}%`;
  const minutes = windows.map(({ name }, index) => {
    const elapsed = data.state.testRunDurationMs - warmupMs - index * minuteMs;
    const seconds = Math.max(0, Math.min(minuteMs, elapsed)) / 1000;
    const count = value(name, 'count') || 0;
    return [index + 1, format(seconds), count, format(seconds > 0 ? count / seconds : undefined),
      format(value(`${name}_duration`, 'avg')), format(value(`${name}_duration`, 'p(95)')),
      percent(value(`${name}_failed`, 'rate'))];
  });
  const groups = [['Authentication', 'auth'], ['Read', 'read'], ['Transactional', 'write']].map(([label, key]) =>
    [label, format(value(`endurance_${key}_duration`, 'avg')), format(value(`endurance_${key}_duration`, 'p(95)'))]);
  const tables = [
    { title: 'Sustained hold', headers: ['Minute', 'Observed seconds', 'Requests', 'RPS', 'Avg (ms)', 'p95 (ms)', 'HTTP error rate'], rows: minutes },
    { title: 'Request latency by group, all phases', headers: ['Group', 'Avg (ms)', 'p95 (ms)'], rows: groups },
  ];
  const overview = `HTTP requests: ${value('http_reqs', 'count') || 0}. HTTP failure rate: ${percent(value('http_req_failed', 'rate'))}. Checks passed: ${value('checks', 'passes') || 0}. Checks failed: ${value('checks', 'fails') || 0}.`;
  const note = 'Hold minutes start after the 30-second ramp-up. Requests are assigned by start time. Group trends measure individual requests.';
  const mdRow = cells => `| ${cells.join(' | ')} |`;
  const markdown = ['# Pool C Endurance Report', overview, note,
    ...tables.map(({ title, headers, rows }) => [`## ${title}`, '', mdRow(headers),
      mdRow(headers.map(() => '---')), ...rows.map(mdRow)].join('\n')),
  ].join('\n\n') + '\n';
  const htmlRow = (cells, tag) => `<tr>${cells.map(cell => `<${tag}>${cell}</${tag}>`).join('')}</tr>`;
  const html = `<!doctype html><html lang="en"><meta charset="utf-8">
<title>Pool C Endurance Report</title>
<style>body{font:16px system-ui;margin:2rem}table{border-collapse:collapse}th,td{border:1px solid #ccc;padding:.5rem}</style>
<h1>Pool C Endurance Report</h1><p>${overview}</p><p>${note}</p>
${tables.map(({ title, headers, rows }) => `<h2>${title}</h2><table><thead>${htmlRow(headers, 'th')}</thead><tbody>${rows.map(row => htmlRow(row, 'td')).join('')}</tbody></table>`).join('\n')}</html>\n`;
  return { stdout: overview + '\n', [reportPath + '.md']: markdown, [reportPath + '.html']: html };
}
