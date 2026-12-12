"""Optional localhost model adapter. The executor still controls all actions."""
import json
from urllib.request import Request, urlopen
from agent import run

TOOLS = [{
    "type": "function",
    "function": {
        "name": name,
        "description": description,
        "parameters": {
            "type": "object", "properties": {"ticket": {"type": "integer"}},
            "required": ["ticket"], "additionalProperties": False,
        },
    },
} for name, description in [
    ("lookup", "Read a synthetic ticket by id"),
    ("make_draft", "Propose a draft for a synthetic ticket, subject to approval"),
]]

def plans(message):
    for call in message.get("tool_calls", []):
        function = call.get("function", {})
        args = function.get("arguments")
        if not isinstance(args, dict) or set(args) != {"ticket"}:
            yield "{}"  # Let the same executor reject malformed proposals.
        else:
            yield json.dumps({"tool": function.get("name"), "ticket": args["ticket"]})

def ask_model():
    data = {
        "model": "qwen2.5:3b", "stream": False, "tools": TOOLS,
        "messages": [{"role":"user","content":"为虚构工单 1 提出创建草稿的工具调用。"}],
    }
    request = Request("http://127.0.0.1:11434/api/chat", json.dumps(data).encode(),
                      {"Content-Type": "application/json"})
    with urlopen(request, timeout=120) as response:
        return json.load(response)["message"]

if __name__ == "__main__":
    message = ask_model()
    drafts = {}
    trace = run(plans(message), {1: "发票抬头错误"}, set(), drafts)
    print(trace or "模型本轮未提出工具调用")
    assert not drafts
