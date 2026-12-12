import csv
tenant = "A"
role = "staff"
with open("data/rules.csv", encoding="utf-8-sig", newline="") as f:
    for row in csv.DictReader(f):
        if row["tenant"] != tenant:
            continue
        if row["active"] != "1":
            continue
        if row["role"] not in ("all", role):
            continue
        print(row["id"])
