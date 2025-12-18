from controllers.ExpenseController import ExpenseController
from gui.MainView import MainView
from gui.App import App
from models.Expense import Expense


class ExpenseManager:
    def __init__(self):
        self.expenses = []

    def add_expense(self, expense: Expense):
        self.expenses.append(expense)

    def get_expenses(self):
        return self.expenses

    def delete_expense(self, expense: Expense):
        self.expenses.remove(expense)

manager = ExpenseManager()
app = App()

controller = ExpenseController(manager, None)
view = MainView(app, controller)
controller.view = view

view.pack(fill="both", expand=True)

app.mainloop()
