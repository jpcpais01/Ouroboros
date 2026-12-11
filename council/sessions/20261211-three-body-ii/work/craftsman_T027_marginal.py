"""CRAFTSMAN T027: the orbits of the census where (H1) nearly fails (P_red has a multiplier within 1e-2 of 1) and the first pass at
theta ~ 1e-3 disagreed with the tumbling law in size (sat30/31) or type (U5:II.C_1, a complex quadruplet).  The theorem is for
|eps| < eps_0, and eps_0 shrinks with det(P_red - 1): repeat at smaller angles; tumbling pair identified by elimination."""
import numpy as np, sys, os, json
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here)
import craftsman_T027_lib3 as L, craftsman_T027_tumble as TT, craftsman_T027_tumble_analysis as TA
R = {}
for pool in ('liao_ok', 'uneq', 'sep', 'sat', 'chor'):
    for l in open(os.path.join(here, f'craftsman_T027_tumble_{pool}.jsonl')):
        r = json.loads(l)
        if 'fail' not in r: R[r['key']] = r
for key in sys.argv[1].split(','):
    r = R[key]; m = np.array(r['m']); z = np.array(r['z0'])
    print(f"{key}: T*={r['Ts']:.6f}, P_red multiplier nearest 1 at distance {r['dist1']:.2e}, det(1-P_red) = {r['H1']:.3e}, b* = {np.round(r['bstar'], 4)}")
    for sc in [float(u) for u in sys.argv[2].split(',')]:
        o = TT.test(key, z, r['T'], m, thscale=sc)
        for f in o['fam']:
            line = f"   thscale {sc:.0e} axis {f['axis']} b*={f['bstar']:+.4f} {f['role']:7s} K_pred={f['K']:+.5f} |"
            for p in f['pts']:
                if 'fail' in p: line += ' FAIL;'; continue
                sg, split = TA.tumbling_sigma(p['ev'], o['evP']); s = 2-sg.real
                typ = 'C' if (abs(sg.imag) > 1e-7 or split > 1e-6) else ('H' if sg.real > 2 else 'E')
                line += f" th={p['theta']:.1e}: K={s/p['theta']**2:+.5f} {typ};"
            print(line, flush=True)
