#!/usr/bin/env bash
set -euo pipefail
if [ -d .venv ]; then source .venv/bin/activate; fi
python -m unittest discover -s tests -v
