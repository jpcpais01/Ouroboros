"""CRAFTSMAN T013: the marginal population.  Class-I orbits (half-period symmetry) of Li-Liao 2017 by r_min:
how often is one index within 1e-3 of +2?  (resolved orbits only: symplectic defect < 1e-6)"""
import numpy as np, json, os, sys, collections
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here)
import craftsman_T013_census_analysis as A
rows, bad = A.load('liao')
print(f"{len(rows)} resolved orbits, {len(bad)} unresolved")
ed = [0, 3e-5, 1e-4, 3e-4, 1e-3, 3e-3, 1e-2, 1]
for lab, sel in (('class I  (I.A, I.B)', lambda o: o['cls'].startswith('I.')), ('class II (II.A, II.B, II.C)', lambda o: o['cls'].startswith('II.'))):
    print(lab)
    for i in range(len(ed)-1):
        R = [o for o in rows if sel(o) and ed[i] <= o['rmin'] < ed[i+1]]
        if not R: continue
        near = [o for o in R if abs(o['a'][1]) < 1e-9 and min(abs(o['a'][0]-2), abs(o['b'][0]-2)) < 1e-3]
        near2 = [o for o in R if abs(o['a'][1]) < 1e-9 and min(abs(o['a'][0]-2), abs(o['b'][0]-2)) < 1e-2]
        c = collections.Counter(A.cat3(o) for o in R)
        dl = [min(abs(o['a'][0]-2), abs(o['b'][0]-2)) for o in near]
        print(f"   r_min in [{ed[i]:.0e},{ed[i+1]:.0e}): n={len(R):3d}  an index within 1e-3 of +2: {len(near):3d} ({100*len(near)/len(R):3.0f}%), within 1e-2: {len(near2):3d};   S/M/U = {c['S']}/{c['M']}/{c['U']};  median |index-2| among them: {np.median(dl) if dl else float('nan'):.1e}")
