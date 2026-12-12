"""Run a local LangGraph exercise on one synthetic ticket."""
from typing import TypedDict

from langgraph.checkpoint.memory import InMemorySaver
from langgraph.graph import END, START, StateGraph
from langgraph.types import Command, interrupt

from agent import dispatch


class TicketState(TypedDict, total=False):
    ticket: int
    summary: str
    approved: bool
    outcome: str


tickets = {1: "发票抬头错误"}
drafts: dict[int, str] = {}


def lookup(state: TicketState):
    proposal = {"tool": "lookup", "ticket": state["ticket"]}
    return {"summary": dispatch(proposal, tickets, set(), drafts)}


def review(state: TicketState):
    decision = interrupt({"ticket": state["ticket"], "summary": state["summary"]})
    return {"approved": decision is True}


def next_step(state: TicketState):
    return "write" if state["approved"] else "reject"


def write(state: TicketState):
    ticket = state["ticket"]
    proposal = {"tool": "make_draft", "ticket": ticket}
    return {"outcome": dispatch(proposal, tickets, {ticket}, drafts)}


def reject(state: TicketState):
    return {"outcome": "不建草稿"}


def build():
    builder = StateGraph(TicketState)
    for node in (lookup, review, write, reject):
        builder.add_node(node)
    builder.add_edge(START, "lookup")
    builder.add_edge("lookup", "review")
    builder.add_conditional_edges("review", next_step, {"write": "write", "reject": "reject"})
    builder.add_edge("write", END)
    builder.add_edge("reject", END)
    return builder.compile(checkpointer=InMemorySaver())


if __name__ == "__main__":
    app = build()
    for thread_id, decision in [("reject-1", False), ("approve-1", True)]:
        config = {"configurable": {"thread_id": thread_id}}
        waiting = app.invoke({"ticket": 1}, config)
        print(thread_id, "等待", waiting["__interrupt__"][0].value)
        assert not drafts
        finished = app.invoke(Command(resume=decision), config)
        print(thread_id, "结果", finished["outcome"])
        assert bool(drafts) == decision
    assert len(drafts) == 1
