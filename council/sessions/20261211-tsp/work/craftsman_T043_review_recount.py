"""CRAFTSMAN, review round: recount of the R and HT-R evidence from the .out and certificate files (nothing is recomputed).
Usage (from work/): python3 craftsman_T043_review_recount.py"""
import re, glob, gzip, json, collections
R = collections.Counter(); inst = collections.defaultdict(set)
files = ['craftsman_T016_rroot_named.out', 'craftsman_T016_rroot_strict12.out', 'craftsman_T016_rroot_chp8.out', 'craftsman_T016_rroot_chp9.out',
         'craftsman_T016_rroot_chp10_all.out', 'craftsman_T016_rroot_chp11_sample.out', 'craftsman_T016_rroot_chp12_sample.out',
         'craftsman_T016_rroot_n10_mass5over11.out', 'craftsman_T016_rroot_149_n8-9.out', 'craftsman_T020_rroot_struct_n15.out']
for f in files:
    for line in open(f):
        m = re.match(r'(.*?) \| mu=(\S+) rho0=(\S+): (\d+) \(u,d\) pairs: (\d+) certified = rho0, (\d+) refuted, (\d+) float-only', line)
        if m:
            name, mu, rho, n, cert, ref, flo = m.groups()
            assert n == cert and ref == '0' and flo == '0', line
            R[(rho, f)] += int(n); R[rho] += int(n); inst[(rho, f)].add(name)
print("R(rho): certified (root, extreme d) data per rho")
for rho in ['4/3', '3/2', '22/17', '40/31', '149/100']:
    print(f"  rho = {rho}: {R[rho]}   " + "; ".join(f"{f.split('rroot_')[1][:-4]}: {R[(rho, f)]} ({len(inst[(rho, f)])} inst.)" for f in files if R[(rho, f)]))
print("  total:", sum(R[r] for r in ['4/3', '3/2', '22/17', '40/31', '149/100']), "  of which at 4/3 and 3/2:", R['4/3'] + R['3/2'])
c = collections.Counter(); seen = set(); lines = 0
for f in sorted(glob.glob('craftsman_T027_htr_certs_*')):
    op = gzip.open if f.endswith('.gz') else open
    with op(f, 'rt') as fh:
        for line in fh:
            if not line.strip():
                continue
            lines += 1; r = json.loads(line); key = (r['inst'], r['u'], r['mu'], tuple(r['d']))
            if key not in seen:
                seen.add(key); c[r['mu']] += 1
print(f"HT-R: {lines} certificate lines, {len(seen)} distinct (instance, u, mu, d); per mu: {dict(c)}")
