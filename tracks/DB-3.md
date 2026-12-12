# DB 3 ｜ JOIN 用户和制度

## 先理解这一小步

**01 学习目标**　能用同一条查询验证 3 类身份

**02 前置知识**　已有 mytracks/policy.db。

**03 业务背景**　A 与 B 都有上海制度，一个问题要按登录身份分到对应租户。

**04 基础概念 · 05 底层原理**　JOIN 先按 tenant 配对。WHERE 查当前用户、有效文档与允许角色。括号确保角色逻辑在租户范围内。

**06 技术流程**　用户 → 公司 → 有效文件 → 角色交集

## 动手完成

**07 环境 · 08 材料**　先运行上次 seed.py。先在纸上写下 lin 为什么看不到 A02。

**09 分步实现**　在编辑器里新建 `mytracks/scopes.py`。写完后保存。

```python
import sqlite3

def listing(db, name):
    query = """
    SELECT d.id FROM docs d JOIN users u ON d.tenant=u.tenant
    WHERE u.name=? AND d.active=1 AND (d.role='all' OR d.role=u.role)
    ORDER BY d.id
    """
    return [row[0] for row in db.execute(query, (name,))]

if __name__ == "__main__":
    with sqlite3.connect("mytracks/policy.db") as db:
        for user in ("lin", "mei", "bo", "ghost"):
            print(user, listing(db, user))
```

**11 完整示例 · 12 核对结果**　`python mytracks/scopes.py`，四人的列表分别有 5、6、4、0 项，仅 mei 看见 A02。

需要核对完整文件时打开 [本系列参考实现](mytracks/scopes.py)。链接包含本系列后续步骤。先以本课正文的代码为准。

## 停下来检查

**13 常见错误 · 14 故障排查**　若 bo 查不到任何项，先只测 ON 和 u.name，数中间行，再恢复 role 条件。

**15 企业应用**　身份从已认证会话读取，查询使用绑定参数。

**16 独立练习**　去掉 active 条件会新增哪个编号？试验后恢复。

<details>
<summary>17 参考解答</summary>

A 普通员工多出 A00。旧版也有金额，因此要校验有效性。

</details>

**18 验收标准**　合上正文，用自己的输入复做一次，再说清“能用同一条查询验证 3 类身份”时每一步的依据。

---

[← DB 2 ｜ 建持久化表并导入 12 份制度](DB-2.md) · [选主题](README.md) · [去下一次 · DB 4 ｜ 用事务验证调岗和回滚 →](DB-4.md)
