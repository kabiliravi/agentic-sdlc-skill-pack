#!/usr/bin/env sh
set -eu
cd "$(dirname "$0")"
if command -v python3 >/dev/null 2>&1; then exec python3 -B scripts/cli.py; fi
exec python -B scripts/cli.py
