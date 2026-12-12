"""Local, in-memory helpdesk workflow. It never executes external commands."""
import json

def validate(proposal):
    if set(proposal) != {"tool", "ticket"}:
        raise ValueError("工具参数不符合契约")
    if proposal["tool"] not in ("lookup", "make_draft"):
        raise ValueError("工具未注册")
    if type(proposal["ticket"]) is not int or proposal["ticket"] < 1:
        raise ValueError("ticket 必须为正整数")

def dispatch(proposal, tickets, approvals, drafts):
    validate(proposal)
    ticket = proposal["ticket"]
    if ticket not in tickets:
        return "工单不存在"
    if proposal["tool"] == "lookup":
        return tickets[ticket]
    if ticket not in approvals:
        return "等待人工审批"
    drafts.setdefault(ticket, f"请补充资料，工单 {ticket}")
    return drafts[ticket]

def run(plans, tickets, approvals, drafts, max_steps=2):
    from itertools import islice
    trace = []
    for raw in islice(plans, max_steps):
        try:
            action = json.loads(raw)
            if not isinstance(action, dict):
                raise ValueError("工具提议必须为对象")
            result = dispatch(action, tickets, approvals, drafts)
        except (ValueError, TypeError):
            trace.append("拒绝无效提议")
            break
        trace.append(result)
        if result == "等待人工审批":
            break
    return trace

if __name__ == "__main__":
    tickets, drafts = {1: "发票抬头错误"}, {}
    lookup = '{"tool":"lookup","ticket":1}'
    write = '{"tool":"make_draft","ticket":1}'
    unknown = '{"tool":"pay","ticket":1}'
    print("建议查询再写入", run([lookup, write], tickets, set(), drafts), drafts)
    assert drafts == {}
    print("人工签批后重试", run([write, write], tickets, {1}, drafts), drafts)
    assert len(drafts) == 1
    print("未知工具", run([unknown], tickets, {1}, drafts))
    print("五次重复", run([lookup] * 5, tickets, set(), drafts))
