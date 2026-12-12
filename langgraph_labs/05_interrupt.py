from typing import TypedDict
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.graph import END, START, StateGraph
from langgraph.types import Command, interrupt


class State(TypedDict, total=False):
    ticket: int
    approved: bool
    outcome: str


def review(state: State):
    decision = interrupt({"ticket": state["ticket"], "ask": "批准建草稿吗？"})
    return {"approved": decision is True}


def finish(state: State):
    return {"outcome": "可以建草稿" if state["approved"] else "不建草稿"}


def build(checkpointer):
    graph = StateGraph(State)
    graph.add_node("review", review)
    graph.add_node("finish", finish)
    graph.add_edge(START, "review")
    graph.add_edge("review", "finish")
    graph.add_edge("finish", END)
    return graph.compile(checkpointer=checkpointer)


if __name__ == "__main__":
    app = build(InMemorySaver())
    for run, choice in [("a", True), ("b", False), ("c", "true")]:
        config = {"configurable": {"thread_id": run}}
        waiting = app.invoke({"ticket": 1}, config)
        print(run, waiting["__interrupt__"][0].value)
        completed = app.invoke(Command(resume=choice), config)
        print(run, completed["outcome"])
