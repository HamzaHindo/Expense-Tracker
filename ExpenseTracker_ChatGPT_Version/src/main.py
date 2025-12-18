import tkinter as tk
from controllers.ExpenseController import ExpenseController
from gui.MainView import MainView
from gui.App import App
from database.database import Database

def main():
    # Initialize the database
    db = Database('expenses.db')
    
    # Create the main application window
    app = App()
    app.title("Expense Tracker")
    app.geometry("1000x700")
    
    try:
        # Initialize controller
        controller = ExpenseController()
        
        # Create and configure the main view
        view = MainView(app, controller)
        controller.set_view(view)
        
        # Load initial data
        view.refresh_table(controller.get_expenses())
        
        # Start the application
        view.pack(fill="both", expand=True)
        app.mainloop()
        
    except Exception as e:
        # Show error message if initialization fails
        error_label = tk.Label(
            app,
            text=f"Failed to initialize application: {str(e)}",
            fg="red",
            wraplength=400
        )
        error_label.pack(padx=20, pady=20)
        app.mainloop()

if __name__ == "__main__":
    main()
