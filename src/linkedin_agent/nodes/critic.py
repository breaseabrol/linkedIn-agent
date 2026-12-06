import json
from pathlib import Path

from linkedin_agent.config import PASS_SCORE
from linkedin_agent.state import State

PROMPT_PATH = Path(__file__).parent.parent / "prompts" / "critic.md"


def critic_node(state: State, llm) -> dict:
   
    prompt = PROMPT_PATH.read_text(encoding="utf-8")

    request = (
        f"Notes:\n{state.get('notes', '')}"
        f"\n\nDraft:\n{state['draft']}"
    )
    
    reply = llm.invoke([("system", prompt), ("human", request)])

    try:
        data = json.loads(reply.content)
        claims = [str(c) for c in data["unsupported_claims"]]
        score = int(data["score"])
        feedback = str(data.get("feedback", ""))
    except (ValueError, KeyError, TypeError):
        return {"passed": False, "feedback": "The critique could not be read."}

    if claims:
        feedback += " Remove or correct these unsupported claims: " + "; ".join(claims)

    return {"passed": score >= PASS_SCORE and not claims, "feedback": feedback}