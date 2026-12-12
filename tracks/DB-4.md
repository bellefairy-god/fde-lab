# DB 4 ｜ 用事务验证调岗和回滚

## 先理解这一小步

**01 学习目标**　能分别证明撤权生效与回滚生效

**02 前置知识**　已有 listing 函数和 policy.db。

**03 业务背景**　撤掉财务权限后，为同一问题访问同一个段号必须失效。

**04 基础概念 · 05 底层原理**　UPDATE 改变状态，rollback 撤销本事务内未提交的操作。读到的旧列表不会自动随着数据库刷新。

**06 技术流程**　原权限 → 修改 → 重查 → 回滚 → 重查

## 动手完成

**07 环境 · 08 材料**　沿用第 2 次生成的练习库。

**09 分步实现**　在编辑器里新建 `mytracks/revoke.py`。写完后保存。

```python
import sqlite3
from scopes import listing

with sqlite3.connect("mytracks/policy.db") as db:
    old = listing(db, "mei")
    db.execute("UPDATE users SET role=? WHERE name=?", ("staff","mei"))
    print("旧列表", "A02" in old)
    print("新查询", "A02" in listing(db, "mei"))
    db.rollback()
    print("回滚", "A02" in listing(db, "mei"))
```

**11 完整示例 · 12 核对结果**　`python mytracks/revoke.py` 依次得到 True、False、True。

需要核对完整文件时打开 [本系列参考实现](mytracks/revoke.py)。链接包含本系列后续步骤。先以本课正文的代码为准。

## 停下来检查

**13 常见错误 · 14 故障排查**　第二个仍为 True，检查 UPDATE 是否命中了 mei，再看是否误打印了 old。

**15 企业应用**　当成对的业务更新须同时生效时，用同一事务。

**16 独立练习**　如果在 rollback 前加入 commit，最后一行会是什么？试完重新运行 seed.py。

<details>
<summary>17 参考解答</summary>

最后是 False。已提交变化不能靠本次回滚取消。

</details>

**18 验收标准**　合上正文，用自己的输入复做一次，再说清“能分别证明撤权生效与回滚生效”时每一步的依据。

---

[← DB 3 ｜ JOIN 用户和制度](DB-3.md) · [选主题](README.md) · [去下一次 · DB 5 ｜ 备份一份库，演练提交后误删 →](DB-5.md)
