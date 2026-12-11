"""CRAFTSMAN T036: diagnostics of the one retest point whose six multipliers are not in reciprocal pairs (sat30, planar family, theta = 2.5e-5):
Newton residual, leak of the reduction, reciprocity defect, and the same point approached with a different predictor scale (thscale)."""
import numpy as np, sys, os, json
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here)
import craftsman_T027_tumble as TT
R = {}
for l in open(os.path.join(here, 'craftsman_T027_tumble_sat.jsonl')):
    r = json.loads(l)
    if 'fail' not in r: R.setdefault(r['key'], r)
r = R['sat30']
for sc in (1e-4, 2e-4, 5e-5):
    o = TT.test('sat30', np.array(r['z0']), r['T'], np.array(r['m']), thscale=sc); f = o['fam'][0]
    print(f"thscale {sc:g}: base Newton residual {o['res']:.1e}, symplectic defect of the base monodromy {o['sympl']:.1e}, step h = {o['h']}; axis 0 ({f['role']}, normal component {f['normal']:.2f}), attempt {f['attempt']}")
    for p in f['pts']:
        if 'fail' in p: print('   theta = %.2e: FAIL %s' % (p['theta'], p['fail'])); continue
        s6 = np.sort_complex(2-np.array([complex(a, b)+1/complex(a, b) for a, b in p['ev']]))
        pair_defect = max(abs(s6[0]-s6[1])/abs(s6[0]), abs(s6[4]-s6[5])/abs(s6[4]))
        print(f"   theta = {p['theta']:.2e}: Newton residual {p['res']:.1e}, leak {p['leak']:.1e}, |J_perp| {p['Jperp']:.1e}, distance from the parent {p['zdist']:.2e};  K (pair nearest 1) = {p['s_over_th2']:+.5f};  pairing defect of the six values {pair_defect:.1e};  big pair {s6[0].real:.4f}, {s6[1].real:.4f}")
