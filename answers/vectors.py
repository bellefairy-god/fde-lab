import math

def cosine(left, right):
    if len(left) != len(right):
        raise ValueError("两边坐标数不一致")
    dot = 0
    for x, y in zip(left, right):
        dot += x * y
    norm_a = math.sqrt(sum(x*x for x in left))
    norm_b = math.sqrt(sum(y*y for y in right))
    if norm_a == 0 or norm_b == 0:
        return 0.0
    return dot / (norm_a * norm_b)

if __name__ == "__main__":
    q = [1,0,1]
    for v in ([0,1,1], [2,0,2], [0,0,0]):
        print(round(cosine(q, v), 4))

from collections import Counter
from tokens import pairs

def vector_scores(query, parts):
    words = set(pairs(query))
    for text in parts.values():
        words.update(pairs(text))
    vocab = sorted(words)

    def encode(text):
        counts = Counter(pairs(text))
        return [counts[w] for w in vocab]

    question = encode(query)
    result = {}
    for key, text in parts.items():
        score = cosine(question, encode(text))
        if score > 0:
            result[key] = score
    return result
