import os
import secrets
from fastapi import FastAPI, Header, HTTPException
from pydantic import BaseModel, ConfigDict, Field
from access import load, search
from models import embed_scores, generate
from semantic import vectors

app = FastAPI(title="制度知识库 · 教学版")


class Question(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)
    q: str = Field(min_length=1, max_length=120)


def identity(header):
    matched = []
    for user in ("lin", "mei", "bo"):
        secret = os.getenv("TOKEN_" + user.upper())
        if secret and secrets.compare_digest(header.encode(), ("Bearer " + secret).encode()):
            matched.append(user)
    if len(matched) != 1:
        raise HTTPException(401, "身份无效")
    return matched[0]


@app.get("/health")
def health():
    people, docs = load()
    if not people or not docs:
        raise HTTPException(503, "数据为空")
    return {"ready": True, "mode": os.getenv("RAG_MODE", "extract")}


@app.post("/ask")
def ask(body: Question, authorization: str = Header(default="")):
    name = identity(authorization)
    people, docs = load()
    mode = os.getenv("RAG_MODE", "extract")
    if mode not in ("extract", "ollama"):
        raise HTTPException(503, "模式配置有误")
    vector_search = embed_scores if mode == "ollama" else vectors
    try:
        result = search(name, body.q, people, docs, vector_search)
        text = result["answer"]
        source = result["source"]
        if source and mode == "ollama" and generate(body.q, text) != text:
            return {"source": "", "answer": "证据不足"}
        return {"source": source, "answer": text}
    except (OSError, KeyError, ValueError) as error:
        raise HTTPException(503, "请检查服务、模型和数据") from error
