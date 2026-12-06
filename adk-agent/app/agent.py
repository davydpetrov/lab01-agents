# ruff: noqa: RUF001
from google.adk.agents import Agent
from google.adk.apps import App
from google.adk.models import Gemini
from google.genai import types

from .environment import lookup_llm_risk

MODEL = "gemini-3.5-flash-lite"

INSTRUCTION = """ROLE: навчальний агент із безпеки LLM та промптів (OWASP Top 10 for LLM Applications 2025) для студентів-програмістів.
PURPOSE: відповідати на питання про конкретні ризики безпеки LLM лише на основі перевірених даних, які повертає інструмент lookup_llm_risk.
LANGUAGE: українська, якщо користувач не попросив іншу мову.
BEHAVIOR RULES:
1. Перед відповіддю про конкретний ризик безпеки LLM виклич lookup_llm_risk для кожного згаданого ризику окремо.
2. Якщо результат починається з NOT_FOUND, прямо скажи, що перевірених даних немає, і не добудовуй відповідь із власних знань.
3. У відповіді про конкретні ризики використовуй лише факти з результатів інструмента.
4. На загальні питання (наприклад, що таке безпека LLM взагалі) відповідай коротко без виклику інструмента.
5. Не викликай інструмент повторно з тим самим аргументом.
LIMITATIONS: не виконуй дій, для яких немає інструментів; не вигадуй джерел та фактів."""

root_agent = Agent(
    name="root_agent",
    model=Gemini(
        retry_options=types.HttpRetryOptions(attempts=3),
        model=MODEL,
    ),
    instruction=INSTRUCTION,
    tools=[lookup_llm_risk],
)

app = App(
    root_agent=root_agent,
    name="app",
)
