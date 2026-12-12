from clean import read_tickets

def summarize(rows):
    totals = {}
    for row in rows:
        name = row["summary"]
        weight = int(row["minutes_open"]) * int(row["impact"])
        before = totals.get(name, 0)
        totals[name] = before + weight
    return totals

if __name__ == "__main__":
    good, bad = read_tickets("data/tickets.csv")
    print(summarize(good))
