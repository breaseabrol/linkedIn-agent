from dotenv import load_dotenv
from linkedin_agent.graph import build_graph

def main():
    load_dotenv()
    graph = build_graph()

    result = graph.invoke({
        "topic": "Learning regression testing",
        "notes": "A few true points about what you learned",
    })

    print(result["draft"])

if __name__ == "__main__":
    main()