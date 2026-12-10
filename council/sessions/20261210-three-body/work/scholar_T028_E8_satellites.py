# SCHOLAR T028: test Conjecture E8 (T*/n_s <= T*_8/6, equality only for the eight) on the two Sofia catalogues
# (Hristov et al. arXiv 2203.02793: 821 figure-eight satellites incl. Moore's AND Simo's eight; arXiv 2210.00594:
# 462 trivial choreographies). T* from the catalogue (30+ digits, parsed with mpmath); n_s, n_raw from the
# Craftsman's T018 integrations (work/data/craftsman_T018_choreo_*.json).
import json,csv
from mpmath import mp,mpf
mp.dps=40
T8=None
for nm,fj,fc in [('sat','data/craftsman_T018_choreo_sat.json','data/sofia_sat821.csv'),
                 ('chor','data/craftsman_T018_choreo_chor.json','data/sofia_chor462.csv')]:
    d=json.load(open(fj)); rows={int(r['N']):r for r in csv.DictReader(open(fc))}
    if T8 is None: T8=mpf(rows[1]['Tstar'].replace('e0',''))   # Moore's eight = entry 1 of the satellite list
    r8=T8/6
    out=[]
    for e in d:
        N=int(e['key'].split('|')[0][len(nm):]); r=rows[N]
        Ts=mpf(r['Tstar'].replace('e0','')) if r['Tstar'].endswith('e0') else mpf(r['Tstar'])
        out.append((Ts/e['n_s'],N,r['k'],r['choreo'],e['n_s'],e['n_raw'],Ts))
    out.sort(reverse=True)
    above=[o for o in out if o[0]>r8 and not (nm=='sat' and o[1]==1)]
    print(f"== {nm}: {len(out)} orbits; stutter-free: {sum(o[4]==o[5] for o in out)}; above Moore-eight ratio {mp.nstr(r8,15)}: {len(above)}")
    for o in above:
        print(f"   #{o[1]} k={o[2]} choreo={o[3]} n_s={o[4]} n_raw={o[5]} T*={mp.nstr(o[6],16)}  T*/n_s={mp.nstr(o[0],13)}  rel.excess={mp.nstr(o[0]/r8-1,3)}")
