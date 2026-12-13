from functools import partial
from pathlib import Path
from langgraph.checkpoint.sqlite import SqliteSaver
from langgraph.graph import END, START, StateGraph
from linkedin_agent.state import State
from linkedin_agent.services.llm import get_writer, get_critic
from linkedin_agent.services.linkedin import publish_post
from linkedin_agent.nodes.publisher import publisher_node
from linkedin_agent.nodes.writer import writer_node
from linkedin_agent.nodes.critic import critic_node
from linkedin_agent.config import MAX_REVISIONS
from linkedin_agent.nodes.rules import rules_node
from linkedin_agent.nodes.approval import approval_node
import sqlite3


DB_PATH = Path(__file__).resolve().parents[2] / "checkpoints.db"

def retry_or_stop(state: State):
    if state["revisions"] < MAX_REVISIONS:
        return "writer"
    return "approval"


def after_rules(state: State):
    if state["passed"]:
        return "critic"
    if state.get("decision") == "edit":
        return "approval"
    return retry_or_stop(state)

def after_approval(state: State):
    decision = state.get("decision")
    if decision == "approve":
        return "publisher"
    if decision == "edit":
        return "rules"
    return END

def after_critic(state: State):
    if state["passed"]:
        return "approval"
    return retry_or_stop(state)

def build_graph():
    builder = StateGraph(State)
    builder.add_node("writer", partial(writer_node, llm=get_writer()))
    builder.add_node("rules", rules_node)
    builder.add_node("critic", partial(critic_node, llm=get_critic()))
    builder.add_node("publisher", partial(publisher_node, publish=publish_post))
    builder.add_node("approval", approval_node)

    builder.add_edge(START, "writer")
    builder.add_edge("writer", "rules")
    builder.add_edge("publisher", END)
    builder.add_conditional_edges("rules", after_rules, ["critic", "writer", "approval"])
    builder.add_conditional_edges("critic", after_critic, ["writer", "approval"])
    builder.add_conditional_edges("approval", after_approval, ["rules", "publisher", END])

    conn = sqlite3.connect(DB_PATH, check_same_thread=False)
    return builder.compile(checkpointer=SqliteSaver(conn))

if __name__ == "__main__":
    from dotenv import load_dotenv

    load_dotenv()
    Path("graph.png").write_bytes(build_graph().get_graph().draw_mermaid_png())