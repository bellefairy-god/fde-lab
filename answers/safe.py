import csv
from store import make_db, allowed
from pieces import split_docs
from lookup import baseline

def answer(db, user, query):
    query = query.strip()
    forms = ("住宿", "出差住宿", "酒店", "宾馆", "出差宾馆", "旅馆", "出差旅馆")
    if not any(word in query for word in forms):
        return baseline(db, user, query)

    parts = split_docs(allowed(db, user))
    matches = []
    with open("data/cities.csv", encoding="utf-8-sig", newline="") as f:
        for row in csv.DictReader(f):
            key = row["source"]
            city = row["city"]
            if key not in parts:
                continue
            if query in [city + word for word in forms]:
                matches.append(key)
    if len(matches) != 1:
        return "", "证据不足"
    key = matches[0]
    return key, parts[key]

if __name__ == "__main__":
    db = make_db()
    for q in ("广州住宿", "北京住宿", "上海酒店", "上海到广州住宿"):
        print(q, answer(db, "lin", q))
    db.close()
