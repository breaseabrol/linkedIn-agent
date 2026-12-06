from dotenv import load_dotenv
from linkedin_agent.graph import build_graph

def main():
    load_dotenv()
    graph = build_graph()

    result = graph.invoke({
    "topic": "What I learned setting up tests and CI for a side project",
    "notes": (
        "I am building a LinkedIn post drafting agent with LangGraph. "
        "I added tests for my rule checks, including length and hashtag limits. "
        "My CI runs kept failing because the workflow file was empty. "
        "After I filled it in, the pipeline passed."
        ),
    })
    print(result["revisions"], result["passed"], result["feedback"])
    print(result["draft"])

if __name__ == "__main__":
    main()