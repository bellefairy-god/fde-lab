import argparse

from access import load, read_csv
from lg07_rag import build


def run_case(app, case):
    updates = list(app.stream(
        {"user": case["user"], "question": case["question"]},
        stream_mode="updates",
    ))
    # Record the node names, not state payloads. Payloads may carry passages.
    path = [node for update in updates for node in update]
    observed = {}
    for update in updates:
        for fields in update.values():
            observed.update(fields)
    expected_path = ["retrieve", "cite" if case["source"] else "decline"]
    expected = (case["source"], case["answer"])
    actual = (observed["source"], observed["answer"])
    return path == expected_path and actual == expected, path


def evaluate(people, docs, cases):
    if not cases:
        raise ValueError("没有评测用例")
    app = build(people, docs)
    failed = 0
    for number, case in enumerate(cases, 1):
        passed, path = run_case(app, case)
        if not passed:
            failed += 1
            print("失败编号", number, "路径", path)
    print(f"{len(cases)-failed}/{len(cases)}")
    return failed == 0


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--break", action="store_true", dest="remove_policy")
    args = parser.parse_args()
    people, docs = load()
    if args.remove_policy:
        docs = [doc for doc in docs if doc["id"] != "A01"]
    cases = []
    for name in ("gold", "extra", "rag_extra"):
        cases.extend(read_csv("data/" + name + ".csv"))
    raise SystemExit(0 if evaluate(people, docs, cases) else 1)
