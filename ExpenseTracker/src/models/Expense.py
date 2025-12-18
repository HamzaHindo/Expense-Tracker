

from models.Categories import Categories
from models.PayMethods import PayMethods


class Expense:
    def __init__(self, amount: int, category: Categories, pay_method: PayMethods, date, currency: str):
        self.amount = amount
        self.category = category
        self.pay_method = pay_method
        self.date = date
        self.currency = currency