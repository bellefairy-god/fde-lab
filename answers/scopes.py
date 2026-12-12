from store import make_db, allowed
db = make_db()
for name in ("lin", "mei", "bo", "ghost"):
    print(name, list(allowed(db, name)))
assert "A02" not in allowed(db, "lin")
assert "A02" in allowed(db, "mei")
assert allowed(db, "ghost") == {}
db.close()
