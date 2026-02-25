from collections import defaultdict
from .utils import load_orders


def calculate_total_revenue(file_path: str) -> float:
    orders = load_orders(file_path)
    return sum(order["price"] * order["quantity"] for order in orders)


def calculate_revenue_by_category(file_path: str) -> dict:
    orders = load_orders(file_path)
    result = defaultdict(float)

    for order in orders:
        result[order["category"]] += order["price"] * order["quantity"]

    return dict(result)
