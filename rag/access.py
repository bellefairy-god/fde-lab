import csv
from pathlib import Path
from hybrid import retrieve
from rerank import rerank, select
from semantic import vectors


def read_csv(path):
    with open(path, encoding="utf-8-sig", newline="") as file:
        return list(csv.DictReader(file))


def visible(user, people, docs):
    matches = [person for person in people if person["name"] == user]
    if len(matches) != 1:
        return {}
    person = matches[0]
    passages = {}
    for row in docs:
        if row["tenant"] != person["tenant"] or row["active"] != "1":
            continue
        if row["role"] not in ("all", person["role"]):
            continue
        for n, part in enumerate(row["text"].split("。"), 1):
            if part.strip():
                key = f"{row['id']}.{n}"
                if key in passages:
                    raise ValueError("重复的来源编号")
                passages[key] = part.strip()
    return passages


def search(user, query, people, docs, vector_search=vectors):
    passages = visible(user, people, docs)
    words, concepts, pool = retrieve(query, passages, vector_search=vector_search)
    order = rerank(query, passages, pool)
    source = select(query, passages, order)
    return {
        "words": words, "concepts": concepts, "pool": pool, "order": order,
        "source": source, "answer": passages.get(source, "证据不足"),
    }


def load(folder="data"):
    base = Path(folder)
    return read_csv(base / "rag_people.csv"), read_csv(base / "rag_rules.csv")


if __name__ == "__main__":
    people, docs = load()
    for name in ["lin", "mei", "bo", "ghost"]:
        for q in ["上海住宿限额", "财务季度补贴"]:
            result = search(name, q, people, docs)
            print(name, q, result["source"] or "—", result["answer"])
