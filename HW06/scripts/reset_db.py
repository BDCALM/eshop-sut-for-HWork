#!/usr/bin/env python3
"""Restore the EShop seed database while the backend is stopped.

From the repository root: python3 HW06/scripts/reset_db.py
This overwrites backend/database.sqlite. Stop the backend first and start it
again before testing: restarting also clears its in-memory carts. The backend
itself re-seeds the database at startup. This script never calls the seed code
against the existing database; it builds and validates a temporary baseline.
Requires Python 3, Node.js, and the installed backend dependencies.
"""

from pathlib import Path
import os
import shutil
import socket
import sqlite3
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[2]
BACKEND = ROOT / "backend"
DATABASE = BACKEND / "database.sqlite"
EXPECTED_COUNTS = {"categories": 3, "users": 2, "products": 5,
                   "coupons": 4, "coupon_usage": 0, "orders": 0}


def main():
    with socket.socket() as sock:
        sock.settimeout(1)
        if sock.connect_ex(("127.0.0.1", 3000)) == 0:
            raise RuntimeError("Port 3000 is in use; stop the backend before resetting.")
    if not DATABASE.is_file():
        raise RuntimeError(f"Database not found: {DATABASE}; refusing to create it.")
    if not (BACKEND / "node_modules" / "sqlite3").is_dir():
        raise RuntimeError("Backend dependencies are missing; install them before resetting.")

    with tempfile.TemporaryDirectory(prefix="hw06-seed-") as temp:
        temp_dir = Path(temp)
        shutil.copy2(BACKEND / "database.js", temp_dir / "database.js")
        env = os.environ.copy()
        env["NODE_PATH"] = str(BACKEND / "node_modules")
        subprocess.run(["node", str(temp_dir / "database.js")], env=env, check=True)
        baseline_path = temp_dir / "database.sqlite"
        with sqlite3.connect(f"{baseline_path.as_uri()}?mode=ro", uri=True) as baseline:
            if baseline.execute("PRAGMA integrity_check").fetchone()[0] != "ok":
                raise RuntimeError("Temporary seed database failed its integrity check.")
            for table, expected in EXPECTED_COUNTS.items():
                actual = baseline.execute(f'SELECT COUNT(*) FROM "{table}"').fetchone()[0]
                if actual != expected:
                    raise RuntimeError(f"Unexpected {table} count: {actual}; expected {expected}.")
            with sqlite3.connect(f"{DATABASE.as_uri()}?mode=rw", uri=True, timeout=5) as target:
                baseline.backup(target)
    print("Database restored to the validated seed baseline. Start the backend to clear in-memory carts.")


if __name__ == "__main__":
    try:
        main()
    except (OSError, sqlite3.Error, subprocess.CalledProcessError, RuntimeError) as error:
        print(f"Reset failed: {error}", file=sys.stderr)
        sys.exit(1)
