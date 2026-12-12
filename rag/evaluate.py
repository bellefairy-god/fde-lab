import sys
from access import load, read_csv, search


def evaluate(people, docs, cases):
    positives = hits = first = improved = correct = refusals = rejected = 0
    for case in cases:
        user, question = case["user"], case["question"]
        result = search(user, question, people, docs)
        expected = case["source"]
        if expected:
            positives += 1
            hits += expected in result["pool"]
            first += result["pool"][:1] == [expected]
            improved += result["order"][:1] == [expected]
        else:
            refusals += 1
            rejected += not result["source"] and result["answer"] == "证据不足"
        if (result["source"], result["answer"]) == (expected, case["answer"]):
            correct += 1
        else:
            print("失败", user, question, expected, result["source"])
    print("可答题", positives, "前五命中", hits, "重排前首位", first, "重排后首位", improved)
    print("应拒答", refusals, "正确拒答", rejected, "最终正确", correct, "/", len(cases))
    return positives > 0 and refusals > 0 and correct == len(cases)


def permission_check(people, docs):
    before = search("mei", "财务补贴", people, docs)
    changed = [dict(p, role="staff") if p["name"] == "mei" else p for p in people]
    after = search("mei", "财务补贴", changed, docs)
    if before["source"] != "A02.1" or after["source"]:
        return False
    for branch in ["words", "concepts", "pool", "order"]:
        if "A02.1" in after[branch]:
            return False
    return True


if __name__ == "__main__":
    people, docs = load()
    if "--break" in sys.argv:
        docs = [row for row in docs if row["id"] != "A01"]
    cases = []
    for name in ["gold", "extra", "rag_extra"]:
        cases.extend(read_csv("data/" + name + ".csv"))
    passed = evaluate(people, docs, cases)
    secure = permission_check(people, docs)
    print("撤权检查", secure)
    if not (passed and secure):
        raise SystemExit(1)
