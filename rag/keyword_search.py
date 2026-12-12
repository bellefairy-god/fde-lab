from collections import Counter


PUBLIC = {
    "N": "上海住宿限额见财务公告",
    "S": "上海出差住宿限额每天600元",
    "B": "北京出差住宿限额每天550元",
    "F": "报销需要电子发票",
}


def terms(text):
    words = []
    for i in range(len(text) - 1):
        words.append(text[i:i+2])
    return words


def keyword(query, passages):
    wanted = set(terms(query))
    scores = {}
    for key, text in passages.items():
        counts = Counter(terms(text))
        score = sum(counts[word] for word in wanted)
        if score > 0:
            scores[key] = score
    return scores


def ranked(scores):
    def priority(key):
        return (-scores[key], key)
    return sorted(scores, key=priority)


if __name__ == "__main__":
    for q in ["上海住宿限额", "沪上旅馆", "电子发票"]:
        scores = keyword(q, PUBLIC)
        print(q, scores, ranked(scores))
