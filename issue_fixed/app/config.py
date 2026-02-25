"""Configuration for app paths and defaults."""
from pathlib import Path

# Project root: two levels up from this file (app/config.py)
PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = PROJECT_ROOT / "data"
DATA_FILE_PATH = DATA_DIR / "orders.json"

# Ensure the data directory exists (no-op if already exists)
DATA_DIR.mkdir(parents=True, exist_ok=True)
