// Run from any directory after installing backend dependencies (cd backend && npm ci).
// Product names must retain the Pool C prefix when a load test adds its suffix.
const fs = require('fs');
const path = require('path');
const sqlite3 = require('./pool-c-sqlite');
const dbPath = path.resolve(__dirname, '../../backend/database.sqlite');
const dataDir = path.resolve(__dirname, '../test-plans/data');
const password = 'PoolCAdmin123!'; // Synthetic local test credential; server compares plaintext.
const marker = 'HW5 Pool C order ';
if (!fs.existsSync(dbPath)) throw new Error(`Database not found: ${dbPath}. Initialize the SUT first.`);
const db = new sqlite3.Database(dbPath, sqlite3.OPEN_READWRITE);
const run = (sql, params = []) => new Promise((resolve, reject) => db.run(sql, params, function (err) { err ? reject(err) : resolve(this); }));
const all = (sql, params = []) => new Promise((resolve, reject) => db.all(sql, params, (err, rows) => err ? reject(err) : resolve(rows)));
const csv = rows => rows.map(row => row.map(value => `"${String(value).replace(/"/g, '""')}"`).join(',')).join('\n') + '\n';
async function main() {
  const categories = await all('SELECT id FROM categories ORDER BY id');
  if (!categories.length) throw new Error('No categories found; initialize the SUT first.');
  const admins = [['email', 'password', 'name']];
  const orders = [['order_id', 'initial_status', 'next_status']];
  const products = [['name', 'price', 'description', 'imageUrl', 'category_id']];
  await run('BEGIN IMMEDIATE');
  try {
    for (let i = 1; i <= 30; i++) {
      const n = String(i).padStart(2, '0');
      const email = `perf_admin_${n}@eshop.com`, name = `Performance Admin ${n}`;
      const existing = await all('SELECT id, name, role, password FROM users WHERE email = ?', [email]);
      if (existing.length > 1 || (existing.length && (existing[0].name !== name || existing[0].role !== 'admin' || existing[0].password !== password))) throw new Error(`Account collision: ${email}`);
      if (!existing.length) await run('INSERT INTO users (name, email, password, role, login_attempts, locked_until) VALUES (?, ?, ?, ?, 0, NULL)', [name, email, password, 'admin']);
      else await run('UPDATE users SET login_attempts = 0, locked_until = NULL WHERE id = ?', [existing[0].id]);
      admins.push([email, password, name]);
    }
    const owner = (await all('SELECT id FROM users WHERE email = ?', ['perf_admin_01@eshop.com']))[0].id;
    for (let i = 1; i <= 5000; i++) {
      const address = marker + String(i).padStart(3, '0');
      const existing = await all('SELECT id, user_id FROM orders WHERE shipping_address = ?', [address]);
      if (existing.length > 1 || (existing.length && existing[0].user_id !== owner)) throw new Error(`Order marker collision: ${address}`);
      const initial = ['pending', 'confirmed', 'shipping'][(i - 1) % 3];
      const next = ['confirmed', 'shipping', 'delivered'][(i - 1) % 3];
      let id;
      if (existing.length) { id = existing[0].id; await run('UPDATE orders SET status = ? WHERE id = ?', [initial, id]); }
      else id = (await run('INSERT INTO orders (user_id, total_amount, status, shipping_address) VALUES (?, ?, ?, ?)', [owner, 250000 + i * 1000, initial, address])).lastID;
      orders.push([id, initial, next]);
    }
    for (let i = 1; i <= 50; i++) {
      const n = String(i).padStart(2, '0');
      products.push([`HW5 Pool C Product ${n}`, 150000 + i * 25000, `Practical electronics accessory model ${n} for everyday use`, `https://placehold.co/300x300/png?text=Pool+C+${n}`, categories[(i - 1) % categories.length].id]);
    }
    fs.mkdirSync(dataDir, { recursive: true });
    for (const [name, rows] of [['admins.csv', admins], ['admin_products.csv', products], ['admin_orders.csv', orders]]) fs.writeFileSync(path.join(dataDir, name), csv(rows));
    await run('COMMIT');
    console.log('Seeded 30 admins and 5000 orders; exported 3 Pool C CSV files.');
  } catch (error) { await run('ROLLBACK'); throw error; }
}
main().catch(error => { console.error(error.message); process.exitCode = 1; }).finally(() => db.close());
