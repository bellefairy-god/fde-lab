# API 5 ｜ 把受保护的接口接到检索器

## 先理解这一小步

**01 学习目标**　用 HTTP 验证允许与拒答两种结果

**02 前置知识**　完成 API 第四次。先做 R6，或使用教材参考实现 [rag](../rag/)。

**03 业务背景**　前端需要拿到原句与来源，不能收到内部候选列表。

**04 基础概念 · 05 底层原理**　路由调用函数而不是重复写业务逻辑。通过 PYTHONPATH 让解释器找到先写好的检索器。

**06 技术流程**　身份 → 可读片段 → 排序 → 原句与引用

## 动手完成

**07 环境 · 08 材料**　使用 Python 3.12，从项目根目录运行。把原来的启动命令前加 `PYTHONPATH=rag`。模型和企业登录的完整组合见 [R8](../lessons/R8.md)。

**09 分步实现**　在编辑器里打开并追加到末尾 `mytracks/web.py`。写完后保存。

```python
from access import load, search

@app.post("/ask")
def ask_policy(body: Question, authorization: str = Header(default="")):
    name = identify(authorization)
    people, docs = load()
    result = search(name, body.q, people, docs)
    return {"answer": result["answer"], "source": result["source"]}
```

**11 完整示例 · 12 核对结果**　向 /ask 发送同一个有效令牌。上海住宿应得 A01.1。财务补贴应得证据不足，来源为空。完成后停服务并 unset API_LAB_TOKEN。

需要核对完整文件时打开 [本系列参考实现](mytracks/web.py)。链接包含本系列后续步骤。先以本课正文的代码为准。

## 停下来检查

**13 常见错误 · 14 故障排查**　导入 access 报错，核对是否从根目录启动和设置 PYTHONPATH。健康正常但问答错误，先用 `python rag/access.py` 对照。

**15 企业应用**　用只返回必要数据的接口契约交付，结合 R7 评测一起验收。

**16 独立练习**　再发广州住宿和带伪造用户的正文。

<details>
<summary>17 参考解答</summary>

广州是 200 业务拒答，伪造用户字段是 422。两者应分开记录。

</details>

**18 验收标准**　合上正文，用自己的输入复做一次，再说清“用 HTTP 验证允许与拒答两种结果”时每一步的依据。

---

[← API 4 ｜ 给提问接口添加身份验证](API-4.md) · [选主题](README.md)
