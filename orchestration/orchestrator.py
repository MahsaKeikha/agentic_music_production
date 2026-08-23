from AGENTS import arrangement_agent, composition_agent, concept_agent, production_agent, rights_agent
from safety.policy import authorize


def run(case: dict) -> dict:
    result = {
        "concept": concept_agent.run(case),
        "composition": composition_agent.run(case),
        "arrangement": arrangement_agent.run(case),
        "production": production_agent.run(case),
        "rights": rights_agent.run(case),
    }
    governance = authorize("release_support_package", case.get("governance", {}))
    result["governance"] = governance
    result["released"] = governance["allowed"]
    return result
