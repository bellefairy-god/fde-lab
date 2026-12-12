import json
raw = '{"policy":"P1","usd":"1000","decision":"eligible"}'
print(type(raw))
obj = json.loads(raw)
print(type(obj))
print(obj["decision"])
print(json.dumps(obj, ensure_ascii=False))
