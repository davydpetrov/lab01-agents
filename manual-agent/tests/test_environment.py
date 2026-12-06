from agent.environment import NOT_FOUND, lookup_llm_risk


def test_existing_risk():
    assert lookup_llm_risk("prompt-injection").startswith("prompt-injection:")


def test_name_is_normalized():
    assert lookup_llm_risk(" Excessive_Agency ").startswith("excessive-agency:")


def test_unknown_risk():
    assert lookup_llm_risk("sql-injection").startswith(NOT_FOUND)
