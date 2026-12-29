from pydantic_ai import Agent
from pydantic_ai.models.ollama import OllamaModel
from pydantic_ai.providers.ollama import OllamaProvider

from src.agent.deps import Deps
from src.agent.tools import add_expense


def build_agent(settings):
    model = OllamaModel(
        settings.MODEL,
        provider=OllamaProvider(base_url=settings.OLLAMA_URL),
    )

    agent = Agent(
        model,
        deps_type=Deps,
        tools=[add_expense],
        instructions=(
            "Ты помощник по учёту расходов. "
            "Траты записывай только через инструмент add_expense. "
            "Отвечай кратко, по-русски."
        ),
    )
    return agent
