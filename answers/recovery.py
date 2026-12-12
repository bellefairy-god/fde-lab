import sqlite3
import tempfile
from pathlib import Path
from store import make_db
from safe import answer

db = make_db()
with tempfile.TemporaryDirectory() as folder:
    backup = sqlite3.connect(Path(folder) / "before.db")
    db.backup(backup)
    db.execute("DELETE FROM docs WHERE id='A04'")
    db.commit()
    db.rollback()
    print("提交后再回滚", answer(db, "lin", "年假"))
    restored = sqlite3.connect(":memory:")
    backup.backup(restored)
    print("恢复副本", answer(restored, "lin", "年假"))
    print("完整性", restored.execute("PRAGMA integrity_check").fetchone())
    assert answer(restored, "lin", "年假")[0] == "A04.1"
    assert answer(restored, "bo", "年假")[0] == "B03.1"
    restored.close()
    backup.close()
db.close()
