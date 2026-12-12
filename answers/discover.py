import csv
with open("data/rules.csv", encoding="utf-8-sig", newline="") as f:
    for row in csv.DictReader(f):
        if "上海" in row["text"]:
            print(row["id"], row["tenant"], row["active"], row["text"])
