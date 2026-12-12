from math import sqrt

QUERY = [(1.0, 0.0), (0.0, 1.0)]
DOCUMENTS = {"单主题": [(1.0, 0.0), (1.0, 0.0)],
             "双主题": [(1.0, 0.0), (0.0, 1.0)]}

def dot(left, right):
    return sum(a*b for a, b in zip(left, right, strict=True))

def average(vectors):
    return [sum(axis) / len(vectors) for axis in zip(*vectors, strict=True)]

def cosine(left, right):
    scale = sqrt(dot(left, left) * dot(right, right))
    return dot(left, right) / scale if scale else 0.0

def maxsim(query, document):
    if not query or not document:
        return 0.0
    return sum(max(dot(q, d) for d in document) for q in query)

if __name__ == "__main__":
    for key, document in DOCUMENTS.items():
        print(key, "平均余弦", round(cosine(average(QUERY), average(document)), 3),
              "MaxSim", maxsim(QUERY, document))
    assert maxsim(QUERY, DOCUMENTS["双主题"]) == 2
    assert maxsim(QUERY, []) == 0
