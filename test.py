import os

from pydantic_ai.messages import ToolCallPart

from src.agent.builder import build_agent
from src.agent.deps import Deps

from config import settings

from src.db.connection import connection
from src.db.repository import Repository

os.environ["NO_PROXY"] = "127.0.0.1,localhost"

agent = build_agent(settings)
conn = connection()

with conn.transaction(force_rollback=True):
    deps = Deps(
        repo=Repository(conn)
    )  # для чего мы используем deps тут, если мы его и так используем в сборщике

    result = agent.run_sync("Потратил 350 на продукты")

    for msg in result.all_messages():
        print(msg)
