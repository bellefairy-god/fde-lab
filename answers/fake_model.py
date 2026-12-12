from model_lab import neural_order, grounded

def fake_embed(texts):
    assert texts == ["沪上旅馆", "上海住宿", "员工年假"]
    return [[1,0], [0.9,0.1], [0,1]]

parts = {"A01.1":"上海住宿", "A04.1":"员工年假"}
print(neural_order("沪上旅馆", parts, fake_embed))

def exact(prompt):
    return "上海出差住宿限额每天600元"

def wrong(prompt):
    return "上海出差住宿限额每天900元"

for generate in [exact, wrong]:
    print(grounded("上海住宿","A01.1","上海出差住宿限额每天600元",generate))
print(grounded("广州住宿","","证据不足",wrong))
