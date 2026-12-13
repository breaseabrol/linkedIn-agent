from dotenv import load_dotenv
from langgraph.types import Command
import sys
import uuid

from linkedin_agent.graph import build_graph


def main():
    load_dotenv()
    graph = build_graph()
    thread_id = sys.argv[1] if len(sys.argv) > 1 else str(uuid.uuid4())
    config = {"configurable": {"thread_id": thread_id}}
    print("Thread ID:", thread_id)

    state = graph.get_state(config)

    if state.next:                       # paused run found: resume it
        values = state.values
    else:                                # no paused run: start a new one
        values = graph.invoke(
            {
                "topic": "What I learned setting up CI for a side project",
                "notes": "My CI runs kept failing because the workflow file was empty. "
                         "After I filled it in, the pipeline passed.",
            },
            config,
        )

    print(values["draft"])
    print("Passed checks:", values["passed"], "|", values["feedback"])

    choice = input("approve, reject or edit? ").strip().lower()
    resume = {"decision": choice}
    if choice == "edit":
        resume["draft"] = input("Paste your edited draft on one line: ")
    result = graph.invoke(Command(resume=resume), config)
    print("Decision:", result["decision"])

if __name__ == "__main__":
       main()