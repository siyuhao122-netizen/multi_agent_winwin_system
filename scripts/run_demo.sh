#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
export PYTHONPATH=src
python -m winwin_agents.cli --config examples/sample_config.json --rounds 5 --output outputs --show-report
