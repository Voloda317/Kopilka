from dataclasses import dataclass

from src.db.repository import Repository


@dataclass
class Deps:
    repo: Repository
