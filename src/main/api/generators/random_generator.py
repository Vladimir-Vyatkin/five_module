import random


def random_deposit_amount(min_value: float = 1000, max_value: float = 9000) -> float:
    return round(random.uniform(min_value, max_value), 2)


def random_credit_amount(min_value: float = 5000, max_value: float = 15000) -> float:
    return round(random.uniform(min_value, max_value), 2)