from decimal import Decimal
from datetime import date


class CategoryNotFound(Exception):
    """Выбрасываем исключение если категории нет"""

    def __init__(self, category_name: str):
        super().__init__(f"Категории с названием {category_name} нет")
        self.category_name = category_name


class Repository:
    def __init__(self, conn):
        self.conn = conn

    def add(
        self, amount: Decimal, category: str, spent_at: date, note: str | None = None
    ) -> int:
        """Добавление новой траты"""
        category_id = self._get_category_id(category)
        with self.conn.cursor() as cur:
            cur.execute(
                """
                INSERT INTO expenses (amount, category_id, note, spent_at) 
                VALUES (%s, %s, %s, %s) 
                RETURNING id;
                """,
                (amount, category_id, note, spent_at),
            )
            row = cur.fetchone()
            return row[0]

    def _get_category_id(self, category: str):
        """Проверка, что категория существует"""
        with self.conn.cursor() as cur:
            cur.execute("select id from categories where name = %s", (category,))
            result = cur.fetchone()
            if result is None:
                raise CategoryNotFound(category)
            else:
                return result[0]

    def categories(self) -> list[str]:
        """Выводит все доступные категории"""
        with self.conn.cursor() as cur:
            cur.execute("""
                SELECT name 
                FROM categories 
                ORDER BY name ASC
            """)
            rows = cur.fetchall()
            result = [i[0] for i in rows]
            return result

    def total(self, date_from: date, date_to: date) -> Decimal:
        """Сумма трат за период."""
        with self.conn.cursor() as cur:
            cur.execute(
                """
                SELECT COALESCE(SUM(amount), 0)
                FROM expenses
                WHERE spent_at BETWEEN %s AND %s
                """,
                (date_from, date_to),
            )
            row = cur.fetchone()
            return row[0]

    def report(self, date_from: date, date_to: date):
        """Суммы по категориям"""
        with self.conn.cursor() as cur:
            cur.execute(
                """
                SELECT c.name, SUM(e.amount) AS total_amount
                FROM expenses e
                JOIN categories c ON e.category_id = c.id
                WHERE e.spent_at BETWEEN %s AND %s
                GROUP BY c.name
                ORDER BY total_amount DESC;
                """,
                (date_from, date_to),
            )

            row = cur.fetchall()
            result = {i[0]: i[1] for i in row}

            return result
