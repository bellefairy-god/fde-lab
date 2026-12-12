from fixtures import passages
from keyword_search import keyword, ranked

CONTEXT = {"A10.1": "上海差旅住宿限额", "A10.2": "上海差旅报销凭证"}

def contextual_query(query, original, context):
    indexed = {}
    for key, text in original.items():
        indexed[key] = context.get(key, "") + " " + text
    return ranked(keyword(query, indexed))

def expand_parent(keys, original):
    parents = {key.rsplit(".", 1)[0] for key in keys}
    return {key: text for key, text in original.items()
            if key.rsplit(".", 1)[0] in parents}

if __name__ == "__main__":
    original = passages()
    query = "上海住宿限额"
    print("原始", ranked(keyword(query, original)))
    result = contextual_query(query, original, CONTEXT)
    print("补上下文", result)
    print("保留原文", original[result[0]])
    print("扩展同文档", list(expand_parent(result[:1], original)))
    assert result[0] == "A10.1"
    assert "B10.1" not in result
