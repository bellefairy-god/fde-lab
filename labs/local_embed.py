import json
from urllib.request import Request, urlopen
from embedding import ranked

def embed(texts):
    body = json.dumps({"model": "embeddinggemma", "input": texts}).encode()
    request = Request("http://127.0.0.1:11434/api/embed", body,
                      {"Content-Type": "application/json"})
    with urlopen(request, timeout=120) as response:
        return json.load(response)["embeddings"]

if __name__ == "__main__":
    docs = {"S":"上海出差住宿限额每天600元", "L":"员工年假提前三天申请"}
    dimension = len(embed(["维度检查"])[0])
    print("模型 embeddinggemma，维度", dimension)
    print("排序", ranked("沪上旅馆", docs, embed, dimension))
