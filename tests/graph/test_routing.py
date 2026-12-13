from langgraph.graph import END

from linkedin_agent.config import MAX_REVISIONS
from linkedin_agent.graph import after_approval, after_critic, after_rules


def test_rules_pass_goes_to_critic():
    assert after_rules({"passed": True, "revisions": 0}) == "critic"


def test_rules_fail_retries_while_revisions_remain():
    assert after_rules({"passed": False, "revisions": 0}) == "writer"


def test_rules_fail_at_limit_goes_to_approval():
    assert after_rules({"passed": False, "revisions": MAX_REVISIONS}) == "approval"


def test_critic_pass_goes_to_approval():
    assert after_critic({"passed": True, "revisions": 0}) == "approval"


def test_critic_fail_retries():
    assert after_critic({"passed": False, "revisions": 0}) == "writer"


def test_critic_fail_at_limit_goes_to_approval():
    assert after_critic({"passed": False, "revisions": MAX_REVISIONS}) == "approval"


def test_edit_goes_back_to_rules():
    assert after_approval({"decision": "edit"}) == "rules"


def test_approve_and_reject_end():
    assert after_approval({"decision": "approve"}) == END
    assert after_approval({"decision": "reject"}) == END