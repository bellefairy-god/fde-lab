import csv
from store import make_db
from lookup import baseline

def grade(db, answer, path):
    with open(path, encoding="utf-8-sig", newline="") as f:
        cases = list(csv.DictReader(f))
    if not cases:
        raise ValueError("空题库不能判为通过")
    failures = []
    for i, row in enumerate(cases, start=1):
        expected = (row["source"], row["answer"])
        actual = answer(db, row["user"], row["question"])
        if actual != expected:
            failures.append(i)
            print(i, row["question"], "应为", expected, "实际", actual)
    print("通过", len(cases) - len(failures), "/", len(cases))
    return failures

if __name__ == "__main__":
    db = make_db()
    grade(db, baseline, "data/gold.csv")
    grade(db, baseline, "data/extra.csv")
    db.close()
