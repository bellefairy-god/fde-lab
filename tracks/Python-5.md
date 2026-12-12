# Python 5 ｜ 交付一个能接收路径的命令行工具

## 先理解这一小步

**01 学习目标**　换一张表也能输出统计与隔离行

**02 前置知识**　完成前四次，能解释 good 和 bad 的来源。

**03 业务背景**　同事想把今天和明天的表交给同一个命令处理。

**04 基础概念 · 05 底层原理**　sys.argv 保存命令行参数。入口统一接收路径，错误时用非零退出码。

**06 技术流程**　命令参数 → 读取 → 清洗 → 统计 → 状态码

## 动手完成

**07 环境 · 08 材料**　沿用根目录和 [工单表](../data/tickets.csv)。保留前四次的 tickets.py。每段演示都在 if __name__ 检查里，直接运行 tickets.py 才会打印。这里导入函数，只负责执行入口。

**09 分步实现**　在编辑器里新建 `mytracks/cli.py`。写完后保存。

```python
import sys
from tickets import read_rows, clean, urgent

def main(path):
    good, bad = clean(read_rows(path))
    return {"valid": len(good), "urgent": urgent(good), "rejected": list(bad)}

if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("用法：python mytracks/cli.py 数据文件")
    try:
        print(main(sys.argv[1]))
    except (OSError, KeyError) as error:
        raise SystemExit(f"无法读取表格：{error}")
```

**11 完整示例 · 12 核对结果**　`python mytracks/cli.py data/tickets.csv` 输出 `{'valid': 6, 'urgent': 2, 'rejected': [8, 9, 10]}`。

需要核对完整文件时打开 [本系列参考实现](mytracks/cli.py)。链接包含本系列后续步骤。先以本课正文的代码为准。

## 停下来检查

**13 常见错误 · 14 故障排查**　无看板结果时，区分路径错误、列名错误和有效行真的为 0。

**15 企业应用**　交接时记录输入列、命令、错误退出和样例输出。

**16 独立练习**　传入不存在的文件。下一行执行 `echo $?`。

<details>
<summary>17 参考解答</summary>

应显示路径错误并退出 1。若报告 0，命令的调用者无法区分失败和成功。

</details>

**18 验收标准**　合上正文，用自己的输入复做一次，再说清“换一张表也能输出统计与隔离行”时每一步的依据。

---

[← Python 4 ｜ 隔离三条坏记录](Python-4.md) · [选主题](README.md)
