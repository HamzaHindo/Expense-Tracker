import requests
class CurrencyController:
    _rates = None
    _last_updated = None
    default_currency = "USD"


    @classmethod
    def update_rates(cls):
        response = requests.get(f"https://api.exchangerate-api.com/v4/latest/{cls.default_currency}")
        response = response.json()
        cls._rates = response["rates"]
        cls._last_updated = response["date"]

    @classmethod
    def get_rates(cls):
        if cls._rates is None:
            cls.update_rates()
        return cls._rates

    @classmethod
    def convert(cls, amount: int, from_currency: str):
        return int(amount) / cls.get_rates()[from_currency]