import csv
import sqlite3

def make_db():
    db = sqlite3.connect(":memory:")
    db.execute("CREATE TABLE users(name TEXT PRIMARY KEY, tenant TEXT, role TEXT)")
    db.execute("""CREATE TABLE docs(
        id TEXT PRIMARY KEY, tenant TEXT, role TEXT,
        active INTEGER CHECK(active IN (0,1)), body TEXT
    )""")
    users = [("lin","A","staff"), ("mei","A","finance"), ("bo","B","staff")]
    db.executemany("INSERT INTO users VALUES (?,?,?)", users)
    with open("data/rules.csv", encoding="utf-8-sig", newline="") as f:
        for r in csv.DictReader(f):
            values = (r["id"], r["tenant"], r["role"], int(r["active"]), r["text"])
            db.execute("INSERT INTO docs VALUES (?,?,?,?,?)", values)
    db.commit()
    return db

if __name__ == "__main__":
    db = make_db()
    print(db.execute("SELECT COUNT(*) FROM docs").fetchone())
    print(db.execute("SELECT tenant, COUNT(*) FROM docs WHERE active=1 GROUP BY tenant ORDER BY tenant").fetchall())
    db.close()

def allowed(db, name):
    sql = """SELECT d.id, d.body
             FROM users u JOIN docs d ON u.tenant = d.tenant
             WHERE u.name = ? AND d.active = 1
               AND (d.role = 'all' OR d.role = u.role)
             ORDER BY d.id"""
    return dict(db.execute(sql, (name,)))
