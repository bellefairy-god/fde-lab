import math
from collections import Counter
from tokens import pairs

def idf(n, df):
    return math.log(1 + (n - df + 0.5) / (df + 0.5))

if __name__ == "__main__":
    print(round(idf(6, 1), 4), round(idf(6, 2), 4))
    counts = Counter(pairs("住宿住宿"))
    print(counts["住宿"], counts["上海"], counts.total())

def bm25(query, parts, k1=1.2, b=0.75):
    counts = {}
    for key, text in parts.items():
        counts[key] = Counter(pairs(text))
    n = len(counts)
    if n == 0:
        return {}
    avg = sum(c.total() for c in counts.values()) / n
    if avg == 0:
        return {}
    scores = Counter()
    for term in dict.fromkeys(pairs(query)):
        df = sum(term in c for c in counts.values())
        for key, c in counts.items():
            tf = c[term]
            if tf == 0:
                continue
            length = c.total()
            denominator = tf + k1 * (1 - b + b * length / avg)
            scores[key] += idf(n, df) * tf * (k1 + 1) / denominator
    return dict(scores)
