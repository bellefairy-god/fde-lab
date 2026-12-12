# DB 2 ｜ 建持久化表并导入 12 份制度

## 先理解这一小步

**01 学习目标**　能导入制度并在重新连接后核对数量

**02 前置知识**　能写 SELECT 和 WHERE。

**03 业务背景**　内存数据库关掉就丢失，需要可供明天读取的文件。

**04 基础概念 · 05 底层原理**　主键不允许重复，事务提交让批量导入作为一组变化可见。

**06 技术流程**　CSV → 表 → 有效性分组 → 保存

## 动手完成

**07 环境 · 08 材料**　继续用 SQLite。输入为 [rules.csv](../data/rules.csv)。下方脚本会重建一个初始表，只对新建的练习库操作。

**09 分步实现**　在编辑器里新建 `mytracks/seed.py`。写完后保存。

```python
import csv
import sqlite3

with sqlite3.connect("mytracks/policy.db") as db:
    db.executescript("""
        CREATE TABLE IF NOT EXISTS docs(
           id TEXT PRIMARY KEY,tenant TEXT,role TEXT,active INTEGER,body TEXT);
        CREATE TABLE IF NOT EXISTS users(name TEXT PRIMARY KEY,tenant TEXT,role TEXT);
    """)
    with open("data/rules.csv", encoding="utf-8", newline="") as f:
        rows = [(r["id"],r["tenant"],r["role"],int(r["active"]),r["text"])
                for r in csv.DictReader(f)]
    db.executemany("INSERT OR REPLACE INTO docs VALUES (?,?,?,?,?)", rows)
    db.executemany("INSERT OR REPLACE INTO users VALUES (?,?,?)",
                   [("lin","A","staff"),("mei","A","finance"),("bo","B","staff")])
with sqlite3.connect("mytracks/policy.db") as check:
    print(check.execute("SELECT tenant,COUNT(*) FROM docs GROUP BY tenant ORDER BY tenant").fetchall())
```

**11 完整示例 · 12 核对结果**　`python mytracks/seed.py` 得 A=7、B=5。重新执行计数不变。

需要核对完整文件时打开 [本系列参考实现](mytracks/seed.py)。链接包含本系列后续步骤。先以本课正文的代码为准。

## 停下来检查

**13 常见错误 · 14 故障排查**　发现 24 行时，检查主键和重复导入策略。

**15 企业应用**　生产导入需要记录源版本与失败批次，以免重放覆盖正式调整。

**16 独立练习**　只数生效文档。A、B 各几个？

<details>
<summary>17 参考解答</summary>

在 GROUP BY 前加 WHERE active=1，得到 A=6、B=5。

</details>

**18 验收标准**　合上正文，用自己的输入复做一次，再说清“能导入制度并在重新连接后核对数量”时每一步的依据。

---

[← DB 1 ｜ 从 Python 的列表筛选过渡到 SQL](DB-1.md) · [选主题](README.md) · [去下一次 · DB 3 ｜ JOIN 用户和制度 →](DB-3.md)
