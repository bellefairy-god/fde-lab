import os
from fastapi.testclient import TestClient
from service import app

os.environ["LAB_TOKEN"] = "classroom-only"
headers = {"Authorization":"Bearer classroom-only"}
client = TestClient(app)
print("缺身份", client.post("/ask", json={"q":"上海住宿"}).status_code)
for body in ({"user":"mei","q":"补贴"}, {"q":"上海住宿"}, {"q":"广州住宿"}, {"q":"财务季度补贴"}):
    reply = client.post("/ask", headers=headers, json=body)
    print(reply.status_code, reply.json().get("answer"))
assert reply.json()["source"] == ""
