import os
import secrets
import sqlite3
from fastapi import FastAPI, Header, HTTPException
from lab import ask, build

app = FastAPI()

@app.get("/health")
def health():
    return {"alive":True}

@app.get("/ask")
def query(q:str, authorization:str=Header(default="")):
    token = os.getenv("LAB_TOKEN")
    if not token or not secrets.compare_digest(authorization.encode(), ("Bearer "+token).encode()):
        raise HTTPException(401)
    db = sqlite3.connect(":memory:")
    try:
        build(db)
        return ask(db,"lin",q)
    finally:
        db.close()
