
import tkinter as tk
from tkinter import ttk
from tkcalendar import Calendar, DateEntry

from controllers.CurrencyController import CurrencyController
from models.Categories import Categories
from models.PayMethods import PayMethods

class FixedDateEntry(DateEntry):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        # Disable closing when calendar loses focus
        self._calendar.unbind("<FocusOut>")


class AddExpenseFrame(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller
        self.ENTRY_WIDTH = 30

        tk.Label(self, text="Date").grid(row=0, column=0)
        tk.Label(self, text="Category").grid(row=1, column=0)
        tk.Label(self, text="Amount").grid(row=2, column=0)
        tk.Label(self, text="Payment").grid(row=3, column=0)
        tk.Label(self, text="Currency").grid(row=4, column=0)


        self.date_entry = FixedDateEntry(
            self,
            width= self.ENTRY_WIDTH,
            background='darkblue',
            foreground='white',
            borderwidth=2,
            state="readonly"
        )
        self.category_entry = ttk.Combobox(self, width = self.ENTRY_WIDTH)
        self.category_entry['values'] = [category.label for category in Categories]
        self.category_entry.current(0)
        self.amount_entry = tk.Entry(self, width = self.ENTRY_WIDTH + 3)
        self.payment_entry = ttk.Combobox(self, width = self.ENTRY_WIDTH)
        self.payment_entry['values'] = [pay_method.label for pay_method in PayMethods]
        self.payment_entry.current(0)
        self.currency_entry = ttk.Combobox(self, width = self.ENTRY_WIDTH)
        self.currency_entry['values'] = [currency for currency in CurrencyController.get_rates().keys()]
        self.currency_entry.current(0)
    
        self.date_entry.grid(row=0, column=1)
        self.category_entry.grid(row=1, column=1)
        self.amount_entry.grid(row=2, column=1)
        self.payment_entry.grid(row=3, column=1)
        self.currency_entry.grid(row=4, column=1)

        tk.Button(self, text="Add Expense", command=self.on_add).grid(row=5, column=0, padx=10)
        tk.Button(self, text="Delete Expense", command=self.on_delete).grid(row=5, column=1, padx=10)

    def on_add(self):
        self.controller.add_expense_clicked(
            date=self.date_entry.get(),
            category=self.category_entry.get(),
            amount=self.amount_entry.get(),
            payment=self.payment_entry.get(),
            currency=self.currency_entry.get()
        )

    def on_delete(self):
        self.controller.on_delete()