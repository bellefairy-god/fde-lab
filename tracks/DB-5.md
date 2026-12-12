# DB 5 ｜ 备份一份库，演练提交后误删

## 先理解这一小步

**01 学习目标**　能从备份恢复并复测两类身份

**02 前置知识**　会提交、回滚和查权限。

**03 业务背景**　发布后误删条款，需要回到删除前并证明各身份仍正常。

**04 基础概念 · 05 底层原理**　backup 将源库当前状态复制到目标连接。完整性检查关注库结构，业务测试关注合同约定。

**06 技术流程**　隔离副本 → 备份 → 提交删除 → 恢复 → 检验

## 动手完成

**07 环境 · 08 材料**　先重跑 seed.py。代码仅在内存副本演练删除，不更改持久化练习库。

**09 分步实现**　在编辑器里新建 `mytracks/restore.py`。写完后保存。

```python
import sqlite3
from scopes import listing

with sqlite3.connect("mytracks/policy.db") as source:
    before = sqlite3.connect(":memory:")
    trial = sqlite3.connect(":memory:")
    source.backup(before)
    before.backup(trial)
    trial.execute("DELETE FROM docs WHERE id=?", ("A04",))
    trial.commit()
    trial.rollback()
    print("提交删除后", "A04" in listing(trial, "lin"))
    before.backup(trial)
    print("恢复后", "A04" in listing(trial, "lin"))
    print("结构", trial.execute("PRAGMA integrity_check").fetchone())
    print("跨公司检查", "A04" in listing(trial, "bo"))
    trial.close()
    before.close()
```

**11 完整示例 · 12 核对结果**　`python mytracks/restore.py` 依次 False、True、('ok',)、False。

需要核对完整文件时打开 [本系列参考实现](mytracks/restore.py)。链接包含本系列后续步骤。先以本课正文的代码为准。

## 停下来检查

**13 常见错误 · 14 故障排查**　恢复后依然缺失，检查 backup 调用中点号左边是不是备份源。

**15 企业应用**　记录备份时点、恢复耗时和当前授权版本。

**16 独立练习**　若备份早于 mei 调岗，恢复后要补哪个检查？

<details>
<summary>17 参考解答</summary>

在隔离库同步最新调岗信息，复测 mei 不含 A02，再交接。

</details>

**18 验收标准**　合上正文，用自己的输入复做一次，再说清“能从备份恢复并复测两类身份”时每一步的依据。

---

[← DB 4 ｜ 用事务验证调岗和回滚](DB-4.md) · [选主题](README.md)
