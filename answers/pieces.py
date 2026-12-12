from store import make_db, allowed

def split_docs(docs):
    parts = {}
    for doc_id, body in docs.items():
        sentences = body.split("。")
        for i, sentence in enumerate(sentences, start=1):
            sentence = sentence.strip()
            if sentence:
                key = f"{doc_id}.{i}"
                parts[key] = sentence
    return parts

if __name__ == "__main__":
    db = make_db()
    parts = split_docs(allowed(db, "lin"))
    for key, sentence in parts.items():
        print(key, sentence)
    print("整句能否找到", "上海住宿" in parts["A01.1"])
    db.close()
