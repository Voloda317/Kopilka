from datetime import date
from decimal import Decimal
from typing import Annotated

from pydantic import Field
from pydantic_ai import RunContext

from src.agent.deps import Deps
from src.db.repository import CategoryNotFound


def add_expense(
    ctx: RunContext[Deps],
    amount: Annotated[Decimal, Field(gt=0)],
    category: str,
    note: str | None = None,
    spent_at: date | None = None,
) -> dict:
    """Записывает трату пользователя в базу.

    Вызывай, когда пользователь сообщает, что что-то купил или потратил деньги.

    Args:
        amount: Сумма траты в рублях, больше нуля.
        category: Категория траты, строго одна из списка доступных категорий.
        note: Короткая заметка: где или на что потрачено, например «Пятёрочка».
            Может быть пустой.
        spent_at: Дата траты в формате ГГГГ-ММ-ДД. Если пользователь не назвал
            дату, не передавай её: будет подставлена сегодняшняя.
    """

    if spent_at is None:
        spent_at = date.today()

    try:
        expense_id = ctx.deps.repo.add(
            amount=amount, category=category, note=note, spent_at=spent_at
        )

    except CategoryNotFound:
        return {
            "error": f"Категории {category} не нашли",
            "available": ctx.deps.repo.categories(),
        }

    return {
        "expense_id": expense_id,
        "amount": amount,
        "category": category,
        "spent_at": spent_at.isoformat(),
    }
