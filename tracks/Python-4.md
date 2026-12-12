# Python 4 ｜ 隔离三条坏记录

## 先理解这一小步

**01 学习目标**　能核对哪三行被隔离

**02 前置知识**　会读字典、写函数和循环。

**03 业务背景**　表里有重复编号和不完整字段。

**04 基础概念 · 05 底层原理**　set 保存见过的有效编号。continue 跳过本轮，enumerate 从第 2 行标注记录位置。

**06 技术流程**　读记录 → 校验 → 阻止重复 → 隔离 → 统计

## 动手完成

**07 环境 · 08 材料**　沿用工单表。先手工查第 8、9、10 行。

**09 分步实现**　在编辑器里打开并追加到末尾 `mytracks/tickets.py`。写完后保存。

```python
def clean(items):
    good, bad, seen = [], {}, set()
    for number, row in enumerate(items, 2):
        key = row["id"]
        if not key or key in seen:
            bad[number] = "编号异常"
        elif row["severity"] not in ("sev1", "sev2", "sev3"):
            bad[number] = "等级异常"
        elif row["status"] not in ("open", "closed"):
            bad[number] = "状态异常"
        elif not row["minutes_open"].isdecimal():
            bad[number] = "分钟数异常"
        else:
            seen.add(key)
            good.append(row)
    return good, bad

if __name__ == "__main__":
    good, bad = clean(rows)
    print("通过", len(good), "隔离", bad)
```

**11 完整示例 · 12 核对结果**　运行后应有 6 条通过，8、9、10 行被隔离。此版只报告每行第一个错误。

需要核对完整文件时打开 [本系列参考实现](mytracks/tickets.py)。链接包含本系列后续步骤。先以本课正文的代码为准。

## 停下来检查

**13 常见错误 · 14 故障排查**　大量记录误判重复，查看 seen.add 是否发生在通过校验之后。

**15 企业应用**　把隔离原因和原始记录位置交还数据负责人。

**16 独立练习**　如果把一行坏数据修成有效记录，如何证明读入总数没有被悄悄改变？

<details>
<summary>17 参考解答</summary>

加 `assert len(good) + len(bad) == len(rows)`，再核对是哪一个行号从 bad 消失。

</details>

**18 验收标准**　合上正文，用自己的输入复做一次，再说清“能核对哪三行被隔离”时每一步的依据。

---

[← Python 3 ｜ 写一个能重复调用的统计函数](Python-3.md) · [选主题](README.md) · [去下一次 · Python 5 ｜ 交付一个能接收路径的命令行工具 →](Python-5.md)
