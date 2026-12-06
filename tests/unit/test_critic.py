import json
from types import SimpleNamespace

from linkedin_agent.nodes.critic import critic_node


class FakeLLM:
    def __init__(self, reply):
        self.reply = reply

    def invoke(self, messages):
        return SimpleNamespace(content=self.reply)


def run(reply):
    state = {"notes": "Some notes", "draft": "A draft"}
    return critic_node(state, FakeLLM(reply))


def make_reply(score, claims):
    return json.dumps({"score": score, "unsupported_claims": claims, "feedback": ""})


def test_high_score_passes():
    assert run(make_reply(9, []))["passed"] is True


def test_low_score_fails():
    assert run(make_reply(5, []))["passed"] is False


def test_unsupported_claim_fails_despite_high_score():
    result = run(make_reply(9, ["saved hours"]))
    assert result["passed"] is False
    assert "saved hours" in result["feedback"]


def test_invalid_json_fails():
    assert run("not json")["passed"] is False