#!/usr/bin/env bash
# Install MoneyPrinterTurbo (official PyPI package "mpt", MIT) into an isolated venv.
# usage: install.sh [dir]   (default /workspace/tools/mpt)
set -euo pipefail
D="${1:-/workspace/tools/mpt}"; mkdir -p "$D"; cd "$D"
command -v ffmpeg >/dev/null || { echo "ffmpeg missing: apt install ffmpeg"; exit 1; }
[ -d .venv ] || python3 -m venv .venv   # Python >= 3.11
. .venv/bin/activate
python -m pip install -q --upgrade mpt
mkdir -p home; echo "MPT_HOME=$D/home"; mpt --version
