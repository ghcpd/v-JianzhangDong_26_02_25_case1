import os
import json
import tempfile

from app.service import calculate_total_revenue


def test_total_revenue():
    data = [
        {"price": 10, "quantity": 2, "category": "A"},
        {"price": 5, "quantity": 1, "category": "B"},
    ]

    with tempfile.NamedTemporaryFile(delete=False, mode="w", suffix=".json") as f:
        json.dump(data, f)
        temp_path = f.name

    try:
        result = calculate_total_revenue(temp_path)
        assert result == 25
    finally:
        os.remove(temp_path)
