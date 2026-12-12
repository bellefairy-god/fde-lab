# Docker 3 ｜ 逐行构建知识库镜像

## 先理解这一小步

**01 学习目标**　能构建镜像并在无网进程中导入业务代码

**02 前置知识**　已有基础镜像、依赖包和 data。

**03 业务背景**　交付物必须能在不访问公网的情况下构建。

**04 基础概念 · 05 底层原理**　FROM 提供解释器，COPY 设置文件，挂载仅在构建步骤可见。--no-index 强制使用准备好的本地包。

**06 技术流程**　基础镜像 → 安装依赖 → 放入代码 → 检查

## 动手完成

**07 环境 · 08 材料**　打开 [配方](../rag/Dockerfile) 和 [R8 第六节](../lessons/R8.md)。**09 分步 · 10 讲解**　先用受控参考实现做一个镜像，再尝试用自己写的 myrag。构建步骤禁网络，运行测试也禁网络。
```bash
docker build --network=none -f rag/Dockerfile -t fde-rag:1 .
docker run --rm --network none fde-rag:1 python -c 'import server; print(server.app.title)'
```

**11 完整示例 · 12 核对结果**　输出制度知识库 · 教学版。

## 停下来检查

**13 常见错误 · 14 故障排查**　找不到 /wheels 时检查位置及 Dockerfile.dockerignore。

**15 企业应用**　使用明确镜像版本和构建日志。

**16 独立练习**　在另一张试验标签上构建，看看改一个 Python 文件时哪些层能复用。

<details>
<summary>17 参考解答</summary>

依赖清单未改时通常复用安装层，代码 COPY 层重建。

</details>

**18 验收标准**　合上正文，用自己的输入复做一次，再说清“能构建镜像并在无网进程中导入业务代码”时每一步的依据。

---

[← Docker 2 ｜ 为离线环境下载依赖](Docker-2.md) · [选主题](README.md) · [去下一次 · Docker 4 ｜ 复现一次‘镜像能启动，业务不能用’ →](Docker-4.md)
