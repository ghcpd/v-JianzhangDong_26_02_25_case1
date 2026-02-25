from .service import calculate_total_revenue
from .config import DATA_FILE_PATH


def main():
    total = calculate_total_revenue(DATA_FILE_PATH)
    print(f"Total revenue: {total}")


if __name__ == "__main__":
    main()
