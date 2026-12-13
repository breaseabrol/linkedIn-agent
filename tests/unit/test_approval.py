import pytest

from linkedin_agent.nodes import approval
from linkedin_agent.nodes.approval import approval_node

STATE = {"draft": "Original draft", "passed": True}


def fake_interrupt(answer):
    return lambda payload: answer


def run(monkeypatch, answer):
    monkeypatch.setattr(approval, "interrupt", fake_interrupt(answer))
    return approval_node(STATE)


def test_approve(monkeypatch):
    assert run(monkeypatch, {"decision": "approve"}) == {"decision": "approve"}


def test_reject(monkeypatch):
    assert run(monkeypatch, {"decision": "reject"}) == {"decision": "reject"}


def test_decision_is_trimmed_and_case_insensitive(monkeypatch):
    assert run(monkeypatch, {"decision": "  APPROVE "})["decision"] == "approve"


@pytest.mark.parametrize("bad", ["yes", "", "approved", "aprove"])
def test_unclear_decision_becomes_reject(monkeypatch, bad):
    assert run(monkeypatch, {"decision": bad})["decision"] == "reject"


def test_missing_decision_becomes_reject(monkeypatch):
    assert run(monkeypatch, {})["decision"] == "reject"


def test_edit_replaces_draft(monkeypatch):
    result = run(monkeypatch, {"decision": "edit", "draft": "My version"})
    assert result == {"decision": "edit", "draft": "My version"}


def test_approve_does_not_change_draft(monkeypatch):
    assert "draft" not in run(monkeypatch, {"decision": "approve"})