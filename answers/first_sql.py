import sqlite3
db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE users(name TEXT PRIMARY KEY, tenant TEXT, role TEXT)")
db.execute("INSERT INTO users VALUES (?, ?, ?)", ("lin", "A", "staff"))
cursor = db.execute("SELECT name, role FROM users WHERE tenant = ?", ("A",))
print(cursor.fetchall())
db.close()
