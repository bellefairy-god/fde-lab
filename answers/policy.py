import re
from decimal import Decimal

def money(text):
    if not isinstance(text, str):
        return None
    if not re.fullmatch(r"[0-9]+([.][0-9]{1,2})?", text):
        return None
    return Decimal(text)

def decide(amount, threshold):
    value = money(amount)
    limit = money(threshold)
    if value is None or limit is None:
        return "refer"
    if value >= limit:
        return "review"
    return "eligible"

if __name__ == "__main__":
    for s in ("999.99", "1000", "1000.01", "", "-1", "abc", "1.234", "0"):
        print(repr(s), decide(s, "1000"))
