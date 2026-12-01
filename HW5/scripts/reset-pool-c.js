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
    const orders = await all("SELECT id, shipping_address FROM orders WHERE shipping_address LIKE 'HW5 Pool C order %' AND user_id = (SELECT id FROM users WHERE email = 'perf_admin_01@eshop.com')");
    const byMarker = new Map(orders.map(row => [row.shipping_address, row.id]));
    if (admins.length !== 30 || orders.length !== 5000 || byMarker.size !== 5000) throw new Error('Pool C seed set incomplete or ambiguous; run seed-pool-c.js first.');
    const a = await run("UPDATE users SET login_attempts = 0, locked_until = NULL WHERE id IN (" + admins.map(() => '?').join(',') + ')', admins.map(row => row.id));
    const p = await run("DELETE FROM products WHERE name GLOB 'HW5 Pool C Product [0-9][0-9]*'");
    for (let i = 1; i <= 5000; i++) {
      const id = byMarker.get('HW5 Pool C order ' + String(i).padStart(3, '0'));
      if (!id) throw new Error(`Missing Pool C order ${i}`);
      await run('UPDATE orders SET status = ? WHERE id = ?', [['pending', 'confirmed', 'shipping'][(i - 1) % 3], id]);
    }
    // Checkout fallback orders use a separate marker and can belong to any Pool C admin.
    const adminIds = admins.map(row => row.id);
    const fallback = await run(
      "DELETE FROM orders WHERE shipping_address = ? AND total_amount = ? AND user_id IN (" + adminIds.map(() => '?').join(',') + ')',
      ['Endurance Test Addr', 150000, ...adminIds],
    );
    await run('COMMIT');
    console.log(`Reset ${a.changes} admins and ${orders.length} orders; deleted ${p.changes} Pool C products and ${fallback.changes} Endurance checkout orders.`);
  } catch (error) { await run('ROLLBACK'); throw error; }
}
main().catch(error => { console.error(error.message); process.exitCode = 1; }).finally(() => db.close());
