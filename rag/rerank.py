import re
from keyword_search import PUBLIC
from semantic import encode
from hybrid import retrieve


def features(query, text):
    q = encode(query)
    d = encode(text)
    if q[2]:
        if sum(q[:2]) != 1 or q[:2] != d[:2] or not d[2]:
            return 0
        if re.search(r"每天[0-9]+元", text):
            return 3
        return 1
    for index in range(3, len(q)):
        if q[index] and d[index]:
            return 2
    return 0


def rerank(query, passages, candidates):
    def score(key):
        return features(query, passages[key])
    return sorted(candidates, key=score, reverse=True)


def select(query, passages, order):
    if not order or features(query, passages[order[0]]) < 2:
        return ""
    if encode(query)[2]:
        amounts = {passages[key] for key in order
                   if features(query, passages[key]) == 3}
        if len(amounts) != 1:
            return ""
    return order[0]


if __name__ == "__main__":
    for q in ["上海住宿限额", "沪上旅馆", "广州住宿"]:
        candidates = retrieve(q, PUBLIC)[2]
        order = rerank(q, PUBLIC, candidates)
        print(q, candidates, "→", order, "→", select(q, PUBLIC, order) or "拒答")
