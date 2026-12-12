# DB 1 ｜ 从 Python 的列表筛选过渡到 SQL

## 先理解这一小步

**01 学习目标**　能解释三行原始数据为什么只剩一行

**02 前置知识**　会按 [Python 第三次](Python-3.md) 写条件。

**03 业务背景**　制度中的旧版和其他公司版本必须先被隔离。

**04 基础概念 · 05 底层原理**　SQLite 是内嵌数据库。SELECT 选列，WHERE 选行，ORDER BY 固定顺序。

**06 技术流程**　三行制度 → SQL 筛选 → 一行

## 动手完成

**07 环境 · 08 材料**　使用 Python 自带 SQLite。`mkdir -p mytracks`，材料是下方三行虚构制度。

**09 分步实现**　在编辑器里新建 `mytracks/db.py`。写完后保存。

```python
import sqlite3

db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE sample(id TEXT, tenant TEXT, active INT)")
db.executemany("INSERT INTO sample VALUES (?,?,?)",
               [("A1","A",1), ("A0","A",0), ("B1","B",1)])
print(db.execute("SELECT id FROM sample WHERE tenant=? AND active=1 ORDER BY id",
                 ("A",)).fetchall())
```

**11 完整示例 · 12 核对结果**　`python mytracks/db.py` 显示 `[('A1',)]`。

需要核对完整文件时打开 [本系列参考实现](mytracks/db.py)。链接包含本系列后续步骤。先以本课正文的代码为准。

## 停下来检查

**13 常见错误 · 14 故障排查**　只传一个参数也要写（A 加末尾逗号），末尾逗号保留元组结构。

**15 企业应用**　把版本条件写成明确字段，保留用于核对的编号。

**16 独立练习**　把公司改为 B，再把生效条件改为 0。

<details>
<summary>17 参考解答</summary>

B 有一条 B1，B 且旧版的结果是 []。

</details>

**18 验收标准**　合上正文，用自己的输入复做一次，再说清“能解释三行原始数据为什么只剩一行”时每一步的依据。

---

[选主题](README.md) · [去下一次 · DB 2 ｜ 建持久化表并导入 12 份制度 →](DB-2.md)
