import json
import os
from urllib.request import Request, urlopen
from semantic import cosine


def post(route, body):
    host = os.getenv("OLLAMA_URL", "http://127.0.0.1:11434")
    request = Request(host + "/api/" + route, json.dumps(body).encode(),
                      {"Content-Type": "application/json"})
    with urlopen(request, timeout=120) as response:
        return json.load(response)


def embed_scores(query, passages):
    if not passages:
        return {}
    keys = list(passages)
    texts = [query] + [passages[key] for key in keys]
    data = post("embed", {"model": "embeddinggemma", "input": texts})
    values = data["embeddings"]
    if len(values) != len(texts):
        raise ValueError("嵌入数量有误")
    return {key: cosine(values[0], vector)
            for key, vector in zip(keys, values[1:], strict=True)}


def generate(question, evidence):
    prompt = f"只用原句答题，仅返回完整原句或证据不足。问题：{question}。原句：{evidence}"
    result = post("generate", {"model": "qwen2.5:0.5b", "prompt": prompt,
                               "stream": False})
    return result["response"].strip()


if __name__ == "__main__":
    from keyword_search import PUBLIC, ranked
    print(ranked(embed_scores("沪上旅馆", PUBLIC)))
