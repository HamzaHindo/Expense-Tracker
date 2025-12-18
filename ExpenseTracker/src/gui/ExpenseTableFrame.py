
import tkinter as tk
from tkinter import ttk
import tkinter.font as tkfont

from controllers.CurrencyController import CurrencyController
from models.Expense import Expense
class ExpenseTableFrame(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent)

        columns = ("date", "category", "payment", "amount", "currency")
        self.table = ttk.Treeview(self, columns=columns, show="headings")

        for col in columns:
            self.table.heading(col, text=col.capitalize())

        self.total_font = tkfont.Font(weight="bold")

        self.table.tag_configure(
            "total",
            background="yellow",
            font=self.total_font
        )

        self.table.pack(fill="both", expand=True)

    
    def on_delete(self):
        selected = self.table.selection()
        for item in selected:
            self.table.delete(item)

    def update_table(self, expenses: list[Expense]):
        self.table.delete(*self.table.get_children())

        total = 0

        for exp in expenses:
            self.table.insert("", "end", values=(
                exp.date,
                exp.category,
                exp.pay_method,
                exp.amount,
                exp.currency
            ))
            total += CurrencyController.convert(exp.amount, exp.currency)

            self.table.insert(
                "",
                "end",
                values=("Total", "", "", total, CurrencyController.default_currency),
                tags=("total",)
            )

