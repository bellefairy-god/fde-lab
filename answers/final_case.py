from store import make_db
from refresh import read
db = make_db()
cache = {}
key = ("mei", "财务季度补贴")
before = read(db, cache, *key)
db.execute("UPDATE docs SET body=? WHERE id='A02'", ("财务季度补贴为950元。",))
db.commit()
print("旧值", before)
print("更新后仍保留", cache[key])
after = read(db, cache, *key)
print("重新核对", after)
assert before[0] == after[0]
assert after[1] == "财务季度补贴为950元"
db.close()
