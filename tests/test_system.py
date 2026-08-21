from orchestration.orchestrator import run
def test_gate(): assert not run({})['rights']['approved']
