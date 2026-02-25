from app.service import calculate_total_revenue
from app.config import DATA_FILE_PATH


def main():
    total = calculate_total_revenue(DATA_FILE_PATH)
    print(f"Total revenue: {total}")
