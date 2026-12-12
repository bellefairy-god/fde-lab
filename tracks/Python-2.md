# Python 2 ｜ 打开表格，读到第 2 条记录

## 先理解这一小步

**01 学习目标**　能从文件取第二条工单字段

**02 前置知识**　已保存第一次的 tickets.py。

**03 业务背景**　客服明天还会发新 CSV，脚本需要读取文件。

**04 基础概念 · 05 底层原理**　CSV 首行提供列名，DictReader 依次产生字典，list 保留顺序。with 在离开缩进块时关闭文件。

**06 技术流程**　CSV → 记录列表 → 取下标 → 取字段

## 动手完成

**07 环境 · 08 输入**　根目录有 [tickets.csv](../data/tickets.csv)。在终端执行 `head -n 3 data/tickets.csv`，先认出 id 与 minutes_open。

**09 分步实现**　在编辑器里打开并追加到末尾 `mytracks/tickets.py`。写完后保存。

```python
import csv

def read_rows(path):
    with open(path, encoding="utf-8-sig", newline="") as file:
        return list(csv.DictReader(file))

if __name__ == "__main__":
    rows = read_rows("data/tickets.csv")
    print(len(rows), rows[1]["summary"], rows[1]["minutes_open"])
```

**11 完整示例 · 12 核对结果**　执行 `python mytracks/tickets.py`，最后一行是 `9 发票 15`。下标 1 取第二条。

需要核对完整文件时打开 [本系列参考实现](mytracks/tickets.py)。链接包含本系列后续步骤。先以本课正文的代码为准。

## 停下来检查

**13 常见错误 · 14 故障排查**　若文件找不到，先执行 pwd 和 ls data，确认没有 cd 到 mytracks。

**15 企业应用**　保留文件来源和版本，读取时声明编码。

**16 独立练习**　显示第四条工单的主题和分钟数。

<details>
<summary>17 参考解答</summary>

用 `rows[3]`，得到年假和 45。

</details>

**18 验收标准**　合上正文，用自己的输入复做一次，再说清“能从文件取第二条工单字段”时每一步的依据。

---

[← Python 1 ｜ 同样的 60，为什么算成 6060？](Python-1.md) · [选主题](README.md) · [去下一次 · Python 3 ｜ 写一个能重复调用的统计函数 →](Python-3.md)
