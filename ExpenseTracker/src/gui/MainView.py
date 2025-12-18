
from gui.AddExpensesFrame import AddExpenseFrame
from gui.ExpenseTableFrame import ExpenseTableFrame
import tkinter as tk

class MainView(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller

        self.add_frame = AddExpenseFrame(self, controller)
        self.table_frame = ExpenseTableFrame(self)

        self.add_frame.pack(fill="x", padx=10, pady=10)
        self.table_frame.pack(fill="both", expand=True, padx=10, pady=10)

    def refresh_table(self, expenses):
        self.table_frame.update_table(expenses)

           