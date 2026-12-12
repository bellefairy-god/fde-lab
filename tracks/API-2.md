# API 2 ｜ 启动自己的 FastAPI 应用

## 先理解这一小步

**01 学习目标**　能从空白文件写出健康路由

**02 前置知识**　能区分 200、404 与连接失败。

**03 业务背景**　上线检查需要单独问服务是否存活。

**04 基础概念 · 05 底层原理**　FastAPI 将方法与路径映射到函数，Uvicorn 监听端口，字典自动转成 JSON。

**06 技术流程**　GET → 装饰器路由 → 字典 → JSON

## 动手完成

**07 环境 · 08 材料**　使用 Python 3.12，从项目根目录运行。执行 `mkdir -p mytracks` 与 `python -m pip install -r requirements.txt`。使用根目录的锁定依赖。

**09 分步实现**　在编辑器里新建 `mytracks/web.py`。写完后保存。

```python
from fastapi import FastAPI

app = FastAPI()

@app.get("/health")
def health():
    return {"ready": True}
```

**11 完整示例 · 12 核对结果**　`python -m uvicorn web:app --app-dir mytracks --host 127.0.0.1 --port 8042`。另开终端执行 `curl -i http://127.0.0.1:8042/health`，看到 200 与 ready。改代码前在服务终端按 Control+C。

需要核对完整文件时打开 [本系列参考实现](mytracks/web.py)。链接包含本系列后续步骤。先以本课正文的代码为准。

## 停下来检查

**13 常见错误 · 14 故障排查**　No module named fastapi 时核对 python -m pip --version 和虚拟环境。

**15 企业应用**　生产环境就绪探针还要检测数据和必要依赖。

**16 独立练习**　请求 /docs，找到 GET /health。尝试将路由改名为 /ready。

<details>
<summary>17 参考解答</summary>

/health 改名后返回 404，/ready 返回 JSON。还原路由供后面使用。

</details>

**18 验收标准**　合上正文，用自己的输入复做一次，再说清“能从空白文件写出健康路由”时每一步的依据。

---

[← API 1 ｜ 先看懂一次 HTTP 往返](API-1.md) · [选主题](README.md) · [去下一次 · API 3 ｜ 传一个问题并触发输入校验 →](API-3.md)
