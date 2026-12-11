"""CRAFTSMAN T013: fill the Li-Liao numbers of the turn from the census files (so that the text and the data cannot drift)."""
import numpy as np, json, os, sys, collections
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here)
import craftsman_T013_census_analysis as A
rows, bad = A.load('liao')
sym = {}
for l in open(A.D1+'craftsman_T040_symstab_liao.jsonl'):
    d = json.loads(l)
    if d.get('bad'): continue
    thr = max(1e-3, 5*d['closure']); s = [e for e in d['res'] if e[4] < thr]
    sym[d['key']] = 1+sum(1 for e in s if e[3] == 0)
for o in rows: o['d'] = sym.get(o['key'])
tot = collections.Counter(json.loads(l)['cls'] for l in open(os.path.join(here, 'craftsman_T013_census_liao.jsonl')))
lines = ["| class | orbits | resolved | S (robustly stable) | M (marginal) | U | indices $<-2$ / indices | median $\\ln\\lvert\\lambda\\rvert_{\\max}/T^*$ of U |", "|---|---|---|---|---|---|---|---|"]
for cls in ('I.A', 'I.B', 'II.A', 'II.B', 'II.C'):
    R = [o for o in rows if o['cls'] == cls]; c = collections.Counter(A.cat3(o) for o in R)
    nI = sum(o['type'].count('I') for o in R); U = [A.growth(o)/o['Ts'] for o in R if A.cat3(o) == 'U']
    lines.append(f"| {cls} | {tot[cls]} | {len(R)} | {c['S']} ({100*c['S']/max(1,len(R)):.0f}%) | {c['M']} | {c['U']} | {nI} / {2*len(R)} | {np.median(U) if U else float('nan'):.3f} |")
I = [o for o in rows if o['cls'].startswith('I.')]; II = [o for o in rows if o['cls'].startswith('II.')]
cI = collections.Counter(A.cat3(o) for o in I); cII = collections.Counter(A.cat3(o) for o in II)
nc = [o for o in I if o['rmin'] < 3e-4]; ncm = [o for o in nc if abs(o['a'][1]) < 1e-9 and min(abs(o['a'][0]-2), abs(o['b'][0]-2)) < 1e-3]
nc2 = [o for o in II if o['rmin'] < 3e-4]; ncm2 = [o for o in nc2 if abs(o['a'][1]) < 1e-9 and min(abs(o['a'][0]-2), abs(o['b'][0]-2)) < 1e-3]
d2 = [o for o in rows if o['d'] == 2]; d1 = [o for o in rows if o['d'] == 1]
rep = {
 'RESOLVED_N': str(len(rows)), 'LIAO_UNRES': str(len(bad)), 'LIAO_TABLE': '\n'.join(lines),
 'LIAO_S_I': str(cI['S']), 'LIAO_S_ALL': str(cI['S']+cII['S']), 'LIAO_N_I': str(len(I)), 'LIAO_M_I': str(cI['M']),
 'LIAO_S_II': str(cII['S']), 'LIAO_N_II': str(len(II)), 'LIAO_M_II': str(cII['M']),
 'MARG_FRAC': f"{len(ncm)} of {len(nc)}", 'MARG_II': f"{len(ncm2)} of {len(nc2)}",
 'SQ_I_IDX': str(2*len(d2)), 'SQ_MIN': f"{min(min(o['a'][0], o['b'][0]) for o in d2 if o['type'] != 'CU'):.4f}",
 'SQ_II_I': str(sum(o['type'].count('I') for o in d1)), 'SQ_II_IDX': str(2*len(d1)),
 'GROW_I': f"{np.median([A.growth(o)/o['Ts'] for o in I if A.cat3(o)=='U']):.3f}", 'GROW_II': f"{np.median([A.growth(o)/o['Ts'] for o in II if A.cat3(o)=='U']):.3f}",
}
for k, v in rep.items():
    if k != 'LIAO_TABLE': print(k, '=', v)
print(rep['LIAO_TABLE'])
print("stable class II orbits:", [(o['key'], round(o['a'][0], 4), round(o['b'][0], 4), '%.0e' % o['rmin'], '%.0e' % o['sympl']) for o in II if A.cat3(o) == 'S'])
if len(sys.argv) > 1:
    t = open(os.path.join(here, 'craftsman_T013_turn.md')).read()
    for k in sorted(rep, key=len, reverse=True): t = t.replace(k, rep[k])
    open(os.path.join(here, 'craftsman_T013_turn.md'), 'w').write(t)
