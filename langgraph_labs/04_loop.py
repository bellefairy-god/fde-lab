from typing import Literal, TypedDict
from langgraph.graph import END, START, StateGraph


class State(TypedDict, total=False):
    query: str
    attempts: int
    source: str
    answer: str


def retrieve(state: State):
    return {"attempts": state["attempts"] + 1,
            "source": "S" if state["query"] == "上海住宿" else ""}


def choose(state: State) -> Literal["rewrite", "finish"]:
    if state["source"] or state["attempts"] >= 2:
        return "finish"
    return "rewrite"


def rewrite(state: State):
    query = {"沪上旅馆": "上海住宿"}.get(state["query"], state["query"])
    return {"query": query}


def finish(state: State):
    return {"answer": "每天600元" if state["source"] else "证据不足"}


def build():
    graph = StateGraph(State)
    for node in (retrieve, rewrite, finish):
        graph.add_node(node)
    graph.add_edge(START, "retrieve")
    graph.add_conditional_edges("retrieve", choose)
    graph.add_edge("rewrite", "retrieve")
    graph.add_edge("finish", END)
    return graph.compile()


if __name__ == "__main__":
    app = build()
    for question in ("上海住宿", "沪上旅馆", "广州住宿"):
        output = app.invoke({"query": question, "attempts": 0})
        print(question, output["attempts"], output["answer"])
