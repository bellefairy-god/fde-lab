from math import sqrt

def cosine(a, b):
    if len(a) != len(b):
        raise ValueError("问题和索引的维度不同")
    size = sqrt(sum(x*x for x in a) * sum(y*y for y in b))
    return sum(x*y for x, y in zip(a,b,strict=True)) / size if size else 0.0

def ranked(query, documents, embed, expected_dim):
    labels, texts = list(documents), list(documents.values())
    vectors = embed([query, *texts])
    if len(vectors) != len(texts) + 1:
        raise ValueError("嵌入条数不同")
    if any(len(vector) != expected_dim for vector in vectors):
        raise ValueError("嵌入维度变化，旧索引需重建")
    scores = {key: cosine(vectors[0], vec)
              for key, vec in zip(labels, vectors[1:], strict=True)}
    return sorted(scores, key=scores.get, reverse=True)

def demo(texts):
    choices = {"沪上旅馆": [1,0], "上海住宿": [1,0], "员工年假": [0,1]}
    return [choices[text] for text in texts]

if __name__ == "__main__":
    docs = {"S":"上海住宿", "L":"员工年假"}
    print(ranked("沪上旅馆", docs, demo, 2))
    try:
        ranked("沪上旅馆", docs, demo, 3)
    except ValueError as error:
        print(error)
