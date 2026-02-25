import os
import json
import tempfile

from app.service import calculate_revenue_by_category


def test_category_revenue():
    data = [
        {"price": 10, "quantity": 2, "category": "A"},
        {"price": 5, "quantity": 1, "category": "B"},
        {"price": 3, "quantity": 2, "category": "A"},
    ]

    with tempfile.NamedTemporaryFile(delete=False, mode="w", suffix=".json") as f:
        json.dump(data, f)
        temp_path = f.name

    try:
        result = calculate_revenue_by_category(temp_path)
        assert result["A"] == 26
        assert result["B"] == 5
    finally:
        os.remove(temp_path)
