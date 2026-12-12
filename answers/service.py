from fastapi import FastAPI

app = FastAPI()

@app.get("/health")
def health():
    return {"alive": True}

import os
import secrets
from fastapi import Header, HTTPException
from pydantic import BaseModel, ConfigDict, Field
from store import make_db
from safe import answer

class Question(BaseModel):
    model_config = ConfigDict(extra="forbid")
    q: str = Field(min_length=1, max_length=200)

@app.post("/ask")
def ask(body: Question, authorization: str = Header(default="")):
    token = os.getenv("LAB_TOKEN")
    if not token:
        raise HTTPException(status_code=503, detail="服务尚未配置")
    expected = ("Bearer " + token).encode()
    if not secrets.compare_digest(authorization.encode(), expected):
        raise HTTPException(status_code=401, detail="请提供有效身份")
    db = make_db()
    try:
        source, text = answer(db, "lin", body.q)
        return {"source":source, "answer":text}
    finally:
        db.close()
