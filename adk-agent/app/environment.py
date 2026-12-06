# ruff: noqa: RUF001
"""Середовище агента: перевірені відомості про ризики безпеки LLM та промптів.

Детермінований код без LLM.
Джерело фактів: OWASP Top 10 for LLM Applications (2025),
https://genai.owasp.org/llm-top-10/
"""

LLM_RISKS: dict[str, str] = {
    "prompt-injection": (
        "LLM01 Prompt Injection: маніпуляція вхідним промптом (пряма або непряма через "
        "зовнішні дані), яка змушує модель ігнорувати системні інструкції або виконувати "
        "непередбачені дії."
    ),
    "sensitive-info-disclosure": (
        "LLM02 Sensitive Information Disclosure: ненавмисне розкриття конфіденційних даних, "
        "PII, API-ключів або секретів у відповідях моделі чи під час передачі промптів."
    ),
    "improper-output-handling": (
        "LLM05 Improper Output Handling: відсутність валідації або санітизації виводу LLM "
        "перед передачею в інші компоненти, що може призвести до XSS, CSRF або виконання коду."
    ),
    "excessive-agency": (
        "LLM06 Excessive Agency: надання агенту або моделі надмірних прав, інструментів чи "
        "автономності, що дозволяє виконувати небезпечні дії без контролю людини."
    ),
    "system-prompt-leakage": (
        "LLM07 System Prompt Leakage: розкриття прихованих системних інструкцій, внутрішніх "
        "правил або вбудованих облікових даних через спеціально сформовані запити."
    ),
    "misinformation": (
        "LLM09 Misinformation: генерація моделлю неправдивих, вигаданих або оманливих фактів "
        "(галюцинацій), які виглядають правдоподібно."
    ),
    "unbounded-consumption": (
        "LLM10 Unbounded Consumption: неконтрольоване споживання ресурсів, токенів або квот "
        "API через надто довгі запити чи нескінченні цикли, що спричиняє DoS або фінансові втрати."
    ),
}

NOT_FOUND = "NOT_FOUND"


def normalize_name(name: str) -> str:
    """Зводить 'Prompt Injection', 'prompt_injection', ' PROMPT-INJECTION ' до 'prompt-injection'."""
    return name.strip().lower().replace(" ", "-").replace("_", "-")


def lookup_llm_risk(name: str) -> str:
    """Return verified information about one OWASP Top 10 for LLM Applications (2025) risk.

    Use it when the user asks about a specific LLM or prompt security risk such as
    prompt-injection, sensitive-info-disclosure, improper-output-handling,
    excessive-agency, system-prompt-leakage, misinformation, or unbounded-consumption.

    Args:
        name: identifier of the LLM risk, for example "prompt-injection" or "misinformation".

    Returns:
        "<id>: <description>" or a line starting with NOT_FOUND.
    """
    key = normalize_name(name)
    if key not in LLM_RISKS:
        return f"{NOT_FOUND}: no verified information about '{name}'."
    return f"{key}: {LLM_RISKS[key]}"


def list_llm_risks() -> str:
    """Return identifiers of all LLM security risks known to the environment."""
    return ", ".join(sorted(LLM_RISKS))
