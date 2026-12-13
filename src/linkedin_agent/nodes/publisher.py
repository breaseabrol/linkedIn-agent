def publisher_node(state, publish):
    if state.get("decision") != "approve":
        return {}
    if state.get("post_id"):
        return {}
    result = publish(state["draft"])
    return {"post_id": result["id"]}