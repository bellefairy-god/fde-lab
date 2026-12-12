import csv
from quality import problems

def read_tickets(path):
    good = []
    bad = {}
    seen = set()
    with open(path, encoding="utf-8-sig", newline="") as f:
        for line, row in enumerate(csv.DictReader(f), start=2):
            reasons = problems(row)
            key = row["id"]
            if not key or key in seen:
                reasons.append("编号为空或重复")
            if reasons:
                bad[line] = reasons
                continue
            seen.add(key)
            good.append(row)
    return good, bad

if __name__ == "__main__":
    good, bad = read_tickets("data/tickets.csv")
    print("通过", len(good))
    for line, reasons in bad.items():
        print(line, reasons)
    assert len(good) + len(bad) == 9
