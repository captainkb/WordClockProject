#!/bin/sh
set -eu

PROJECT_DIR=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
DEVICE=${1:-auto}

if [ "$#" -gt 1 ]; then
    echo "Usage: $0 [serial-port|auto]" >&2
    exit 2
fi

if ! command -v mpremote >/dev/null 2>&1; then
    echo "mpremote is required. Install it with: python3 -m pip install mpremote" >&2
    exit 1
fi

cd "$PROJECT_DIR"
mpremote connect "$DEVICE" \
    fs cp -f boot.py :/boot.py + \
    fs cp -rf software/src/wordclock :/ + \
    reset
