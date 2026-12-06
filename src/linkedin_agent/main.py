from dotenv import load_dotenv
from langgraph.types import Command

from linkedin_agent.graph import build_graph


def main():
    load_dotenv()
    graph = build_graph()
    config = {"configurable": {"thread_id": "post-1"}}

    result = graph.invoke(
        {
            "topic": "What I learned setting up CI for a side project",
            "notes": "My CI runs kept failing because the workflow file was empty. "
                     "After I filled it in, the pipeline passed.",
        },
        config,                      # needed here
    )

    print(result["draft"])
    print("Passed checks:", result["passed"], "|", result["feedback"])

    answer = input("approve or reject? ")
    result = graph.invoke(Command(resume=answer), config)   # and here
    print("Decision:", result["decision"])


if __name__ == "__main__":
    main()