from collections import defaultdict
from typing import Dict, List

from app.utils import load_orders


def calculate_total_revenue(file_path: str) -> float:
    orders = load_orders(file_path)
    return sum(order["price"] * order["quantity"] for order in orders)


def calculate_revenue_by_category(file_path: str) -> Dict[str, float]:
    orders = load_orders(file_path)
    result: Dict[str, float] = defaultdict(float)

    for order in orders:
        result[order["category"]] += order["price"] * order["quantity"]

    return dict(result)
