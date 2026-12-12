from contextual import CONTEXT, contextual_query
from fixtures import passages

def split_tasks(question):
    # The exercise uses a transparent, finite rule-based planner.
    if "上海" not in question or any(city in question for city in ("北京", "广州", "杭州")):
        return []
    topics = [("住宿", "上海住宿限额"), ("发票", "上海报销凭证")]
    return [subquery for cue, subquery in topics if cue in question]

def plan_search(question, original, budget=2):
    if budget < 0:
        raise ValueError("budget must be non-negative")
    result = {}
    queries = split_tasks(question) or [question]
    for query in queries[:budget]:
        ranking = contextual_query(query, original, CONTEXT)
        result[query] = ranking[0] if ranking else None
    return result

if __name__ == "__main__":
    original = passages()
    q = "上海住宿上限多少，需要什么发票"
    print("单路", contextual_query(q, original, CONTEXT)[:1])
    two = plan_search(q, original)
    print("拆两问", two)
    print("预算一条", plan_search(q, original, 1))
    assert list(two.values()) == ["A10.1", "A10.2"]
    assert len(plan_search(q, original, 1)) == 1
