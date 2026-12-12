import csv
with open("data/tickets.csv", encoding="utf-8-sig", newline="") as f:
    rows = list(csv.DictReader(f))

total = 0
for row in rows:
    urgent = row["severity"] == "sev1"
    waiting = row["status"] == "open"
    if urgent and waiting:
        total = total + 1
        print(row["id"], total)
print("总计", total)
