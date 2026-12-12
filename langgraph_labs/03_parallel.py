import operator
from typing import Annotated, TypedDict
from langgraph.graph import END, START, StateGraph


class State(TypedDict, total=False):
    question: str
    candidates: Annotated[list[str], operator.add]
    sources: list[str]


def keyword(state: State):
    return {"candidates": ["S"] if "上海" in state["question"] else []}


def alias(state: State):
    return {"candidates": ["S"] if "旅馆" in state["question"] else []}


def merge(state: State):
    return {"sources": sorted(set(state["candidates"]))}


def build():
    graph = StateGraph(State)
    graph.add_node("keyword", keyword)
    graph.add_node("alias", alias)
    graph.add_node("merge", merge)
    graph.add_edge(START, "keyword")
    graph.add_edge(START, "alias")
    graph.add_edge(["keyword", "alias"], "merge")
    graph.add_edge("merge", END)
    return graph.compile()


if __name__ == "__main__":
    output = build().invoke({"question": "上海旅馆", "candidates": []})
    print(output["candidates"], "去重后", output["sources"])
