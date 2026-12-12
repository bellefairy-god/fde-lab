import csv

with open("data/tickets.csv", encoding="utf-8-sig", newline="") as file:
    reader = csv.DictReader(file)
    rows = list(reader)

print(len(rows))
print(rows[0])
minutes = rows[0]["minutes_open"]
print(repr(minutes))
print(int(minutes) * 2)
