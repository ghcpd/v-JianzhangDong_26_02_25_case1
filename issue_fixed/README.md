# order-stats (cleaned)

## 🧹 What changed
- Unified dependency management via `pyproject.toml`; `requirements.txt` now simply points to `-e .[dev]` to avoid drift.
- Removed dead `old_script.py`; added a single canonical entry point (`order-stats` console script and `python -m app`).
- Fixed import paths to use package-qualified imports (`app.service`, `app.config`).
- Added robust `config.DATA_FILE_PATH` resolution using `pathlib` to make relative paths reliable.
- Added `logs/` directory for test run outputs.

## 🚀 Quick start
```bash
# from this folder
python -m venv .venv
. .venv/Scripts/activate  # Windows PowerShell: .venv\Scripts\Activate.ps1
pip install -e .  # installs the package + extras defined in pyproject.toml
# or: pip install -r requirements.txt  # quick minimal install (pytest only)

# run CLI
order-stats  # or: python -m app

# run tests (pytest)
pytest  # outputs to console; see logs/test_results.txt for last run```

## 🔧 Project layout
```
issue_fixed/
  app/
    __init__.py
    __main__.py
    config.py
    main.py
    service.py
    utils.py
  scripts/
    run.py
  tests/
    test_service.py
    test_integration.py
  logs/
    test_results.txt   # produced by `pytest | tee logs/test_results.txt`
```

## ✅ Dependency strategy
- Runtime dependencies live in `pyproject.toml` `[project.dependencies]`.
- Optional extras live in `[project.optional-dependencies]` and are mirrored in `setup.cfg`.
- `requirements.txt` intentionally references `-e .[dev]` to keep a single source of truth.

> ℹ️ If you prefer pinned lockfiles, generate them with `pip-compile requirements.in --output-file=requirements.txt`.
