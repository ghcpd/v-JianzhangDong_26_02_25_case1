import json
from pathlib import Path
from typing import Any, List, Dict


def load_orders(file_path: str) -> List[Dict[str, Any]]:
    """Load orders from a JSON file.

    Accepts string paths or `Path` objects. Returns a list of dicts.
    """

    path = Path(file_path)
    with path.open("r", encoding="utf-8") as f:
        return json.load(f)
