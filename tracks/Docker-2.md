# Docker 2 ｜ 为离线环境下载依赖

## 先理解这一小步

**01 学习目标**　能得到一套同架构 wheel 文件

**02 前置知识**　完成容器路径练习，有联网准备机。

**03 业务背景**　内网构建不能临时从 PyPI 安装。

**04 基础概念 · 05 底层原理**　wheel 是已打包的依赖。Python、操作系统和 CPU 架构需匹配。在 Linux 目标容器里准备可避免使用 Mac 的二进制包。

**06 技术流程**　锁定清单 → 目标环境 → 下载 → 核对

## 动手完成

**07 环境 · 08 材料**　requirements.txt 和联网 Docker。**09 分步 · 10 讲解**　把清单只读挂载，下载到另一份可写挂载。目标机也要运行对应架构。
```bash
mkdir -p wheels
docker run --rm -v "$PWD/wheels:/pkg" -v "$PWD/requirements.txt:/requirements.txt:ro" python:3.12-slim python -m pip download --only-binary=:all: -r /requirements.txt -d /pkg
ls wheels
```

**11 完整示例 · 12 核对结果**　能看到 fastapi、uvicorn 与 pydantic_core 等 whl。

## 停下来检查

**13 常见错误 · 14 故障排查**　证书失败时查受信证书链，或在匹配目标系统的受控准备机下载。不关闭 TLS 验证。

**15 企业应用**　将依赖清单和构建输入一起存档。

**16 独立练习**　检查 pydantic_core 文件名里面的平台标签。

<details>
<summary>17 参考解答</summary>

x86_64 与 aarch64 必须匹配目标容器 CPU。纯 Python 包常标 py3-none-any。

</details>

**18 验收标准**　合上正文，用自己的输入复做一次，再说清“能得到一套同架构 wheel 文件”时每一步的依据。

---

[← Docker 1 ｜ 找到宿主环境和容器环境](Docker-1.md) · [选主题](README.md) · [去下一次 · Docker 3 ｜ 逐行构建知识库镜像 →](Docker-3.md)
