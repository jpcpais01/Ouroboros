"""CRAFTSMAN T036 (stand-behind round): the four 'wild' values of the near-marginal retest (craftsman_T027_marginal_b.out), looked at directly.
For the orbit and axis of each, recompute the family at the same angles and print ALL six multipliers of the 6x6 reduced map next to the
four of P_red, so that one can see whether the tumbling pair itself misbehaves (a counterexample) or the elimination rule picked the wrong two."""
import numpy as np, sys, os, json
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here)
import craftsman_T027_lib3 as L, craftsman_T027_tumble as TT
R = {}
for pool in ('liao_ok', 'uneq', 'sep', 'sat', 'chor'):
    for l in open(os.path.join(here, f'craftsman_T027_tumble_{pool}.jsonl')):
        r = json.loads(l)
        if 'fail' not in r: R.setdefault(r['key'], r)
def sig(ev): return np.array([complex(a, b)+1/complex(a, b) for a, b in ev])
for key, sc, axes in (('sat30', 1e-4, (0,)), ('U0.5:I.B_14', 5e-4, (0,)), ('U0.5:I.B_14', 1e-4, (0, 2))):
    r = R[key]; o = TT.test(key, np.array(r['z0']), r['T'], np.array(r['m']), thscale=sc)
    sP = sig(o['evP']); print(f"\n{key}, thscale {sc:g}: P_red at theta = 0 has  2 - (lam + 1/lam) = {np.array2string(np.sort((2-sP).real), precision=4)}  (imag parts <= {abs(sP.imag).max():.1e})")
    for f in o['fam']:
        if f['axis'] not in axes: continue
        print(f"  axis {f['axis']} ({f['role']}), K_pred = {f['K']:+.5f}:")
        for p in f['pts']:
            if 'fail' in p: print('    FAIL'); continue
            s6 = 2-sig(p['ev']); th = p['theta']; pred = f['K']*th*th
            k = int(np.argmin(abs(s6-pred))); rest = np.delete(s6, k); k2 = int(np.argmin(abs(rest-pred)))
            print(f"    theta = {th:.2e}: predicted s = K theta^2 = {pred:+.4e};  the six values 2 - (lam + 1/lam): {np.array2string(np.sort_complex(s6), precision=4)}")
            print(f"        two values nearest the prediction: {s6[k].real:+.4e} ({s6[k].imag:+.1e} i), {rest[k2].real:+.4e} ({rest[k2].imag:+.1e} i)  ->  K = {s6[k].real/th**2:+.5f}, {rest[k2].real/th**2:+.5f};  max | |lam| - 1 | over the six multipliers = {max(abs(abs(complex(a, b))-1) for a, b in p['ev']):.2e}")
