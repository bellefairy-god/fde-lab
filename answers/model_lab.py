from vectors import cosine
from fusion import ranked

def neural_order(query, parts, embed):
    keys = list(parts)
    if not keys:
        return []
    texts = [query] + [parts[key] for key in keys]
    vectors = embed(texts)
    if len(vectors) != len(texts):
        raise ValueError("向量条数与输入不符")
    scores = {}
    for key, v in zip(keys, vectors[1:]):
        scores[key] = cosine(vectors[0], v)
    return ranked(scores)

def grounded(query, source, evidence, generate):
    if not source:
        return "", "证据不足"
    prompt = f"为问题摘录证据。只允许逐字返回完整原句，无法回答则返回证据不足。\n问题：{query}\n原句：{evidence}"
    draft = generate(prompt).strip()
    if draft != evidence:
        return "", "证据不足"
    return source, evidence
