// Only products retaining the exported HW5 Pool C name prefix are removed.
const fs = require('fs');
const path = require('path');
const sqlite3 = require('./pool-c-sqlite');
const dbPath = path.resolve(__dirname, '../../backend/database.sqlite');
if (!fs.existsSync(dbPath)) throw new Error(`Database not found: ${dbPath}`);
const db = new sqlite3.Database(dbPath, sqlite3.OPEN_READWRITE);
const run = (sql, params = []) => new Promise((resolve, reject) => db.run(sql, params, function (err) { err ? reject(err) : resolve(this); }));
const all = (sql, params = []) => new Promise((resolve, reject) => db.all(sql, params, (err, rows) => err ? reject(err) : resolve(rows)));
async function main() {
  await run('BEGIN IMMEDIATE');
  try {
    // Validate the complete seeded set before making any changes.
    const admins = await all("SELECT id FROM users WHERE email GLOB 'perf_admin_[0-9][0-9]@eshop.com' AND role = 'admin' AND name = 'Performance Admin ' || substr(email, 12, 2)");
    const orders = await all("SELECT id FROM orders WHERE shipping_address GLOB 'HW5 Pool C order [0-9][0-9][0-9]' AND user_id = (SELECT id FROM users WHERE email = 'perf_admin_01@eshop.com')");
    if (admins.length !== 30 || orders.length !== 100) throw new Error('Pool C seed set incomplete or ambiguous; run seed-pool-c.js first.');
    const a = await run("UPDATE users SET login_attempts = 0, locked_until = NULL WHERE id IN (" + admins.map(() => '?').join(',') + ')', admins.map(row => row.id));
    const p = await run("DELETE FROM products WHERE name GLOB 'HW5 Pool C Product [0-9][0-9]*'");
    const o = await run("UPDATE orders SET status = 'pending' WHERE id IN (" + orders.map(() => '?').join(',') + ')', orders.map(row => row.id));
    await run('COMMIT');
    console.log(`Reset ${a.changes} admins and ${o.changes} orders; deleted ${p.changes} Pool C products.`);
  } catch (error) { await run('ROLLBACK'); throw error; }
}
main().catch(error => { console.error(error.message); process.exitCode = 1; }).finally(() => db.close());
