from langgraph.types import interrupt

VALID = ("approve", "reject", "edit")


def approval_node(state):
    answer = interrupt({"draft": state["draft"], "passed": state["passed"]})
    decision = str(answer.get("decision","")).strip().lower()
    if decision not in VALID:
        decision = "reject"
    update = {"decision":decision}
    if decision == "edit":
        update["draft"] = answer["draft"]
    return update