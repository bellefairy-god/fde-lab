from typing import Literal, TypedDict

from access import load
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.graph import END, START, StateGraph
from langgraph.types import Command, interrupt
from lg07_rag import build as build_rag


class State(TypedDict, total=False):
    user: str
    question: str
    request_draft: bool
    source: str
    answer: str
    approved: bool
    outcome: str


def build(people, docs, drafts):
    rag = build_rag(people, docs)

    def query(state: State):
        result = rag.invoke({"user": state["user"], "question": state["question"]})
        return {"source": result["source"], "answer": result["answer"]}

    def route(state: State) -> Literal["review", "stop"]:
        return "review" if state["source"] and state["request_draft"] else "stop"

    def review(state: State):
        decision = interrupt({"source": state["source"], "ask": "批准准备课堂草稿吗？"})
        return {"approved": decision is True}

    def finish(state: State):
        if not state["approved"]:
            return {"outcome": "未批准"}
        fresh = rag.invoke({"user": state["user"], "question": state["question"]})
        if (fresh["source"], fresh["answer"]) != (state["source"], state["answer"]):
            return {"outcome": "依据变更，重新查询"}
        key = (state["user"], state["question"], state["source"])
        drafts.setdefault(key, f'草稿引用 {state["source"]}')
        return {"outcome": drafts[key]}

    def stop(state: State):
        return {"outcome": "直接答复" if state["source"] else "拒答"}

    graph = StateGraph(State)
    for node in (query, review, finish, stop):
        graph.add_node(node)
    graph.add_edge(START, "query")
    graph.add_conditional_edges("query", route)
    graph.add_edge("review", "finish")
    graph.add_edge("stop", END)
    graph.add_edge("finish", END)
    return graph.compile(checkpointer=InMemorySaver())


def demo():
    people, docs = load()
    drafts = {}
    app = build(people, docs, drafts)
    scenarios = [
        ("denied", "lin", "财务补贴", True, None),
        ("ask", "lin", "上海住宿", False, None),
        ("reject", "lin", "上海住宿", True, False),
        ("approve", "lin", "上海住宿", True, True),
        ("revoked", "mei", "财务补贴", True, True),
    ]
    for thread, user, question, wants_draft, decision in scenarios:
        config = {"configurable": {"thread_id": thread}}
        reply = app.invoke(dict(user=user, question=question, request_draft=wants_draft), config)
        if "__interrupt__" in reply:
            print(thread, "等待", reply["source"])
            if thread == "revoked":
                for person in people:
                    if person["name"] == "mei":
                        person["role"] = "staff"
            reply = app.invoke(Command(resume=decision), config)
        print(thread, reply["outcome"], "草稿数", len(drafts))
    assert len(drafts) == 1


if __name__ == "__main__":
    demo()
