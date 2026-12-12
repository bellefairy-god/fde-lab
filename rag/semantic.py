from math import sqrt
from keyword_search import PUBLIC, ranked


AXES = [
    ("上海", "沪上"),
    ("北京", "京城"),
    ("住宿", "酒店", "旅馆", "宾馆"),
    ("发票", "票据"),
    ("年假", "带薪假"),
    ("补贴", "津贴"),
    ("开户", "开账户"),
    ("归还", "返还"),
]


def encode(text):
    values = []
    for family in AXES:
        present = any(word in text for word in family)
        values.append(int(present))
    return values


def cosine(a, b):
    dot = sum(x*y for x, y in zip(a, b, strict=True))
    length_a = sqrt(sum(x*x for x in a))
    length_b = sqrt(sum(y*y for y in b))
    if length_a == 0 or length_b == 0:
        return 0.0
    return dot / (length_a * length_b)


def vectors(query, passages):
    q = encode(query)
    scores = {}
    for key, text in passages.items():
        value = cosine(q, encode(text))
        if value > 0:
            scores[key] = value
    return scores


if __name__ == "__main__":
    q = "沪上旅馆"
    print(encode(q))
    scores = vectors(q, PUBLIC)
    for key in ranked(scores):
        print(key, round(scores[key], 3))
