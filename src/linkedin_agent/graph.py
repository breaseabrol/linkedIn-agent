from functools import partial
from langgraph.graph import END, START, StateGraph
from linkedin_agent.state import State
from linkedin_agent.services.llm import get_writer
from linkedin_agent.nodes.writer import writer_node

def build_graph():
    builder = StateGraph(State)
    builder.add_node("writer", partial(writer_node, llm=get_writer()))
    builder.add_edge(START, "writer")
    builder.add_edge("writer", END)

    return builder.compile()
    