import argparse
import sqlite3
from pathlib import Path
from typing import TypedDict

from langgraph.checkpoint.sqlite import SqliteSaver
from langgraph.graph import END, START, StateGraph
from langgraph.types import Command, interrupt


class State(TypedDict, total=False):
    approved: bool
    outcome: str


def build(checkpointer, drafts_path, request_id):
    def review(state):
        decision = interrupt({"request": request_id, "ask": "批准建草稿吗？"})
        return {"approved": decision is True}

    def finish(state):
        if not state["approved"]:
            return {"outcome": "拒绝"}
        with sqlite3.connect(drafts_path) as db:
            db.execute("CREATE TABLE IF NOT EXISTS drafts (request_id TEXT PRIMARY KEY, body TEXT)")
            db.execute("INSERT OR IGNORE INTO drafts VALUES (?,?)",
                       (request_id, "请补充原发票"))
            total = db.execute("SELECT count(*) FROM drafts").fetchone()[0]
        return {"outcome": f"已保存，草稿总数 {total}"}

    graph = StateGraph(State)
    graph.add_node("review", review)
    graph.add_node("finish", finish)
    graph.add_edge(START, "review")
    graph.add_edge("review", "finish")
    graph.add_edge("finish", END)
    return graph.compile(checkpointer=checkpointer)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("action", choices=["start", "approve", "reject"])
    parser.add_argument("trial", help="仅课堂试验用，测试时可换 run-2")
    parser.add_argument("--folder", type=Path, default=Path("practice/lg"))
    args = parser.parse_args()
    args.folder.mkdir(exist_ok=True, parents=True)
    # Threads denote workflow executions. The exercise reuses a stable business ID.
    business_id = "ticket-1"
    config = {"configurable": {"thread_id": args.trial}}
    with SqliteSaver.from_conn_string(str(args.folder / "graph.db")) as saver:
        app = build(saver, args.folder / "drafts.db", business_id)
        snapshot = app.get_state(config)
        if args.action == "start":
            if snapshot.created_at:
                parser.error("此流程编号已用过，开始另一轮请换编号")
            result = app.invoke({"approved": False}, config)
            print("等待", result["__interrupt__"][0].value)
        else:
            if not any(task.interrupts for task in snapshot.tasks):
                parser.error("此编号没有等待审批的流程")
            result = app.invoke(Command(resume=args.action == "approve"), config)
            print(result["outcome"])


if __name__ == "__main__":
    main()
