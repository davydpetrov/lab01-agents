import pytest
from agent.errors import DecisionError
from agent.validator import validate_decision


def test_valid_lookup():
    validate_decision({"action": "lookup_llm_risk", "arguments": {"name": "prompt-injection"}})


@pytest.mark.parametrize("decision", [
    {"action": "delete_files", "arguments": {}},
    {"action": "lookup_llm_risk", "arguments": {}},
    {"action": "lookup_llm_risk", "arguments": {"name": 42}},
    {"action": "finish"},
])
def test_invalid_decisions(decision):
    with pytest.raises(DecisionError):
        validate_decision(decision)
