# FDE Lab ｜ 从一张工单到企业知识库

**中文 · Python 3.12 · 12 个学习单元 · 前八课无需 GPU、账号或付费 API**

上海出差能报多少？甲公司每天 600 元，乙公司 800 元，旧制度写着 400 元。财务补贴另有权限。如果机器人只给了一个数字，你凭什么相信它？

这套课沿着同一个问题，从清洗 CSV 到查证据、做拒答、撤销权限、验证部署。所有组织、政策和结果样本均为虚构。可在本机反复破坏和恢复。

[学习路线](路线.md)　·　[下载 XMind 双图](路线.xmind?raw=true)　·　[旧讲义编号对照](对照.md)　·　[技术依据与边界](参考.md)

## 第一次运行

新手先读 [01 环境与文件](lessons/01.md)。已有 Python 3.12 的同学在终端执行以下命令。已解压下载包时直接进入含 lab.py 的目录，跳过前两行。

```bash
git clone https://github.com/bellefairy-god/fde-lab.git
cd fde-lab
python3 -m venv .venv
source .venv/bin/activate
python tickets.py
python lab.py lin 上海住宿
python evaluate.py
python -m unittest -v
```

应看到 6 条有效工单、A01.1、600 元、18/18。纯标准库环境会跳过 HTTP 测试，第 9 课安装依赖后再跑。Windows PowerShell 用 `py -3.12 -m venv .venv` 和 `.\.venv\Scripts\Activate.ps1`。其余终端示例按 macOS/Linux 编写。

## 先选一个入口

|你想解决的问题|从这里开始|
|---|---|
|看不懂一段 Python|[读第一行数据](lessons/01.md) → [写统计函数](lessons/02.md)|
|知道 RAG 概念，没亲手做过|[SQL 与权限](lessons/04.md) → [切片与 BM25](lessons/05.md) → [向量融合](lessons/06.md)|
|想知道错误答案怎么混过测试|[评测与反例](lessons/07.md) → [审批规则](lessons/08.md)|
|想部署到本地|[HTTP](lessons/09.md) → [本地模型](lessons/10.md) → [容器](lessons/11.md) → [恢复与交接](lessons/12.md)|

默认路径使用字符二元组向量和原文摘录，便于逐步算出答案。第 10 课另接本机 Ollama。教学服务只读，单一身份，勿直接对公网开放。没有在线支付、真实理赔或自动审批功能。

## 实战加练与复验

- [PostgreSQL 查询计划、撤权缓存、人工审批](lessons/extensions.md)
- [从错误到修正的测试记录](验证.md)
- 安装 `python -m pip install -r requirements.txt` 后运行 `sh check.sh`。中途的一次 16/18 是主动引入的故障，最后应回到 18/18。Docker 与真实模型分别按第 11、10 课验证。
