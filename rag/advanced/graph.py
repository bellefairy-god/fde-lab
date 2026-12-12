from collections import deque
from fixtures import passages

EDGES = [
    ("差旅审批", "部门经理", "A30.1"),
    ("部门经理", "审批台", "A40.1"),
    ("部门经理", "财务补贴", "A90.1"),
    ("审批台", "差旅审批", "A40.1"),  # Synthetic cycle for traversal practice.
]

def reachable(start, edges, allowed, hops=2):
    work = deque([(start, [])])
    visited = {start}
    paths = {}
    while work:
        node, trail = work.popleft()
        if len(trail) >= hops:
            continue
        for origin, target, source in edges:
            if origin != node or source not in allowed or target in visited:
                continue
            visited.add(target)
            paths[target] = trail + [source]
            work.append((target, paths[target]))
    return paths

if __name__ == "__main__":
    allowed = passages()
    print("一跳", reachable("差旅审批", EDGES, allowed, 1))
    results = reachable("差旅审批", EDGES, allowed, 2)
    print("两跳", results)
    print("断开第二跳", reachable("差旅审批", EDGES[:1], allowed))
    assert results["审批台"] == ["A30.1", "A40.1"]
    assert "财务补贴" not in results
