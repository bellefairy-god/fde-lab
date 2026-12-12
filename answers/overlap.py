from store import make_db, allowed
from pieces import split_docs
from tokens import pairs

db = make_db()
parts = split_docs(allowed(db, "lin"))
wanted = set(pairs("上海住宿"))
for key, text in parts.items():
    hits = wanted.intersection(pairs(text))
    if hits:
        print(key, sorted(hits), len(hits))
db.close()
