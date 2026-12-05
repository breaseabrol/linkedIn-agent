from pathlib import Path

PROMPT_PATH = Path(__file__).parent.parent / "prompts" / "writer.md"


def writer_node(state, llm):
    prompt = PROMPT_PATH.read_text(encoding="utf-8")
    request = f"Topic: {state['topic']}"
    revisions = state.get("revisions", 0)

    if state.get("draft"):
        request += f"\n\nPrevious draft:\n{state['draft']}"
        request += f"\n\nFeedback:\n{state.get('feedback', '')}"
        request += f"\n\nNotes (use only these facts):\n{state.get('notes', '')}"
        revisions += 1

    reply = llm.invoke([("system", prompt), ("human", request)])
    return {"draft": reply.content, "revisions": revisions}

