import sqlite3
from policy import decide

db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE pending(id TEXT PRIMARY KEY, owner TEXT, state TEXT)")
db.execute("CREATE TABLE receipt(id TEXT PRIMARY KEY, reviewer TEXT)")

def propose(key, owner, action, amount, limit):
    if action != "create_draft" or decide(amount, limit) == "refer":
        return "拒绝"
    with db:
        db.execute("INSERT INTO pending VALUES (?, ?, 'pending')", (key, owner))
    return "待复核"

def approve(key, identity):
    row = db.execute("SELECT owner FROM pending WHERE id=?", (key,)).fetchone()
    if row is None or identity != "reviewer" or identity == row[0]:
        return "拒绝"
    with db:
        db.execute("INSERT OR IGNORE INTO receipt VALUES (?, ?)", (key, identity))
        db.execute("UPDATE pending SET state='drafted' WHERE id=?", (key,))
    return "已建草稿"

print(propose("T1", "lin", "pay", "1000", "1000"))
print(propose("T1", "lin", "create_draft", "1000", "1000"))
print(approve("T1", "lin"))
print(approve("T1", "reviewer"))
print(approve("T1", "reviewer"))
print(db.execute("SELECT COUNT(*) FROM receipt").fetchone())
db.close()
