from store import make_db, allowed
from safe import answer

db = make_db()
key = ("mei", "财务季度补贴")
cache = {}
cache[key] = answer(db, key[0], key[1])
print("调岗前", cache[key])
db.execute("UPDATE users SET role='staff' WHERE name='mei'")
db.commit()
print("当前身份", db.execute("SELECT role FROM users WHERE name='mei'").fetchone())
print("可见编号", list(allowed(db, "mei")))
print("重新查询", answer(db, key[0], key[1]))
print("读取旧缓存", cache[key])
db.close()
