"""CRAFTSMAN T013: analysis of the Floquet census (craftsman_T013_census_<cat>.jsonl).
Categories from the reduced planar indices a, b:  d = max(|a|,|b|) - 2 (real indices), d = +inf for a complex quadruplet.
   S  = robustly linearly stable:   d < -TOL
   M  = marginal (unresolved):      not S, and ln max|lambda| < sqrt(TOL)   (for real indices: |d| <= TOL)
   U  = unstable:                   the rest
TOL = 1e-3 by default; the marginal ones are listed with their sign."""
import numpy as np, json, os, sys, csv, collections
here = os.path.dirname(os.path.abspath(__file__))
D1 = os.path.join(here, '../../20261210-three-body/work/data/')
TOL = 1e-3; T8 = 9.2376812507245497; QS = 1e-6
def load(cat):
    f = os.path.join(here, f'craftsman_T013_census_{cat}.jsonl')
    if not os.path.exists(f): return [], []
    rows = [json.loads(l) for l in open(f)]
    f2 = os.path.join(here, f'craftsman_T013_census_{cat}_redo.jsonl')
    if os.path.exists(f2):          # second pass (finer steps) overrides the first for near-collision orbits
        redo = {}
        for l in open(f2):
            o = json.loads(l)
            if 'error' not in o: redo[o['key']] = o
        rows = [redo.get(o['key'], o) for o in rows]
    # quality gate: relative symplectic defect of the monodromy < QS; the rest are reported as 'unresolved'
    good = [o for o in rows if 'error' not in o and o['sympl'] < QS]
    bad = [o for o in rows if 'error' in o or o['sympl'] >= QS]
    return good, bad
def growth(o):
    """g = ln max|lambda| over the four reduced multipliers (0 for a spectrally stable orbit)."""
    g = 0.0
    for u in (complex(*o['a']), complex(*o['b'])):
        lam = (u + np.sqrt(u*u-4+0j))/2
        g = max(g, abs(np.log(abs(lam))))
    return g
def dval(o):
    a = complex(*o['a']); b = complex(*o['b'])
    if abs(a.imag) > 1e-6*max(1, abs(a)): return float('inf')
    return max(abs(a.real), abs(b.real)) - 2
def cat3(o, tol=TOL):
    """S: a, b real and |a|,|b| < 2 - tol.  M (marginal): not S, but ln max|lambda| < sqrt(tol)  (for a = 2 + delta this is
    delta < tol; it also catches complex quadruplets that are within the same distance of the unit circle).  U: the rest."""
    d = dval(o)
    if d < -tol: return 'S'
    return 'M' if growth(o) < np.sqrt(tol) else 'U'
def eps(o):
    a = complex(*o['a']); b = complex(*o['b'])
    if abs(a.imag) > 1e-6*max(1, abs(a)): return +1
    return int(np.sign((2-a.real)*(2-b.real)))
def table(rows, keyf, title, order=None):
    T = collections.defaultdict(collections.Counter)
    for o in rows: T[keyf(o)][cat3(o)] += 1
    print(f"   {title}:   (S robustly stable / M marginal / U unstable)")
    for k in (order or sorted(T, key=str)):
        if k not in T: continue
        c = T[k]; n = sum(c.values()); print(f"      {str(k):28s} n={n:4d}  S={c['S']:4d} ({100*c['S']/n:5.1f}%)  M={c['M']:4d}  U={c['U']:4d}")
def summary(rows, errs, name):
    print(f"===== {name}: {len(rows)} orbits pass the quality gate (symplectic defect < {QS:g}), {len(errs)} unresolved {[e['key'] for e in errs][:8]}")
    if not rows: return
    print("   closure: median %.1e, max %.1e;  symplectic defect: median %.1e, max %.1e;  polished %d" % (
        np.median([o['clo'] for o in rows]), max(o['clo'] for o in rows), np.median([o['sympl'] for o in rows]), max(o['sympl'] for o in rows), sum(o['polished'] for o in rows)))
    print("   trace-vs-eigenvalue indices: max relative difference %.1e" % max(max(abs(complex(*o['a'])-complex(*o['eb'])), abs(complex(*o['b'])-complex(*o['ea'])))/max(1, abs(complex(*o['a']))) for o in rows))
    print("   types (E elliptic, H hyperbolic >2, I inverse hyperbolic <-2, CU complex quadruplet):", dict(collections.Counter(o['type'] for o in rows)))
    c = collections.Counter(cat3(o) for o in rows); print("   S / M / U at TOL=1e-3:", c['S'], c['M'], c['U'], "   at TOL=1e-5:", [collections.Counter(cat3(o, 1e-5) for o in rows)[k] for k in 'SMU'])
    print("   epsilon = sign det(1-P_red):", dict(collections.Counter(eps(o) for o in rows)), "  max |c_vert - 2| =", "%.1e" % max(abs(o['c']-2) for o in rows))

# ------------------------------------------------------------------ Sofia catalogues
def sofia(cat):
    rows, errs = load(cat); summary(rows, errs, f"Sofia {cat}")
    if not rows: return rows
    for o in rows: o['e'] = o['Ts_cat']/o['k']/T8 - 1; o['mine'] = cat3(o)
    # agreement with the catalogue flag
    cm = collections.Counter((o['stable_cat'], o['mine']) for o in rows)
    print("   catalogue flag vs my category (flag, mine): ", dict(cm))
    dis = [o for o in rows if (o['stable_cat'] == 1 and o['mine'] == 'U') or (o['stable_cat'] == 0 and o['mine'] == 'S')]
    print(f"   hard disagreements: {len(dis)}")
    for o in dis[:15]: print(f"      N={o['N']} k={o['k']} flag={o['stable_cat']} a={o['a'][0]:+.6f}{'+i' if abs(o['a'][1])>1e-6 else ''} b={o['b'][0]:+.6f} type={o['type']} clo={o['clo']:.1e} e={o['e']:+.2e}")
    # duplicates (same T* to 1e-13 relative)
    g = collections.defaultdict(list)
    for o in rows: g[(o['k'], '%.14e' % o['Ts_cat'])].append(o)
    dist = [v[0] for v in g.values()]
    dup = [v for v in g.values() if len(v) > 1]
    print(f"   distinct orbits: {len(dist)};  duplicated: {len(dup)};  duplicates whose catalogue flags disagree: {sum(len(set(o['stable_cat'] for o in v))>1 for v in dup)}")
    for v in dup:
        if len(set(o['stable_cat'] for o in v)) > 1:
            print("      k=%d e=%+.3e flags=%s  mine: %s" % (v[0]['k'], v[0]['e'], [o['stable_cat'] for o in v], [(o['type'], round(dval(o), 6)) for o in v]))
        if len(set(o['mine'] for o in v)) > 1: print("      (my categories differ inside a duplicate:", [(o['N'], o['mine'], dval(o)) for o in v], ")")
    c = collections.Counter(o['mine'] for o in dist); print("   distinct orbits S/M/U:", c['S'], c['M'], c['U'], "  types:", dict(collections.Counter(o['type'] for o in dist)))
    table(dist, lambda o: o['choreo'], "by choreography flag")
    table(dist, lambda o: 'k mod 3 = %d' % (o['k'] % 3), "by k mod 3")
    edges = [-1, -2e-3, -1e-3, -3e-4, -1e-4, -3e-5, -1e-5, 0, 1]
    table(dist, lambda o: '%g..%g' % (edges[np.searchsorted(edges, o['e'])-1], edges[np.searchsorted(edges, o['e'])]), "by e = T*/(k T8) - 1", order=['%g..%g' % (edges[i], edges[i+1]) for i in range(len(edges)-1)])
    table(dist, lambda o: 'above' if o['e'] > 0 else 'below', "above / below the eight line")
    ab = [o for o in dist if o['e'] > 0]
    for o in ab: print(f"      above: k={o['k']} e={o['e']:+.3e} type={o['type']} a={o['a'][0]:+.6f} b={o['b'][0]:+.6f} choreo={o['choreo']}")
    S = [o for o in dist if o['mine'] == 'S']
    if S: print("   stable orbits: e range [%.3e, %.3e]; k range [%d, %d]; overall e range [%.3e, %.3e]" % (min(o['e'] for o in S), max(o['e'] for o in S), min(o['k'] for o in S), max(o['k'] for o in S), min(o['e'] for o in dist), max(o['e'] for o in dist)))
    # multiplets: distinct orbits of the same k whose T* agree to a relative tolerance; pattern of epsilon = sign det(1-P_red)
    for tol in (1e-9, 2e-8, 2e-6):
        byk = collections.defaultdict(list)
        for o in dist: byk[o['k']].append(o)
        mult = []
        for k, L in byk.items():
            L.sort(key=lambda o: o['Ts_cat']); cur = [L[0]]
            for o in L[1:]:
                if o['Ts_cat']/cur[-1]['Ts_cat']-1 < tol: cur.append(o)
                else: mult.append(cur); cur = [o]
            mult.append(cur)
        sizes = collections.Counter(len(v) for v in mult)
        pat = collections.Counter((len(v), sum(eps(o) for o in v)) for v in mult if len(v) > 1)
        typ = collections.Counter(tuple(sorted(o['type'] for o in v)) for v in mult if len(v) == 2)
        print(f"   multiplets at relative tolerance {tol:g}: sizes {dict(sorted(sizes.items()))}")
        print(f"      (size, sum of epsilon): {dict(sorted(pat.items()))}")
        print(f"      doublet type pairs: {dict(typ.most_common(12))}")
        two = [v for v in mult if len(v) == 2]
        opp = sum(1 for v in two if eps(v[0])*eps(v[1]) < 0); st = sum(1 for v in two if sum(o['type'] == 'EE' for o in v) == 1); st2 = sum(1 for v in two if sum(o['type'] == 'EE' for o in v) == 2)
        print(f"      doublets: {len(two)}; opposite epsilon in {opp}; exactly one EE member in {st}; two EE members in {st2}")
        if tol == 1e-9:
            for v in two[:6]: print("         e.g. k=%d e=%+.3e split=%.1e: %s" % (v[0]['k'], v[0]['e'], v[1]['Ts_cat']/v[0]['Ts_cat']-1, [(o['type'], '%.2e' % (o['a'][0]-2), '%.4f' % o['b'][0]) for o in v]))
    return dist

# ------------------------------------------------------------------ Li-Liao equal masses
def liao():
    rows, errs = load('liao'); summary(rows, errs, "Li-Liao 2017 (equal masses, 695)")
    if not rows: return rows
    meta = {r['key']: r for r in csv.DictReader(open(os.path.join(here, 'craftsman_T012_catalogue_liao2017.csv')))}
    sym = {}
    for l in open(D1+'craftsman_T040_symstab_liao.jsonl'):
        d = json.loads(l)
        if d.get('bad'): continue
        thr = max(1e-3, 5*d['closure']); s = [e for e in d['res'] if e[4] < thr]
        sym[d['key']] = dict(nsym=1+len(s), rev=any(e[3] == 1 for e in s), nstab=len(d['stabkeys']), n_s=d['n_s'], names=tuple(sorted(e[0] for e in s)))
    for o in rows:
        mm = meta.get(o['key']); o['n_raw'] = int(mm['n_raw']) if mm else None; o['tpn'] = float(mm['Tstar_per_nraw']) if mm else None
        o['maxgap'] = float(mm['maxgap']) if mm else None
        s = sym.get(o['key']); o['nsym'] = s['nsym'] if s else None; o['rev'] = s['rev'] if s else None; o['nstab'] = s['nstab'] if s else None; o['symnames'] = s['names'] if s else None
        o['n_s'] = s['n_s'] if s else None
    table(rows, lambda o: o['cls'], "by class")
    table(rows, lambda o: ('|Sym|=%s' % o['nsym']), "by order of the symmetry group Sym(x)")
    table(rows, lambda o: ('reversor' if o['rev'] else 'no reversor') if o['rev'] is not None else 'n/a', "by time-reversal symmetry")
    table(rows, lambda o: str(o['symnames']), "by symmetry type (non-trivial elements)")
    table(rows, lambda o: ('Sym=Stab' if o['nsym'] == o['nstab'] else 'Sym<Stab') if o['nsym'] else 'n/a', "by symmetry deficiency")
    ed = [0, 0.8, 1.0, 1.2, 1.4, 1.5, 1.6, 2, 10]
    table([o for o in rows if o['tpn']], lambda o: '%.1f-%.1f' % (ed[np.searchsorted(ed, o['tpn'])-1], ed[np.searchsorted(ed, o['tpn'])]), "by T*/n_raw")
    er = [0, 1e-3, 3e-3, 1e-2, 3e-2, 0.1, 0.3, 1]
    table(rows, lambda o: '%.0e-%.0e' % (er[np.searchsorted(er, o['rmin'])-1], er[np.searchsorted(er, o['rmin'])]), "by r_min (minimum mutual distance, Suvakov scale)")
    table([o for o in rows if o['n_raw']], lambda o: 'n_raw mod 4 = %d' % (o['n_raw'] % 4), "by n_raw mod 4")
    table(rows, lambda o: 'Lf/4 parity %d' % ((o['Lf']//4) % 2) if o['Lf'] % 4 == 0 else 'Lf mod 4 = %d' % (o['Lf'] % 4), "by word length")
    print("   epsilon by class:", {c: dict(collections.Counter(eps(o) for o in rows if o['cls'] == c)) for c in sorted(set(o['cls'] for o in rows))})
    print("   epsilon by n_raw mod 4:", {k: dict(collections.Counter(eps(o) for o in rows if o['n_raw'] and o['n_raw'] % 4 == k)) for k in range(4)})
    print("   epsilon by Lf mod 8:", {k: dict(collections.Counter(eps(o) for o in rows if o['Lf'] % 8 == k)) for k in range(8)})
    # the marginal population: |a-2| small
    near = [o for o in rows if abs(o['a'][1]) < 1e-9 and min(abs(o['a'][0]-2), abs(o['b'][0]-2)) < 1e-3]
    print(f"   orbits with an index within 1e-3 of +2: {len(near)};  median r_min {np.median([o['rmin'] for o in near]):.1e} vs {np.median([o['rmin'] for o in rows if o not in near]):.1e} for the rest;  by class {dict(collections.Counter(o['cls'] for o in near))}")
    print("   stable (S) list:")
    for o in sorted([o for o in rows if cat3(o) == 'S'], key=lambda o: o['Ts']):
        print(f"      {o['key']:10s} T*={o['Ts']:9.4f} n_raw={o['n_raw']} T*/n={o['tpn'] if o['tpn'] else 0:.4f} a={o['a'][0]:+.6f} b={o['b'][0]:+.6f} rmin={o['rmin']:.4f} |Sym|={o['nsym']} {o['symnames']}")
    return rows

def uneq():
    rows, errs = load('uneq'); summary(rows, errs, "Li-Jing-Liao 2018 (m1 = m2 = 1, m3 varies; 1347)")
    if not rows: return rows
    table(rows, lambda o: 'm3=%g' % o['m3'], "by m3", order=['m3=%g' % x for x in (0.5, 0.75, 2, 4, 5, 8, 10)])
    table(rows, lambda o: o['cls'], "by class")
    er = [0, 1e-3, 3e-3, 1e-2, 3e-2, 0.1, 0.3, 1, 10]
    table(rows, lambda o: '%.0e-%.0e' % (er[np.searchsorted(er, o['rmin'])-1], er[np.searchsorted(er, o['rmin'])]), "by r_min")
    print("   epsilon by m3:", {m: dict(collections.Counter(eps(o) for o in rows if o['m3'] == m)) for m in sorted(set(o['m3'] for o in rows))})
    return rows

if __name__ == '__main__':
    for w in (sys.argv[1:] or ['sat', 'chor', 'liao', 'uneq']):
        if w in ('sat', 'chor'): sofia(w)
        elif w == 'liao': liao()
        else: uneq()
