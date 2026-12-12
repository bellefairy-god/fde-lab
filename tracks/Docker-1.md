# Docker 1 ｜ 找到宿主环境和容器环境

## 先理解这一小步

**01 学习目标**　能说出同一个文件怎样从容器里读到

**02 前置知识**　可打开 Mac 终端，安装并启动 Docker Desktop。

**03 业务背景**　同事的环境版本和你不一样。

**04 基础概念 · 05 底层原理**　镜像保存文件与启动命令，容器是运行中的进程。容器路径独立，挂载才会映射主机目录。

**06 技术流程**　宿主文件 → 只读挂载 → 容器程序

## 动手完成

**07 环境 · 08 材料**　从项目根目录运行，使用公开的 data。**09 分步 · 10 讲解**　docker version 确认服务端，再取基础镜像。-v 左边是主机，右边是容器。
```bash
docker version
docker pull python:3.12-slim
docker run --rm -v "$PWD/data:/lab:ro" python:3.12-slim python -c 'from pathlib import Path; print(Path("/lab/tickets.csv").read_text().splitlines()[0])'
```

**11 完整示例 · 12 核对结果**　容器打印含 minutes_open 的 CSV 表头。

## 停下来检查

**13 常见错误 · 14 故障排查**　挂载错误时先执行 pwd，确认在项目根目录。

**15 企业应用**　先写明输入资产、架构和版本。

**16 独立练习**　去掉挂载选项，为什么读不到？

<details>
<summary>17 参考解答</summary>

镜像本身没有这份 CSV，挂载才把它提供给进程。

</details>

**18 验收标准**　合上正文，用自己的输入复做一次，再说清“能说出同一个文件怎样从容器里读到”时每一步的依据。

---

[选主题](README.md) · [去下一次 · Docker 2 ｜ 为离线环境下载依赖 →](Docker-2.md)
