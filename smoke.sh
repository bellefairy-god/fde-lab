set -eu
docker build --network=none -t fde:1 .
docker run --rm --network none -e LAB_TOKEN=test-only fde:1 python -c '
from fastapi.testclient import TestClient
from api import app
c=TestClient(app)
assert c.get("/health").json()["alive"]
r=c.get("/ask",params={"q":"上海住宿"},headers={"Authorization":"Bearer test-only"})
assert r.json()["source"]=="A01.1", r.text
print(r.json())'
