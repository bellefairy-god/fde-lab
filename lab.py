"""可离线运行的证据检索器。每次查询重新读取授权和有效版本。"""
import csv
import json
import math
import sqlite3
import sys
from collections import Counter
from urllib.request import Request, urlopen

def build(db):
    with open("data/rules.csv", encoding="utf8") as f, db:
        db.execute("CREATE TABLE IF NOT EXISTS docs(id PRIMARY KEY, tenant, role, active INT, body)")
        db.execute("DELETE FROM docs")
        db.executemany("INSERT INTO docs VALUES (?,?,?,?,?)", list(csv.reader(f))[1:])
        db.execute("CREATE TABLE IF NOT EXISTS users(name PRIMARY KEY, tenant, role)")
        db.executemany("INSERT OR IGNORE INTO users VALUES (?,?,?)",
                       [('lin','A','staff'),('mei','A','finance'),('bo','B','staff')])

def visible(db, user):
    rows = db.execute("""SELECT d.id,d.body FROM docs d JOIN users u ON d.tenant=u.tenant
        WHERE u.name=? AND d.active=1 AND (d.role='all' OR d.role=u.role)
        ORDER BY d.id""", (user,))
    return {f"{doc}.{i}": s for doc, body in rows
            for i,s in enumerate(body.split("。"),1) if s}

def grams(s):
    return Counter(s[i:i+2] for i in range(len(s)-1))

def bm25(query, chunks):
    docs = {k:grams(s) for k,s in chunks.items()}
    n = len(docs)
    avg = sum(c.total() for c in docs.values()) / max(n,1) or 1
    scores = Counter()
    for term in grams(query):
        df = sum(term in c for c in docs.values())
        weight = math.log(1+(n-df+0.5)/(df+0.5))
        for k,c in docs.items():
            tf = c[term]
            if tf:
                scores[k] += weight * tf*2.2/(tf+1.2*(0.25+0.75*c.total()/avg))
    return scores

def cosine(a,b):
    norm = math.hypot(*a)*math.hypot(*b)
    return sum(x*y for x,y in zip(a,b,strict=True))/norm if norm else 0

def local(route, payload):
    req = Request("http://127.0.0.1:11434/api/"+route,
                  json.dumps(payload).encode(), {"Content-Type":"application/json"})
    with urlopen(req, timeout=120) as r:
        return json.load(r)

def rank(scores):
    return sorted(scores, key=lambda k:(-scores[k],k))

def rrf(*lists, k=60):
    out = Counter()
    for items in lists:
        for pos,key in enumerate(dict.fromkeys(items),1):
            out[key] += 1/(k+pos)
    return out

def ask(db,user,q,model=False):
    chunks = visible(db,user)
    sparse = bm25(q,chunks)
    if not sparse:
        return {"source":None,"answer":"证据不足","rank":[]}
    keys = list(chunks)
    if model:
        vectors = local("embed",dict(model="embeddinggemma",input=[q,*chunks.values()]))["embeddings"]
    else:
        vocab = sorted(set().union(*(grams(s) for s in [q,*chunks.values()])))
        vectors = [[c[w] for w in vocab] for c in map(grams,[q,*chunks.values()])]
    sim = {key:cosine(vectors[0],v) for key,v in zip(keys,vectors[1:],strict=True)}
    # 保守策略：向量仅参与已有词项命中的候选排序
    order = rank(rrf(rank(sparse),rank({k:sim[k] for k in sparse})))
    best = order[0]
    evidence = chunks[best]
    result = dict(source=best,answer=evidence,rank=order)
    if model:
        prompt = f"仅逐字摘录能回答问题的原文，否则返回证据不足。原文：{evidence}\n问题：{q}"
        draft = local("generate",dict(model="qwen2.5:0.5b",prompt=prompt,stream=False))["response"].strip()
        if draft != evidence:
            result.update(answer="证据不足",source=None)
    return result

if __name__ == "__main__":
    db = sqlite3.connect(":memory:")
    build(db)
    print(ask(db,*sys.argv[1:3],model="--model" in sys.argv))
