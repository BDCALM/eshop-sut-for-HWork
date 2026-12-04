// Prefer the backend dependency; Node 22.5+ can also use its built-in SQLite.
try {
  module.exports = require('../../backend/node_modules/sqlite3');
} catch (error) {
  if (error.code !== 'MODULE_NOT_FOUND') throw error;
  const { DatabaseSync } = require('node:sqlite');
  class Database {
    constructor(filename) { this.db = new DatabaseSync(filename, { open: true }); }
    run(sql, params, callback) {
      try {
        const result = this.db.prepare(sql).run(...params);
        callback.call({ lastID: Number(result.lastInsertRowid), changes: Number(result.changes) }, null);
      } catch (err) { callback(err); }
    }
    all(sql, params, callback) {
      try { callback(null, this.db.prepare(sql).all(...params)); } catch (err) { callback(err); }
    }
    close() { this.db.close(); }
  }
  module.exports = { Database, OPEN_READWRITE: 2 };
}
