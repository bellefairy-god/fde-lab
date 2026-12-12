import csv
import sqlite3
import sys
from lab import build,ask

def run(broken=False,model=False):
    db = sqlite3.connect(":memory:")
    build(db)
    if broken:
        db.execute("UPDATE docs SET active=0 WHERE id='A01'")
    with open("data/gold.csv",encoding="utf8") as f:
        cases = list(csv.DictReader(f))
    if not cases:
        raise ValueError("空测试集")
    failed = []
    for i,c in enumerate(cases,1):
        out = ask(db,c["user"],c["question"],model)
        if (out["source"] or "",out["answer"]) != (c["source"],c["answer"]):
            failed.append(i)
    print(f"{len(cases)-len(failed)}/{len(cases)} 失败题号 {failed}")
    return not failed

if __name__ == "__main__":
    sys.exit(int(not run("--break" in sys.argv,"--model" in sys.argv)))
