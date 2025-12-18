from models.Expense import Expense


class ExpenseController:
    def __init__(self, manager, view):
        self.manager = manager
        self.view = view

    def add_expense_clicked(self, currency, date, category, amount, payment):
        expense = Expense(date=date, category=category, amount=amount, pay_method=payment, currency=currency)
        self.manager.add_expense(expense)
        self.view.refresh_table(self.manager.get_expenses())

    def on_delete(self):
        selected = self.view.table_frame.table.selection()
        for item in selected:
            self.manager.delete_expense(self.view.table_frame.table.item(item, "values")[0])
        self.view.refresh_table(self.manager.get_expenses())