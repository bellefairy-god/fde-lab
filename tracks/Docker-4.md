# Docker 4 ｜ 复现一次‘镜像能启动，业务不能用’

## 先理解这一小步

**01 学习目标**　能用日志区分依赖、文件、端口

**02 前置知识**　镜像构建完成，学习过 API 3。

**03 业务背景**　交付到新机时忘了挂载制度文件。

**04 基础概念 · 05 底层原理**　容器进程存活和应用就绪是两项检查。日志中的读取错误要对照容器路径。

**06 技术流程**　启动无数据 → 查看容器 → 复现 → 加挂载

## 动手完成

**07 环境 · 08 材料**　使用 fde-rag:1 与 data/rag_rules.csv。**09 分步 · 10 解释**　不提供 data 挂载，直接运行下列诊断命令。随后用相同入口追加只读挂载。两次都禁网络。
```bash
docker run --rm --network none fde-rag:1 python -c 'from access import load; print(len(load()[1]))'
docker run --rm --network none -v "$PWD/data:/app/data:ro" fde-rag:1 python -c 'from access import load; print(len(load()[1]))'
```

**11 完整示例 · 12 核对结果**　第一次 FileNotFoundError，第二次 13。

## 停下来检查

**13 常见错误 · 14 故障排查**　挂载后 PermissionError 时核对容器 UID、文件可读及父目录可进入。

**15 企业应用**　日志应能让值班人区分启动、就绪和错误规则。

**16 独立练习**　挂载错到 /lab 会怎样？

<details>
<summary>17 参考解答</summary>

代码读取 /app/data，还是找不到文件。查看镜像 WORKDIR。

</details>

**18 验收标准**　合上正文，用自己的输入复做一次，再说清“能用日志区分依赖、文件、端口”时每一步的依据。

---

[← Docker 3 ｜ 逐行构建知识库镜像](Docker-3.md) · [选主题](README.md) · [去下一次 · Docker 5 ｜ 做一次离线接收和回滚演练 →](Docker-5.md)
