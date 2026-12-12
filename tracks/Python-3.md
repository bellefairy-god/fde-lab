# Python 3 ｜ 写一个能重复调用的统计函数

## 先理解这一小步

**01 学习目标**　能逐行解释 2 从哪里来

**02 前置知识**　已经获得列表 rows。

**03 业务背景**　客服只关心未关闭的一级工单。

**04 基础概念 · 05 底层原理**　def 记下步骤。for 逐条读取，if 检查两个条件，return 将总数交还调用方。

**06 技术流程**　列表 → 循环 → 条件 → 加一 → 返回

## 动手完成

**07 环境 · 08 材料**　沿用上次环境与工单。先手工圈出编号 1、5，核对 3 为什么没算进来。

**09 分步实现**　在编辑器里打开并追加到末尾 `mytracks/tickets.py`。写完后保存。

```python
def urgent(items):
    total = 0
    for row in items:
        if row["severity"] == "sev1" and row["status"] == "open":
            total += 1
    return total

if __name__ == "__main__":
    print("紧急", urgent(rows))
```

**11 完整示例 · 12 核对结果**　运行后最后一行是 `紧急 2`。

需要核对完整文件时打开 [本系列参考实现](mytracks/tickets.py)。链接包含本系列后续步骤。先以本课正文的代码为准。

## 停下来检查

**13 常见错误 · 14 故障排查**　总计总是 0 或 1，检查 total 是否在循环前初始化、return 是否在循环外。

**15 企业应用**　写清楚“一级待办”的过滤口径，特别是已关闭工单如何处理。

**16 独立练习**　加一个人工样本，severity 为 sev1、status 为 closed，函数会变化吗？

<details>
<summary>17 参考解答</summary>

`print(urgent(rows + [{"severity":"sev1","status":"closed"}]))` 仍为 2。

</details>

**18 验收标准**　合上正文，用自己的输入复做一次，再说清“能逐行解释 2 从哪里来”时每一步的依据。

---

[← Python 2 ｜ 打开表格，读到第 2 条记录](Python-2.md) · [选主题](README.md) · [去下一次 · Python 4 ｜ 隔离三条坏记录 →](Python-4.md)
