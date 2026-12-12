from store import make_db, allowed
from pieces import split_docs
from lexical import bm25
from vectors import vector_scores
from fusion import ranked, fuse

def retrieve(db, user, query):
    parts = split_docs(allowed(db, user))
    first = ranked(bm25(query, parts))
    second = ranked(vector_scores(query, parts))
    order = ranked(fuse([first, second]))
    return parts, first, second, order

def baseline(db, user, query):
    parts, first, second, order = retrieve(db, user, query)
    if not order:
        return "", "证据不足"
    key = order[0]
    return key, parts[key]

if __name__ == "__main__":
    db = make_db()
    for q in ("上海住宿","广州住宿","沪上旅馆"):
        print(q, retrieve(db, "lin", q)[1:])
        print(baseline(db, "lin", q))
    db.close()
