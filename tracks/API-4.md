# API 4 ｜ 给提问接口添加身份验证

## 先理解这一小步

**01 学习目标**　能用同一请求比较 401 与 200

**02 前置知识**　会发 JSON POST，知道请求头和正文分开。

**03 业务背景**　客户端能伪造角色，服务必须自己判断调用者。

**04 基础概念 · 05 底层原理**　Bearer 是令牌传递格式。服务端比对令牌，再映射为课堂身份 lin。未配置与凭证错误分别报告。

**06 技术流程**　授权头 → 比对 → 服务端身份 → 返回

## 动手完成

**07 环境 · 08 材料**　使用 Python 3.12，从项目根目录运行。先停服务。设置 `export API_LAB_TOKEN=classroom-only` 后在同一窗口重启。只在本机使用这个示范值。

**09 分步实现**　在编辑器里打开并追加到末尾 `mytracks/web.py`。写完后保存。

```python
import os
import secrets
from fastapi import Header, HTTPException

def identify(header):
    token = os.getenv("API_LAB_TOKEN")
    if not token:
        raise HTTPException(503, "未配置令牌")
    if not secrets.compare_digest(header.encode(), ("Bearer " + token).encode()):
        raise HTTPException(401, "身份无效")
    return "lin"

@app.post("/protected")
def protected(body: Question, authorization: str = Header(default="")):
    return {"user": identify(authorization), "received": body.q}
```

**11 完整示例 · 12 核对结果**　把上课命令路径改成 /protected。无授权头为 401，添加 `-H 'Authorization: Bearer classroom-only'` 得 200。

需要核对完整文件时打开 [本系列参考实现](mytracks/web.py)。链接包含本系列后续步骤。先以本课正文的代码为准。

## 停下来检查

**13 常见错误 · 14 故障排查**　得到 503 时只查环境变量是否存在，别打印值。确认令牌设置发生在启动之前。

**15 企业应用**　记录失败码和请求编号，凭证不进入日志或 Git。

**16 独立练习**　正文增加 role=finance 后还能通过吗？

<details>
<summary>17 参考解答</summary>

会返回 422。正文 schema 只接受 q。真实服务从受信登录上下文映射用户。

</details>

**18 验收标准**　合上正文，用自己的输入复做一次，再说清“能用同一请求比较 401 与 200”时每一步的依据。

---

[← API 3 ｜ 传一个问题并触发输入校验](API-3.md) · [选主题](README.md) · [去下一次 · API 5 ｜ 把受保护的接口接到检索器 →](API-5.md)
