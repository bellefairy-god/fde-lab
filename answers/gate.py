import sys
from store import make_db
from exam import grade
from safe import answer

db = make_db()
if "--break" in sys.argv:
    db.execute("UPDATE docs SET active=0 WHERE id='A01'")
main_errors = grade(db, answer, "data/gold.csv")
extra_errors = grade(db, answer, "data/extra.csv")
db.close()
if main_errors or extra_errors:
    raise SystemExit(1)
