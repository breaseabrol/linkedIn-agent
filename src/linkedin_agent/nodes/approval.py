from langgraph.types import interrupt


def approval_node(state):
    answer = interrupt({"draft": state["draft"], "passed": state["passed"]})
    return {"decision": answer.strip().lower()}