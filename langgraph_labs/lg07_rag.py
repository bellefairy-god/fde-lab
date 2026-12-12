from typing import Literal, TypedDict

from langgraph.graph import END, START, StateGraph
from access import search


class State(TypedDict, total=False):
    user: str
    question: str
    source: str
    evidence: str
    answer: str


def build(people, docs):
    def retrieve(state: State):
        result = search(state["user"], state["question"], people, docs)
        return {"source": result["source"], "evidence": result["answer"]}

    def route(state: State) -> Literal["cite", "decline"]:
        return "cite" if state["source"] else "decline"

    def cite(state: State):
        return {"answer": state["evidence"]}

    def decline(state: State):
        return {"answer": "证据不足"}

    graph = StateGraph(State)
    for node in (retrieve, cite, decline):
        graph.add_node(node)
    graph.add_edge(START, "retrieve")
    graph.add_conditional_edges("retrieve", route)
    graph.add_edge("cite", END)
    graph.add_edge("decline", END)
    return graph.compile()


if __name__ == "__main__":
    from access import load
    people, docs = load()
    app = build(people, docs)
    for user, question in [("lin","沪上旅馆"), ("bo","沪上旅馆"), ("lin","财务补贴")]:
        result = app.invoke({"user": user, "question": question})
        print(user, result["source"] or "—", result["answer"])
