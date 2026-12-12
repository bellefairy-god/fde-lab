"""模拟一次可暂停、可重试的申请。永不调用真实业务接口。"""
import sqlite3
from claims import decide

def prepare(db):
    db.execute("CREATE TABLE requests(id TEXT PRIMARY KEY, owner TEXT, action TEXT, amount TEXT, state TEXT)")
    db.execute("CREATE TABLE receipts(id TEXT PRIMARY KEY, reviewer TEXT)")

def propose(db,key,owner,action,amount):
    if action!="create_draft" or decide(amount,{"threshold":"1000"})=="refer":
        raise ValueError("动作未开放或资料不完整")
    with db:
        db.execute("INSERT OR IGNORE INTO requests VALUES(?,?,?,?,'pending')",(key,owner,action,amount))
        row=db.execute("SELECT owner,action,amount,state FROM requests WHERE id=?",(key,)).fetchone()
        if row[:3]!=(owner,action,amount):
            raise ValueError("同一请求编号对应了不同内容")
        return row[3]

def approve(db,key,identity):
    with db:
        row=db.execute("SELECT owner FROM requests WHERE id=?",(key,)).fetchone()
        if not row or identity!="reviewer" or row[0]==identity:
            raise PermissionError("需要独立复核")
        db.execute("INSERT OR IGNORE INTO receipts VALUES (?,?)",(key,identity))
        db.execute("UPDATE requests SET state='drafted' WHERE id=?",(key,))

if __name__=="__main__":
    db=sqlite3.connect(":memory:")
    prepare(db)
    print(propose(db,"T1","lin","create_draft","1000"))
    try:
        approve(db,"T1","lin")
    except PermissionError as exc:
        print(exc)
    else:
        raise AssertionError("未阻止自审")
    approve(db,"T1","reviewer")
    approve(db,"T1","reviewer")
    assert db.execute("SELECT count(*) FROM receipts").fetchone()[0]==1
    print(propose(db,"T1","lin","create_draft","1000"),"回执数 1")
