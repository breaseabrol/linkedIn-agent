from pathlib import Path

PROMPT_PATH = Path(__file__).parent.parent / "prompts" / "writer.md"


def writer_node(state, llm):
    prompt = PROMPT_PATH.read_text(encoding="utf-8")