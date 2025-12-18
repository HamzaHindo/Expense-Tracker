from enum import Enum

class PayMethods(Enum):
    CASH = 1
    CREDIT_CARD = 2
    PAYPAL = 3
    
    @property
    def label(self):
        return self.name.replace("_", " ").title()