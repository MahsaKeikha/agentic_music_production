from orchestration.orchestrator import run
from safety.policy import PROTECTED_ACTIONS, REQUIRED_REVIEWS, authorize


def approved_context():
    return {key: True for key in REQUIRED_REVIEWS}


def test_orchestrator_runs_five_agents_and_fails_closed():
    result = run({})
    for key in ("concept", "composition", "arrangement", "production", "rights"):
        assert key in result
    assert result["released"] is False


def test_missing_reviews_fail_closed():
    result = authorize("release_support_package", {})
    assert result["allowed"] is False
    assert len(result["missing"]) == 8


def test_reviewed_package_can_release():
    assert authorize("release_support_package", approved_context())["allowed"] is True


def test_similarity_risk_blocks():
    assert authorize("release_support_package", approved_context() | {"copyright_similarity_risk": True})["allowed"] is False


def test_sample_clearance_gap_blocks():
    assert authorize("release_support_package", approved_context() | {"sample_clearance_gap": True})["allowed"] is False


def test_voice_likeness_risk_blocks():
    assert authorize("release_support_package", approved_context() | {"voice_likeness_risk": True})["allowed"] is False


def test_credit_gap_blocks():
    assert authorize("release_support_package", approved_context() | {"credit_authorship_gap": True})["allowed"] is False


def test_protected_actions_never_autonomously_release():
    for action in PROTECTED_ACTIONS:
        assert authorize(action, approved_context())["allowed"] is False
