from functools import partial
from langgraph.graph import END, START, StateGraph
from linkedin_agent.state import State
from linkedin_agent.services.llm import get_writer, get_critic
from linkedin_agent.nodes.writer import writer_node
from linkedin_agent.nodes.critic import critic_node
from linkedin_agent.config import MAX_REVISIONS
from linkedin_agent.nodes.rules import rules_node

def retry_or_stop(state: State):
    if state["revisions"] < MAX_REVISIONS:
        return "writer"
    return END


def after_rules(state: State):
    if state["passed"]:
        return "critic"
    return retry_or_stop(state)


def after_critic(state: State):
    if state["passed"]:
        return END
    return retry_or_stop(state)


def build_graph():
    builder = StateGraph(State)
    builder.add_node("writer", partial(writer_node, llm=get_writer()))
    builder.add_node("rules", rules_node)
    builder.add_node("critic", partial(critic_node, llm=get_critic()))

    builder.add_edge(START, "writer")
    builder.add_edge("writer", "rules")
    builder.add_conditional_edges("rules", after_rules, ["critic", "writer", END])
    builder.add_conditional_edges("critic", after_critic, ["writer", END])

    return builder.compile()
    