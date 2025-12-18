import sqlite3
from pathlib import Path
from typing import List, Optional
from models.Expense import Expense

class Database:
    def __init__(self, db_path: str = 'expenses.db'):
        self.db_path = db_path
        self._init_db()

    def _init_db(self):
        with self._get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS expenses (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    date TEXT NOT NULL,
                    category TEXT NOT NULL,
                    amount REAL NOT NULL,
                    pay_method TEXT NOT NULL,
                    currency TEXT NOT NULL,
                    description TEXT DEFAULT '',
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            ''')
            conn.commit()

    def _get_connection(self):
        return sqlite3.connect(self.db_path)

    def add_expense(self, expense: Expense) -> int:
        with self._get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('''
                INSERT INTO expenses (date, category, amount, pay_method, currency, description)
                VALUES (?, ?, ?, ?, ?, ?)
            ''', (expense.date, expense.category.name, expense.amount, 
                 expense.pay_method.name, expense.currency, getattr(expense, 'description', '')))
            conn.commit()
            return cursor.lastrowid

    def get_expenses(self) -> List[Expense]:
        with self._get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('SELECT * FROM expenses ORDER BY date DESC')
            return [Expense(
                id=row[0],
                date=row[1],
                category=row[2],
                amount=row[3],
                pay_method=row[4],
                currency=row[5],
                description=row[6]
            ) for row in cursor.fetchall()]

    def delete_expense(self, expense_id: int) -> bool:
        with self._get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('DELETE FROM expenses WHERE id = ?', (expense_id,))
            conn.commit()
            return cursor.rowcount > 0

    def get_expense(self, expense_id: int) -> Optional[Expense]:
        with self._get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('SELECT * FROM expenses WHERE id = ?', (expense_id,))
            row = cursor.fetchone()
            if row:
                return Expense(
                    id=row[0],
                    date=row[1],
                    category=row[2],
                    amount=row[3],
                    pay_method=row[4],
                    currency=row[5],
                    description=row[6]
                )
            return None
