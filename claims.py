import csv
from decimal import Decimal

def decide(amount,policy):
    if not policy or not amount:
        return "refer"
    value = Decimal(amount)
    if not value.is_finite() or value < 0:
        return "refer"
    return "review" if value >= Decimal(policy["threshold"]) else "eligible"

if __name__ == "__main__":
    with open("data/policies.csv") as f:
        rules = {p["id"]:p for p in csv.DictReader(f)}
    with open("data/claims.csv") as f:
        rows = list(csv.DictReader(f))
    errors = [r["id"] for r in rows if decide(r["usd"],rules.get(r["policy"])) != r["label"]]
    print(len(rows),"cases, errors",errors)
    raise SystemExit(bool(errors))
