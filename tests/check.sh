#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")/.."
python3 -B -m unittest discover -s tests
for calculator in example-*/skill/contas.py; do
    echo "$calculator"
    python3 -I "$calculator" teste
done
