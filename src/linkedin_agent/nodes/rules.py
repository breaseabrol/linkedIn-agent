import re

from linkedin_agent.config import BANNED_PHRASES, MAX_POST_LENGTH
from linkedin_agent.state import State


def rules_node(state: State) -> dict:
    draft = state["draft"]
    problems = []

    if not draft.strip():
        problems.append("The draft is empty.")

    if len(draft) > MAX_POST_LENGTH:
        problems.append(f"Keep the post under {MAX_POST_LENGTH} characters.")

    if len(re.findall(r"#\w+", draft)) > 3:
        problems.append("Use no more than 3 hashtags.")

    for phrase in BANNED_PHRASES:
        if phrase.lower() in draft.lower():
            problems.append(f"Remove the phrase '{phrase}'.")

    return {"passed": not problems, "feedback": " ".join(problems)}