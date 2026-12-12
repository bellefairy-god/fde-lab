import sys
from store import make_db
from lookup import baseline

user, query = "lin", "上海住宿"
if len(sys.argv) == 3:
    user, query = sys.argv[1:]
db = make_db()
print(baseline(db, user, query))
db.close()
