from datetime import datetime
from typing import Optional, Dict, Any
import uuid
from models.Categories import Categories
from models.PayMethods import PayMethods

class Expense:
    def __init__(
        self, 
        amount: float, 
        category: Categories, 
        pay_method: PayMethods, 
        date: str, 
        currency: str,
        description: str = '',
        id: Optional[int] = uuid.uuid4()
    ):
        self.id = id
        self.amount = amount
        self.category = category
        self.pay_method = pay_method
        self.date = date
        self.currency = currency
        self.description = description
        self._validate()

    def _validate(self):
        """Validate expense data"""
        # Validate amount
        if not isinstance(self.amount, (int, float)) or self.amount <= 0:
            raise ValueError("Amount must be a positive number")
        
        # Validate category
        if not isinstance(self.category, Categories):
            # Try to convert string to Categories enum if it's a string
            if isinstance(self.category, str):
                try:
                    self.category = Categories[self.category]
                except KeyError:
                    raise ValueError(f"Invalid category: {self.category}. Must be one of: {[e.name for e in Categories]}")
            else:
                raise ValueError(f"Invalid category type: {type(self.category).__name__}. Must be Categories enum or string")
                
        # Validate payment method
        if not isinstance(self.pay_method, PayMethods):
            # Try to convert string to PayMethods enum if it's a string
            if isinstance(self.pay_method, str):
                try:
                    self.pay_method = PayMethods[self.pay_method]
                except KeyError:
                    raise ValueError(f"Invalid payment method: {self.pay_method}. Must be one of: {[e.name for e in PayMethods]}")
            else:
                raise ValueError(f"Invalid payment method type: {type(self.pay_method).__name__}. Must be PayMethods enum or string")
                
        # Validate date format
        try:
            datetime.strptime(self.date, '%Y-%m-%d')
        except ValueError:
            raise ValueError("Date must be in YYYY-MM-DD format")

    def to_dict(self) -> Dict[str, Any]:
        """Convert expense to dictionary"""
        return {
            'id': self.id,
            'amount': self.amount,
            'category': self.category.value,
            'pay_method': self.pay_method.value,
            'date': self.date,
            'currency': self.currency,
            'description': self.description
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'Expense':
        """Create Expense from dictionary"""
        return cls(
            id=data.get('id'),
            amount=data['amount'],
            category=Categories(data['category']),
            pay_method=PayMethods(data['pay_method']),
            date=data['date'],
            currency=data['currency'],
            description=data.get('description', '')
        )