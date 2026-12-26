"""Copy the supplied SQLite clinic data into the configured PostgreSQL database.
Run with --apply only after confirming DATABASE_URL points to the new SDDC database.
The SQLite source is opened read-only and is never modified or deleted.
"""
import argparse, os, sqlite3, sys
import psycopg2

TABLES = ["appointments", "visit_records", "reviews", "before_after"]

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--source", default=os.path.join(os.path.dirname(__file__), "database.db"))
    parser.add_argument("--apply", action="store_true", help="Actually copy rows; without this flag only show counts")
    args = parser.parse_args()
    url = os.environ.get("DATABASE_URL", "").strip()
    if not url:
        sys.exit("Set DATABASE_URL to your Render PostgreSQL External Database URL first.")
    if not os.path.isfile(args.source):
        sys.exit("SQLite source file not found: " + args.source)
    src = sqlite3.connect(f"file:{os.path.abspath(args.source)}?mode=ro", uri=True)
    src.row_factory = sqlite3.Row
    dst = psycopg2.connect(url, sslmode="require")
    try:
        with dst.cursor() as cur:
            for table in TABLES:
                exists = src.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name=?", (table,)).fetchone()
                if not exists:
                    print(f"{table}: source table missing; skipped")
                    continue
                rows = src.execute(f'SELECT * FROM "{table}"').fetchall()
                print(f"{table}: {len(rows)} source rows")
                if not args.apply or not rows:
                    continue
                columns = rows[0].keys()
                col_sql = ",".join('"' + c + '"' for c in columns)
                placeholders = ",".join(["%s"] * len(columns))
                sql = f'INSERT INTO "{table}" ({col_sql}) VALUES ({placeholders}) ON CONFLICT (id) DO NOTHING'
                for row in rows:
                    cur.execute(sql, tuple(row[c] for c in columns))
            if args.apply:
                for table in TABLES:
                    cur.execute("SELECT setval(pg_get_serial_sequence(%s, %s), COALESCE((SELECT MAX(id) FROM " + table + "), 1), true)", (table, "id"))
        if args.apply:
            dst.commit()
            print("Migration committed. Original SQLite database was not changed.")
        else:
            dst.rollback()
            print("DRY RUN ONLY. Re-run with --apply after verifying DATABASE_URL.")
    except Exception:
        dst.rollback()
        raise
    finally:
        src.close(); dst.close()

if __name__ == "__main__": main()
