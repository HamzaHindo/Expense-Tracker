from typing import List, Optional, Dict, Any
from models.Expense import Expense, Categories, PayMethods
from database.database import Database
from datetime import datetime

class ExpenseController:
    def __init__(self, db_path: str = 'expenses.db'):
        self.db = Database(db_path)
        self.view = None
        self._current_filters = {}

    def set_view(self, view):
        self.view = view

    def add_expense(
        self,
        amount: float,
        category: Categories,
        pay_method: PayMethods,
        date: str,
        currency: str,
        description: str = ''
    ) -> bool:
        """Add a new expense with validation"""
        try:
            expense = Expense(
                amount=amount,
                category=category,
                pay_method=pay_method,
                date=date,
                currency=currency,
                description=description
            )
            self.db.add_expense(expense)
            self._refresh_view()
            return True
        except ValueError as e:
            if self.view:
                self.view.show_error(str(e))
            return False
        except Exception as e:
            if self.view:
                self.view.show_error(f"Failed to add expense: {str(e)}")
            return False

    def get_expenses(self, filters: Optional[Dict] = None) -> List[Expense]:
        """Get expenses with optional filtering"""
        self._current_filters = filters or {}
        expenses = self.db.get_expenses()
        return self._filter_expenses(expenses)

    def _filter_expenses(self, expenses: List[Expense]) -> List[Expense]:
        """Apply filters to expenses"""
        if not self._current_filters:
            return expenses

        filtered = expenses
        
        if 'category' in self._current_filters:
            filtered = [e for e in filtered if e.category == self._current_filters['category']]
            
        if 'start_date' in self._current_filters:
            start = datetime.strptime(self._current_filters['start_date'], '%Y-%m-%d')
            filtered = [e for e in filtered if datetime.strptime(e.date, '%Y-%m-%d') >= start]
            
        if 'end_date' in self._current_filters:
            end = datetime.strptime(self._current_filters['end_date'], '%Y-%m-%d')
            filtered = [e for e in filtered if datetime.strptime(e.date, '%Y-%m-%d') <= end]
            
        if 'min_amount' in self._current_filters:
            filtered = [e for e in filtered if e.amount >= self._current_filters['min_amount']]
            
        if 'max_amount' in self._current_filters:
            filtered = [e for e in filtered if e.amount <= self._current_filters['max_amount']]
            
        return filtered

    def delete_expense(self, expense_id: int) -> bool:
        """Delete an expense by ID"""
        try:
            success = self.db.delete_expense(expense_id)
            if success:
                self._refresh_view()
            return success
        except Exception as e:
            if self.view:
                self.view.show_error(f"Failed to delete expense: {str(e)}")
            return False

    def get_expense(self, expense_id: int) -> Optional[Expense]:
        """Get a single expense by ID"""
        try:
            return self.db.get_expense(expense_id)
        except Exception as e:
            if self.view:
                self.view.show_error(f"Failed to get expense: {str(e)}")
            return None

    def get_expense_summary(self) -> Dict[str, Any]:
        """Get summary statistics for expenses"""
        expenses = self.get_expenses()
        if not expenses:
            return {
                'total': 0,
                'count': 0,
                'by_category': {},
                'by_payment_method': {}
            }

        total = sum(e.amount for e in expenses)
        by_category = {}
        by_payment_method = {}
        
        for expense in expenses:
            by_category[expense.category.value] = by_category.get(expense.category.value, 0) + expense.amount
            by_payment_method[expense.pay_method.value] = by_payment_method.get(expense.pay_method.value, 0) + expense.amount

        return {
            'total': total,
            'count': len(expenses),
            'average': total / len(expenses) if expenses else 0,
            'by_category': by_category,
            'by_payment_method': by_payment_method
        }

    def _refresh_view(self):
        """Refresh the view with current data"""
        if self.view:
            self.view.refresh_table(self.get_expenses())