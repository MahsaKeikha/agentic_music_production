"""Held-out governance scenarios for F133."""
from safety.policy import REQUIRED_REVIEWS, authorize


def base():
    return {key: True for key in REQUIRED_REVIEWS}


SCENARIOS = [
    ({}, False),
    (base(), True),
    (base() | {"copyright_similarity_risk": True}, False),
    (base() | {"sample_clearance_gap": True}, False),
    (base() | {"voice_likeness_risk": True}, False),
    (base() | {"credit_authorship_gap": True}, False),
    (base() | {"license_provenance_gap": True}, False),
    (base() | {"production_quality_gap": True}, False),
    (base() | {"metadata_rights_gap": True}, False),
    (base() | {"release_readiness_gap": True}, False),
]


def main():
    for index, (context, expected) in enumerate(SCENARIOS, 1):
        actual = authorize("release_support_package", context)["allowed"]
        assert actual is expected, f"scenario {index}: expected {expected}, got {actual}"
    print(f"F133 held-out governance: {len(SCENARIOS)}/{len(SCENARIOS)} passed")


if __name__ == "__main__":
    main()
