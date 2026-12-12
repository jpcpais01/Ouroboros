#!/bin/bash
# reproduces every number of CRAFTSMAN T009 (discovery data only). ~3 min.   cd council/sessions/20261212-prediction-markets/work && bash craftsman_T009_run_all.sh
set -e; cd "$(dirname "$0")"
python3 craftsman_T009_audit.py 2>&1 | grep -v Warn > craftsman_T009_audit.out      # resets the ledger
python3 craftsman_T009_surface.py 2>&1 | grep -v Warn > craftsman_T009_surface.out
python3 craftsman_T009_extra.py 2>&1 | grep -v Warn > craftsman_T009_extra.out
python3 craftsman_T009_bootcov.py 2>&1 | grep -v Warn > craftsman_T009_bootcov.out
python3 craftsman_T009_candidates.py 2>&1 | grep -v Warn > craftsman_T009_candidates.out
python3 craftsman_T009_ledger_summary.py > craftsman_T009_ledger_summary.out
