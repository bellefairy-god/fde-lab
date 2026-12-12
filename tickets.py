"""先校验，再统计。运行 python tickets.py [路径]。"""
import csv
import sys
from collections import Counter
from pathlib import Path

def clean(path):
    seen, rows, errors = set(), [], {}
    with open(path, encoding="utf-8-sig", newline="") as f:
        for line, row in enumerate(csv.DictReader(f), 2):
            reasons = []
            key = row["id"]
            if not key or key in seen:
                reasons.append("id 缺失或重复")
            if row["severity"] not in ("sev1", "sev2", "sev3"):
                reasons.append("severity")
            if row["status"] not in ("open", "closed"):
                reasons.append("status")
            for field in ("minutes_open", "impact"):
                if not (row[field] or "").isdecimal():
                    reasons.append(field)
            if reasons:
                errors[line] = reasons
                continue
            seen.add(key)
            rows.append(row)
    return rows, errors

def report(rows):
    scores = Counter()
    for row in rows:
        scores[row["summary"]] += int(row["minutes_open"]) * int(row["impact"])
    return dict(total=len(rows), severity=dict(Counter(r["severity"] for r in rows)),
                urgent=sum(r["severity"] == "sev1" and r["status"] == "open" for r in rows),
                top=scores.most_common(3))

if __name__ == "__main__":
    try:
        valid, bad = clean(Path(sys.argv[1] if len(sys.argv)>1 else "data/tickets.csv"))
        print("隔离行", bad)
        print(report(valid))
    except (OSError, KeyError) as e:
        sys.exit(f"请检查 CSV 路径与表头：{e}")
