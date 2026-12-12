from clean import read_tickets
from report import summarize
good, bad = read_tickets("data/tickets.csv")
pending = []
count = 0
for row in good:
    if row["status"] == "open":
        pending.append(row)
        if row["severity"] == "sev1":
            count += 1
print(summarize(pending))
print(count)
