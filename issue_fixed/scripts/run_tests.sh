#!/usr/bin/env bash
set -euo pipefail
LOG_PATH=${1:-logs/test_results.txt}
PROJECT_ROOT=$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)
export PYTHONPATH="$PROJECT_ROOT:${PYTHONPATH:-}"
echo "Using PYTHONPATH=$PYTHONPATH"
pytest tests --disable-warnings -q | tee "$LOG_PATH"
