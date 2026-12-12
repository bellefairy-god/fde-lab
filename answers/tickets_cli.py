import sys
from clean import read_tickets
from report import summarize

path = "data/tickets.csv"
if len(sys.argv) > 1:
    path = sys.argv[1]
try:
    good, bad = read_tickets(path)
except FileNotFoundError:
    raise SystemExit("文件不存在，请检查路径 " + path)

scores = summarize(good)
names = sorted(scores, key=scores.get, reverse=True)
print("前三名", names[:3])
print("隔离行", list(bad))
