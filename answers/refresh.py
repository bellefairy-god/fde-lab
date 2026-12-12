from store import make_db, allowed
from pieces import split_docs
from safe import answer

def read(db, cache, user, query):
    key = (user, query)
    if key in cache:
        source, text = cache[key]
        current = split_docs(allowed(db, user))
        if source and current.get(source) == text:
            return source, text
    cache[key] = answer(db, user, query)
    return cache[key]

if __name__ == "__main__":
    db = make_db()
    cache = {}
    for role in ("finance", "staff", "finance"):
        db.execute("UPDATE users SET role=? WHERE name='mei'", (role,))
        result = read(db, cache, "mei", "财务季度补贴")
        print(role, result)
        assert result == answer(db, "mei", "财务季度补贴")
    db.execute("UPDATE docs SET active=0 WHERE id='A02'")
    print("下架", read(db, cache, "mei", "财务季度补贴"))
    db.close()
