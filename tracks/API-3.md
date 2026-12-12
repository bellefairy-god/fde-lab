# API 3 ｜ 传一个问题并触发输入校验

## 先理解这一小步

**01 学习目标**　能解释 POST 正文怎么变成 Python 对象

**02 前置知识**　已完成健康路由。

**03 业务背景**　调用者可能忘填、传错类型或夹带角色字段。

**04 基础概念 · 05 底层原理**　BaseModel 定义正文结构，Field 限长度。禁止多余字段，让调用方尽早发现拼写错。

**06 技术流程**　JSON → Pydantic → body.q → JSON

## 动手完成

**07 环境 · 08 材料**　使用 Python 3.12，从项目根目录运行。继续用 web.py。用 curl 的 -d 发送 JSON 字符串，请求头指明内容类型。

**09 分步实现**　在编辑器里打开并追加到末尾 `mytracks/web.py`。写完后保存。

```python
from pydantic import BaseModel, ConfigDict, Field

class Question(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)
    q: str = Field(min_length=1, max_length=120)

@app.post("/echo")
def echo(body: Question):
    return {"received": body.q}
```

**11 完整示例 · 12 核对结果**　重启后执行 `curl -i http://127.0.0.1:8042/echo -H 'Content-Type: application/json' -d '{"q":" 上海住宿 "}'`，得到 200 与去空格的问句。

需要核对完整文件时打开 [本系列参考实现](mytracks/web.py)。链接包含本系列后续步骤。先以本课正文的代码为准。

## 停下来检查

**13 常见错误 · 14 故障排查**　405 说明路径存在但方法不对，检查是否忘了 -d。422 时看返回的 detail 字段。

**15 企业应用**　大小限制与类型检查都放在边界。

**16 独立练习**　发 q 为三个空格，再发附带 user 的 JSON。

<details>
<summary>17 参考解答</summary>

两者 422。第一项去空格后长度不足，第二项不是允许的字段。

</details>

**18 验收标准**　合上正文，用自己的输入复做一次，再说清“能解释 POST 正文怎么变成 Python 对象”时每一步的依据。

---

[← API 2 ｜ 启动自己的 FastAPI 应用](API-2.md) · [选主题](README.md) · [去下一次 · API 4 ｜ 给提问接口添加身份验证 →](API-4.md)
