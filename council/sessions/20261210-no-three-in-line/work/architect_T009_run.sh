cd "$(dirname "$0")"
for n in 26 28 22 24; do timeout 900 python3 architect_T009_folded_cadical.py all $n $n; done > architect_T009_mirror_26_28.out 2>&1
