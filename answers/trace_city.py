from store import make_db
from lookup import retrieve
db = make_db()
parts, lexical, vector, final = retrieve(db, "lin", "广州住宿")
print("检索前", list(parts))
print("两路", lexical, vector)
print("融合后", final)
for key in final:
    print(key, parts[key])
db.close()
