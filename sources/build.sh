#!/bin/sh
# Build every Anansi font file with one command. Install requirements.txt first.
set -e
cd "$(dirname "$0")/.."
exec "${PYTHON:-python3}" build.py
