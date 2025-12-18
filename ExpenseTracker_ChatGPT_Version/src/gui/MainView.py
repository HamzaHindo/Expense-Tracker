import tkinter as tk
from tkinter import messagebox

from gui.AddExpensesFrame import AddExpenseFrame
from gui.ExpenseTableFrame import ExpenseTableFrame

class MainView(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller

        self.add_frame = AddExpenseFrame(self, controller)
        self.table_frame = ExpenseTableFrame(self, controller)

        self.add_frame.pack(fill="x", padx=10, pady=10)
        self.table_frame.pack(fill="both", expand=True, padx=10, pady=10)

    def refresh_table(self, expenses):
        """Refresh the table with the given expenses"""
        self.table_frame.update_table(expenses)

    def show_error(self, message: str):
        """Display an error message to the user
        
        Args:
            message: The error message to display
        """
        messagebox.showerror("Error", message)

    def show_info(self, title: str, message: str):
        """Display an informational message to the user
        
        Args:
            title: The title of the message box
            message: The message to display
        """
        messagebox.showinfo(title, message)