r"""INTUITIONIST T027.  Law K in space, sign form, on the orbits whose spatial Morse index was computed in
intuitionist_T027_index3d.out:   sign Delta_red = - (-1)^{ind_sp} sign(dL*/dtheta).
Delta_red = prod (1 - lambda) over the six reduced multipliers (CRAFTSMAN's files); dL*/dtheta by centred differences along the family."""
import numpy as np, json, os, re
here = os.path.dirname(os.path.abspath(__file__))
ind = {}
for line in open(os.path.join(here, 'intuitionist_T027_index3d.out')):
    mo = re.match(r"(.*?)\s+theta=([+-][0-9.]+).*INDEX=\s*(\d+)", line)
    if mo: ind[(mo.group(1).strip(), round(abs(float(mo.group(2))), 4))] = int(mo.group(3))
def kappa(rows, i, th='theta', L='Ls'):
    a, b = rows[max(i-1, 0)], rows[min(i+1, len(rows)-1)]; return (b[L]-a[L])/(b[th]-a[th])
ok = tot = 0
fams = [('P12 (long axis, b*=-3.93)', 'craftsman_T018_spatial_long.jsonl'), ('P12 (long axis)', 'craftsman_T018_spatial_long.jsonl'),
        ('Gamma_2 (short axis, b*=+1.46)', 'craftsman_T018_spatial_short.jsonl'),
        ("I.B_1 'hi' (b*=-2.11, middle)", 'craftsman_T018_spatial_I.B_1_hi.jsonl'), ("I.B_1 'lo' (b*=-4.03)", 'craftsman_T018_spatial_I.B_1_lo.jsonl')]
for tag, fn in fams:
    rows = [json.loads(l) for l in open(os.path.join(here, fn))]
    for i, r in enumerate(rows):
        key = (tag, round(r['theta'], 4))
        if key not in ind: continue
        D = np.prod([1-complex(a, b) for a, b in r['ev']]).real; k = kappa(rows, i)
        lhs = np.sign(D); rhs = -(-1)**ind[key]*np.sign(k); tot += 1; ok += lhs == rhs
        print(f"{tag:32s} theta={r['theta']:.3f} ind={ind[key]:2d} dL*/dtheta={k:+.5f} Delta_red={D:+.4e}  {'OK' if lhs == rhs else 'FAIL'}")
fam = json.load(open(os.path.join(here, 'craftsman_T013_roteight.json')))
for i, o in enumerate(fam):
    key = ('Henon planar family (normal axis)', round(o['theta'], 4))
    if key not in ind: continue
    D = (2-o['a'][0])*(2-o['b'][0])*(2-o['c']); k = kappa(fam, i)
    lhs = np.sign(D); rhs = -(-1)**ind[key]*np.sign(k); tot += 1; ok += lhs == rhs
    print(f"{key[0]:32s} theta={o['theta']:.3f} ind={ind[key]:2d} dL*/dtheta={k:+.5f} Delta_red={D:+.4e}  {'OK' if lhs == rhs else 'FAIL'}")
print(f"Law K in space, sign form: {ok} of {tot}")
