"""限定到本次模拟客户确认的城市词表，演示元数据约束。"""
import sqlite3
from lab import ask,build

CITIES = ("广州","上海","北京","深圳")

def scoped(db,user,q):
    out = ask(db,user,q)
    cities = [city for city in CITIES if city in q]
    if "住宿" in q and (len(cities)!=1 or cities[0] not in out["answer"]):
        return dict(answer="证据不足",source=None,rank=[])
    return out

if __name__ == "__main__":
    db=sqlite3.connect(":memory:")
    build(db)
    for q,expected in [("上海住宿","A01.1"),("北京住宿","A03.1"),("广州住宿",None),
                       ("杭州住宿",None),("住宿",None),("北京上海住宿",None)]:
        result=scoped(db,"lin",q)
        print(q,ask(db,"lin",q)["source"],"->",result["source"])
        assert result["source"] == expected
