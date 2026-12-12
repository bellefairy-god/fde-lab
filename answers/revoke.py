from store import make_db, allowed
db = make_db()
before = allowed(db, "mei")
db.execute("UPDATE users SET role=? WHERE name=?", ("staff", "mei"))
print("旧结果", "A02" in before)
print("重新查询", "A02" in allowed(db, "mei"))
db.rollback()
print("撤销未提交的修改", "A02" in allowed(db, "mei"))
db.close()
