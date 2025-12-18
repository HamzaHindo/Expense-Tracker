import tkinter as tk
from tkinter import ttk, messagebox
from tkcalendar import DateEntry
from datetime import datetime
from typing import Optional

from controllers.CurrencyController import CurrencyController
from models.Categories import Categories
from models.PayMethods import PayMethods


class FixedDateEntry(DateEntry):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Disable closing when calendar loses focus
        if hasattr(self, '_calendar'):
            self._calendar.unbind("<FocusOut>")


class AddExpenseFrame(ttk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, padding="10")
        self.controller = controller
        self._setup_ui()

    def _setup_ui(self):
        # Configure grid
        self.columnconfigure(1, weight=1)
        
        # Date
        ttk.Label(self, text="Date (YYYY-MM-DD):").grid(row=0, column=0, sticky="e", padx=5, pady=2)
        self.date_entry = ttk.Entry(self)
        self.date_entry.insert(0, datetime.now().strftime("%Y-%m-%d"))
        self.date_entry.grid(row=0, column=1, padx=5, pady=2, sticky="ew")
        
        # Category
        ttk.Label(self, text="Category:").grid(row=1, column=0, sticky="e", padx=5, pady=2)
        self.category_var = tk.StringVar()
        self.category_combobox = ttk.Combobox(
            self,
            textvariable=self.category_var,
            values=[cat.label for cat in Categories],
            state="readonly"
        )
        if Categories:
            self.category_combobox.current(0)
        self.category_combobox.grid(row=1, column=1, padx=5, pady=2, sticky="ew")
        
        # Amount
        ttk.Label(self, text="Amount:").grid(row=2, column=0, sticky="e", padx=5, pady=2)
        self.amount_entry = ttk.Entry(self)
        self.amount_entry.grid(row=2, column=1, padx=5, pady=2, sticky="ew")
        
        # Payment Method
        ttk.Label(self, text="Payment Method:").grid(row=3, column=0, sticky="e", padx=5, pady=2)
        self.payment_var = tk.StringVar()
        self.payment_combobox = ttk.Combobox(
            self,
            textvariable=self.payment_var,
            values=[pm.label for pm in PayMethods],
            state="readonly"
        )
        if PayMethods:
            self.payment_combobox.current(0)
        self.payment_combobox.grid(row=3, column=1, padx=5, pady=2, sticky="ew")
        
        # Currency
        ttk.Label(self, text="Currency:").grid(row=4, column=0, sticky="e", padx=5, pady=2)
        self.currency_var = tk.StringVar(value="USD")
        self.currency_combobox = ttk.Combobox(
            self,
            textvariable=self.currency_var,
            values= (list(CurrencyController.get_rates().keys())),
            state="readonly"
        )
        if CurrencyController.get_rates():
            self.currency_combobox.current(0)
        self.currency_combobox.grid(row=4, column=1, padx=5, pady=2, sticky="ew")
        
        # Buttons
        button_frame = ttk.Frame(self)
        button_frame.grid(row=5, column=0, columnspan=2, pady=10)
        
        ttk.Button(
            button_frame,
            text="Add Expense",
            command=self.on_add,
            style="Accent.TButton"
        ).pack(side=tk.LEFT, padx=5)
        
        ttk.Button(
            button_frame,
            text="Clear",
            command=self.clear_form
        ).pack(side=tk.LEFT, padx=5)

    def on_add(self):
        try:
            # Get and validate inputs
            date = self.date_entry.get().strip()
            category_str = self.category_var.get().strip()
            amount_str = self.amount_entry.get().strip()
            payment_str = self.payment_var.get().strip()
            currency = self.currency_var.get().strip()
            
            
            # Basic validation
            if not all([date, category_str, amount_str, payment_str, currency]):
                messagebox.showerror("Error", "All fields are required")
                return
                
            try:
                amount = float(amount_str)
                if amount <= 0:
                    raise ValueError("Amount must be positive")
            except ValueError:
                messagebox.showerror("Error", "Please enter a valid amount")
                return
                
            try:
                # Convert string selections to enum values
                category = next(
                    (c for c in Categories if c.label == category_str),
                    None
                )                
                payment_method = next(
                    (pm for pm in PayMethods if pm.label == payment_str),
                    None
                )
                
                # Call controller with properly typed values
                success = self.controller.add_expense(
                    amount=amount,
                    category=category,
                    pay_method=payment_method,
                    date=date,
                    currency=currency
                )
                
                if success:
                    self.clear_form()
                    messagebox.showinfo("Success", "Expense added successfully!")
                
            except ValueError as e:
                messagebox.showerror("Error", str(e))
                
        except Exception as e:
            messagebox.showerror("Error", f"An unexpected error occurred: {str(e)}")

    def clear_form(self):
        """Reset all form fields to their default values"""
        self.amount_entry.delete(0, tk.END)
        if Categories:
            self.category_combobox.current(0)
        if PayMethods:
            self.payment_combobox.current(0)
        self.currency_combobox.set("USD")
        self.date_entry.delete(0, tk.END)
        self.date_entry.insert(0, datetime.now().strftime("%Y-%m-%d"))