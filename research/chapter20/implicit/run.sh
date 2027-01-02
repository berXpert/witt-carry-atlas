#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
bash ../run.sh quick
python3 operators/check.py
python3 operators/large.py
python3 operators/collapse.py
python3 operators/query.py
bash matrices/run.sh
python3 signal/filters.py --bench
python3 memory/powers.py
python3 memory/policy.py
