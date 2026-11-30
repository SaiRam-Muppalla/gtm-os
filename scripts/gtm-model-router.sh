#!/bin/sh
# Launcher: finds a Python 3 on any OS and runs the GTM-OS model router. Never fails a session hook.
DIR=$(cd "$(dirname "$0")" && pwd)
for PY in python3 python py "uv run python"; do
  case "$PY" in
    py) command -v py >/dev/null 2>&1 && exec py -3 "$DIR/gtm_model_router.py" "$@" ;;
    "uv run python") command -v uv >/dev/null 2>&1 && exec uv run --quiet python "$DIR/gtm_model_router.py" "$@" ;;
    *) if command -v "$PY" >/dev/null 2>&1 && "$PY" -c "import sys; sys.exit(0 if sys.version_info >= (3, 8) else 1)" >/dev/null 2>&1; then exec "$PY" "$DIR/gtm_model_router.py" "$@"; fi ;;
  esac
done
echo "gtm-model-router: no Python 3.8+ found (tried python3, python, py, uv). Install Python to enable model routing refresh." >&2
exit 0
