import json
import sys
from urllib.request import Request, urlopen
from store import make_db, allowed
from pieces import split_docs
from safe import answer
from model_lab import neural_order, grounded

def post(route, payload):
    data = json.dumps(payload).encode("utf-8")
    req = Request("http://127.0.0.1:11434/api/" + route, data=data,
                  headers={"Content-Type":"application/json"})
    with urlopen(req, timeout=120) as response:
        return json.load(response)

def embed(texts):
    return post("embed", {"model":"embeddinggemma", "input":texts})["embeddings"]

def generate(prompt):
    payload = {"model":"qwen2.5:0.5b", "prompt":prompt, "stream":False}
    return post("generate", payload)["response"]

if __name__ == "__main__":
    db = make_db()
    q = sys.argv[1] if len(sys.argv) > 1 else "上海住宿"
    parts = split_docs(allowed(db, "lin"))
    print("向量观察", neural_order(q, parts, embed)[:3])
    key, evidence = answer(db, "lin", q)
    print("规则证据", key, evidence)
    print("最终结果", grounded(q, key, evidence, generate))
    db.close()
