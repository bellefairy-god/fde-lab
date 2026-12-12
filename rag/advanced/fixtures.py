"""Public synthetic A-company policies plus two intentionally inaccessible rows."""
from access import visible

PEOPLE = [
    {"name": "lin", "tenant": "A", "role": "staff"},
    {"name": "mei", "tenant": "A", "role": "finance"},
    {"name": "bo", "tenant": "B", "role": "staff"},
]
DOCS = [
    ("A10", "A", "all", "每天最多600元。电子发票须保留。"),
    ("A20", "A", "all", "北京酒店住宿超过预算须事前审批。"),
    ("A30", "A", "all", "差旅审批由部门经理负责。"),
    ("A40", "A", "all", "部门经理使用审批台。"),
    ("A90", "A", "finance", "财务补贴900元。"),
    ("B10", "B", "all", "上海住宿预算每天800元。"),
]

def passages(user="lin"):
    rows = [
        dict(id=key, tenant=tenant, role=role, active="1", text=text)
        for key, tenant, role, text in DOCS
    ]
    return visible(user, PEOPLE, rows)
