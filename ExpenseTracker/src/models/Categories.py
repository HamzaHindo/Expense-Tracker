from enum import Enum

class Categories(Enum):
    LIFE_EXPENSES = 1
    ELECTRICITY = 2
    GAS = 3
    RENTAL = 4
    GROCERY = 5
    CHARITY = 6
    EDUCATION = 7
    SAVINGS = 8

    @property
    def label(self):
        return self.name.replace("_", " ").title()