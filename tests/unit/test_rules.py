from linkedin_agent.config import BANNED_PHRASES, MAX_POST_LENGTH
from linkedin_agent.nodes.rules import rules_node


def test_clean_draft_passes():
    result = rules_node({"draft": "A short, clear post. #testing"})
    assert result == {"passed": True, "feedback": ""}


def test_empty_draft_fails():
    result = rules_node({"draft": ""})
    assert result["passed"] is False
    assert "empty" in result["feedback"]


def test_whitespace_draft_fails():
    result = rules_node({"draft": "   \n  "})
    assert result["passed"] is False


def test_draft_at_length_limit_passes():
    result = rules_node({"draft": "a" * MAX_POST_LENGTH})
    assert result["passed"] is True


def test_draft_over_length_limit_fails():
    result = rules_node({"draft": "a" * (MAX_POST_LENGTH + 1)})
    assert result["passed"] is False


def test_three_hashtags_pass():
    result = rules_node({"draft": "Post #one #two #three"})
    assert result["passed"] is True


def test_four_hashtags_fail():
    result = rules_node({"draft": "Post #one #two #three #four"})
    assert result["passed"] is False
    assert "hashtags" in result["feedback"]


def test_banned_phrase_fails_regardless_of_case():
    phrase = BANNED_PHRASES[0]
    result = rules_node({"draft": f"This is {phrase.upper()}."})
    assert result["passed"] is False
    assert phrase in result["feedback"]


def test_multiple_problems_are_all_reported():
    draft = f"{BANNED_PHRASES[0]} #one #two #three #four"
    result = rules_node({"draft": draft})
    assert BANNED_PHRASES[0] in result["feedback"]
    assert "hashtags" in result["feedback"]