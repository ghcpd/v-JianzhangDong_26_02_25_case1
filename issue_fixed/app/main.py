"""Top-level CLI entry point."""
from pathlib import Path
from typing import Optional

from app.config import DATA_FILE_PATH
from app.service import calculate_total_revenue


def main(file_path: Optional[str] = None) -> float:
    """Compute total revenue for the given JSON file.

    Parameters
    ----------
    file_path: optional path to a JSON data file; if omitted, uses `config.DATA_FILE_PATH`.

    Returns
    -------
    float: the computed total revenue
    """

    data_path = Path(file_path) if file_path else Path(DATA_FILE_PATH)
    total = calculate_total_revenue(str(data_path))
    return total


def cli():
    """Console entry (order-stats)."""

    import argparse

    parser = argparse.ArgumentParser(description="Compute total revenue from orders JSON")
    parser.add_argument(
        "file",
        nargs="?",
        default=None,
        help="Path to JSON file (defaults to config.DATA_FILE_PATH)",
    )
    args = parser.parse_args()

    total = main(args.file)
    print(f"Total revenue: {total}")
    return total


if __name__ == "__main__":
    cli()
