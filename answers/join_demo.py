from store import make_db
db = make_db()
sql = """SELECT u.name, u.role, d.id, d.role, d.active
         FROM users u JOIN docs d ON u.tenant = d.tenant
         WHERE u.name = ?
         ORDER BY d.id"""
for item in db.execute(sql, ("lin",)):
    print(item)
db.close()
