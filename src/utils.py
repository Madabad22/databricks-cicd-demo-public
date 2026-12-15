def add_tax(price: float, rate: float = 0.18) -> float:
    return round(price * (1 + rate), 2)