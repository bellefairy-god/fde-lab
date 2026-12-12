from keyword_search import PUBLIC, keyword, ranked
from semantic import vectors


def fuse(routes, k=60):
    scores = {}
    for route in routes:
        seen = dict.fromkeys(route)
        for position, key in enumerate(seen, start=1):
            scores[key] = scores.get(key, 0) + 1 / (k + position)
    return scores


def retrieve(query, passages, limit=5, vector_search=vectors):
    words = ranked(keyword(query, passages))
    concepts = ranked(vector_search(query, passages))
    scores = fuse([words, concepts])
    return words, concepts, ranked(scores)[:limit]


if __name__ == "__main__":
    for q in ["上海住宿限额", "沪上旅馆", "报销", "体检"]:
        print(q, retrieve(q, PUBLIC))
    assert fuse([["S", "S"]]) == {"S": 1 / 61}
