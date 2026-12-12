"""对比缓存命中和实时查询。仅在本地使用合成制度。"""
import sqlite3
from lab import build,ask,visible

db=sqlite3.connect(":memory:")
build(db)
key=("mei","财务季度补贴")
cache={key:ask(db,*key)}
db.execute("UPDATE users SET role='staff' WHERE name='mei'")
old=cache[key]
fresh=ask(db,*key)
print("旧缓存",old["source"],"实时查询",fresh["source"])
assert old["source"]=="A02.1" and fresh["source"] is None

def read(user,q):
    item=cache.get((user,q))
    if item and item["source"] and visible(db,user).get(item["source"])==item["answer"]:
        return item
    cache[user,q]=ask(db,user,q)
    return cache[user,q]

assert read(*key)["source"] is None
db.execute("UPDATE users SET role='finance' WHERE name='mei'")
assert read(*key)["source"]=="A02.1"
db.execute("UPDATE docs SET active=0 WHERE id='A02'")
assert read(*key)["source"] is None
print("撤权、重新授权、文档下架复测通过")
