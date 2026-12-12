def ranked(scores):
    def order(key):
        return (-scores[key], key)
    return sorted(scores, key=order)

def fuse(lists, k=60):
    scores = {}
    for items in lists:
        unique = dict.fromkeys(items)
        for position, key in enumerate(unique, start=1):
            scores[key] = scores.get(key, 0.0) + 1 / (k + position)
    return scores

if __name__ == "__main__":
    scores = fuse([["A","B","C"], ["B","A"]])
    for key in ranked(scores):
        print(key, round(scores[key], 6))
    assert scores["A"] == 1/61 + 1/62
    assert fuse([["B","B","A"]]) == fuse([["B","A"]])
    assert fuse([[], []]) == {}
