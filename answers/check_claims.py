import csv
from policy import decide

def read(path):
    with open(path, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))

rules = {}
for item in read("data/policies.csv"):
    rules[item["id"]] = item["threshold"]

errors = []
cases = read("data/claims.csv")
for case in cases:
    limit = rules.get(case["policy"])
    result = decide(case["usd"], limit)
    if result != case["label"]:
        errors.append(case["id"])
print("记录数", len(cases), "错误编号", errors)
print("第二档", decide("500", rules["P26"]))
print("未知政策", decide("500", rules.get("P99")))
