
import tkinter as tk
from tkinter import ttk
import tkinter.font as tkfont

from controllers.CurrencyController import CurrencyController
from database import database
from models.Expense import Expense
class ExpenseTableFrame(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller
        # Add 'id' as the first column but keep it hidden
        columns = ("id", "date", "category", "payment", "amount", "currency")
        self.table = ttk.Treeview(self, columns=columns, show="headings")
        self.table.column("id", width=0, stretch=tk.NO)  # Hide the ID column

        for col in columns:
            self.table.heading(col, text=col.capitalize())

        self.total_font = tkfont.Font(weight="bold")

        self.table.tag_configure(
            "total",
            background="yellow",
            font=self.total_font
        )

        self.table.bind('<Delete>', lambda e: self.on_delete())
        self.table.bind('<BackSpace>', lambda e: self.on_delete())

        self.table.pack(fill="both", expand=True)


    def on_delete(self, event=None):
        selected = self.table.selection()
        if not selected:
            return  # No selection, nothing to delete
        
        try:
            # Get the ID from the hidden first column
            expense_id = int(self.table.item(selected[0])['values'][0])
            
            from tkinter import messagebox
            if messagebox.askyesno(
                "Confirm Delete",
                "Are you sure you want to delete the selected expense?",
                parent=self
            ):
                # Delete from database
                success = self.controller.delete_expense(expense_id)
                if success:
                    # Remove from the table view
                    for item in selected:
                        self.table.delete(item)
                    messagebox.showinfo("Success", "Expense deleted successfully", parent=self)
                else:
                    messagebox.showerror("Error", "Failed to delete expense", parent=self)
        except Exception as e:
            from tkinter import messagebox
            messagebox.showerror("Error", f"Error deleting expense: {str(e)}", parent=self)

    def update_table(self, expenses):
        """Update the table with the given expenses and show a single total at the bottom"""
        # Clear existing items
        self.table.delete(*self.table.get_children())
        total = 0
        
        # Add expenses to the table
        for exp in expenses:
            self.table.insert("", "end", values=(
                exp.id,  # Include ID as hidden first column
                exp.date,
                exp.category.name if hasattr(exp.category, 'name') else exp.category,
                exp.pay_method.name if hasattr(exp.pay_method, 'name') else exp.pay_method,
                exp.amount,
                exp.currency
            ))
            total += exp.amount if exp.currency == "USD" else CurrencyController.convert(exp.amount, exp.currency)
        
        # Add total row (with empty ID)
        self.table.insert(
            "",
            "end",
            values=("", "TOTAL", "", "", f"${total:.2f}", "USD"),
            tags=("total",)
        )
        
        # Configure the tag for the total row
        self.table.tag_configure("total", background="#f0f0f0", font=('TkDefaultFont', 10, 'bold'))
