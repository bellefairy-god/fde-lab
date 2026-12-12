from typing import Literal, TypedDict
from langgraph.graph import END, START, StateGraph


class State(TypedDict, total=False):
    question: str
    route: str
    answer: str


def classify(state: State):
    return {"route": "search" if "住宿" in state["question"] else "clarify"}


def choose(state: State) -> Literal["search", "clarify"]:
    return "search" if state["route"] == "search" else "clarify"


def search(state: State):
    return {"answer": "上海住宿限额每天600元", "route": "search"}


def clarify(state: State):
    return {"answer": "请描述要查的事项", "route": "clarify"}


def build():
    graph = StateGraph(State)
    graph.add_node("classify", classify)
    graph.add_node("search", search)
    graph.add_node("clarify", clarify)
    graph.add_edge(START, "classify")
    graph.add_conditional_edges("classify", choose)
    graph.add_edge("search", END)
    graph.add_edge("clarify", END)
    return graph.compile()


if __name__ == "__main__":
    for question in ("上海住宿", "帮帮我"):
        print(question, build().invoke({"question": question})["answer"])
