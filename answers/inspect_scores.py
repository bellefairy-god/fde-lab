from store import make_db, allowed
from pieces import split_docs
from lexical import bm25

db = make_db()
parts = split_docs(allowed(db, "lin"))
for question in ["上海住宿", "广州住宿", "沪上旅馆", "住"]:
    scores = bm25(question, parts)
    print(question, {k:round(v, 3) for k,v in scores.items()})
assert bm25("上海", {}) == {}
db.close()
