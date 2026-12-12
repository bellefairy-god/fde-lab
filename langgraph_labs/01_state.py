from typing import TypedDict
from langgraph.graph import END, START, StateGraph


class State(TypedDict, total=False):
    question: str
    cleaned: str
    answer: str


def clean(state: State):
    return {"cleaned": state["question"].strip()}


def answer(state: State):
    return {"answer": "已收到：" + state["cleaned"]}


def build():
    graph = StateGraph(State)
    graph.add_node("clean", clean)
    graph.add_node("answer", answer)
    graph.add_edge(START, "clean")
    graph.add_edge("clean", "answer")
    graph.add_edge("answer", END)
    return graph.compile()


if __name__ == "__main__":
    app = build()
    print(app.invoke({"question": " 上海住宿 "}))
    for update in app.stream({"question": " 上海住宿 "}, stream_mode="updates"):
        print(update)
