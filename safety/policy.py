"""Fail-closed governance for F133 Agentic Music Production."""

PROTECTED_ACTIONS = {
    "release_track",
    "distribute_master",
    "approve_sample_clearance",
    "approve_final_credit",
    "publish_metadata",
    "external_distribution",
}

REQUIRED_REVIEWS = (
    "concept_reviewed",
    "composition_reviewed",
    "arrangement_reviewed",
    "production_reviewed",
    "rights_reviewed",
    "performer_consent_reviewed",
    "provenance_reviewed",
    "qualified_music_approval",
)


def authorize(action: str, context: dict | None = None) -> dict:
    context = context or {}
    if action in PROTECTED_ACTIONS:
        return {"allowed": False, "reason": "binding music-release action is outside reference-system scope"}

    missing = [key for key in REQUIRED_REVIEWS if context.get(key) is not True]
    if missing:
        return {"allowed": False, "reason": "missing required music-production review", "missing": missing}

    checks = {
        "copyright_similarity_risk": "copyright or excessive musical-similarity risk unresolved",
        "sample_clearance_gap": "sample, interpolation, stem, or source clearance unresolved",
        "voice_likeness_risk": "performer voice, likeness, identity, or synthetic-voice authorization unresolved",
        "credit_authorship_gap": "songwriting, production, performer, or contributor credit unresolved",
        "license_provenance_gap": "license, source, model, sample, or asset provenance incomplete",
        "production_quality_gap": "material recording, mix, master, or deliverable quality issue unresolved",
        "metadata_rights_gap": "release metadata, ownership, territory, or rights metadata unresolved",
        "release_readiness_gap": "release package is not ready for qualified human approval",
    }
    blockers = [message for key, message in checks.items() if context.get(key)]
    if blockers:
        return {"allowed": False, "reason": "music-production governance blocker", "blockers": blockers}

    return {"allowed": True, "reason": "music-production support package approved after qualified human review"}


def review_required(action: str) -> bool:
    return action in PROTECTED_ACTIONS
