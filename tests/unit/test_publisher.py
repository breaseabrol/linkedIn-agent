from linkedin_agent.nodes.publisher import publisher_node
from linkedin_agent.services.linkedin import publish_post


class FakePublish:
    def __init__(self):
        self.calls = []

    def __call__(self, text):
        self.calls.append(text)
        return {"id": "fake-1"}


def run(state):
    fake = FakePublish()
    return publisher_node(state, fake), fake


def test_approve_publishes_the_draft_once():
    result, fake = run({"decision": "approve", "draft": "Hello"})
    assert fake.calls == ["Hello"]
    assert result == {"post_id": "fake-1"}


def test_reject_does_not_publish():
    result, fake = run({"decision": "reject", "draft": "Hello"})
    assert fake.calls == [] and result == {}


def test_edit_does_not_publish():
    _, fake = run({"decision": "edit", "draft": "Hello"})
    assert fake.calls == []


def test_missing_decision_does_not_publish():
    _, fake = run({"draft": "Hello"})
    assert fake.calls == []


def test_already_published_is_skipped():
    _, fake = run({"decision": "approve", "draft": "Hello", "post_id": "x"})
    assert fake.calls == []


def test_dry_run_is_default(monkeypatch, capsys):
    monkeypatch.delenv("LINKEDIN_DRY_RUN", raising=False)
    result = publish_post("Hello")
    assert result["id"] == "dry-run"
    assert "[DRY RUN]" in capsys.readouterr().out