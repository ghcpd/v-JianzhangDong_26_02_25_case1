"""Ensure project root is importable.

This makes `import app` work when running `pytest` without installing the package.
Python automatically imports `sitecustomize` if found on `sys.path`.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
