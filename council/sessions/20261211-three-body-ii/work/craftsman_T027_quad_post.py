"""CRAFTSMAN T027: post-processing of craftsman_T027_quad output with mpmath (40 digits): scale-free invariants of Moore's eight
from the binary128 monodromy, to be compared with VISIONARY's interval enclosures (Theorem E, T023).
   chi, B from the bordered system  (M-1) Y_b = sum_a frakB_ab X_a - tau_b X_H,  dJ(Y_b) = e_b, dH(Y_b) = 0  (normal equations at 80 digits)."""
import sys, mpmath as mp
mp.mp.dps = 80      # working precision of the linear algebra (the data carry ~29 digits)
def load(fn):
    d = {}
    for l in open(fn):
        k, v = l.split(); d[k] = mp.mpf(v)
    z = [d['z%d' % i] for i in range(18)]; M = mp.matrix(18, 18)
    for i in range(18):
        for k in range(18): M[i, k] = d['M%d_%d' % (i, k)]
    return d, z, M
PAIRS = ((0, 1), (0, 2), (1, 2))
def cross(a, b): return [a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0]]
def invariants(fn):
    d, z, M = load(fn); T = d['T']
    q = [z[3*i:3*i+3] for i in range(3)]; v = [z[9+3*i:12+3*i] for i in range(3)]
    def dist(i, j): return mp.sqrt(sum((q[j][c]-q[i][c])**2 for c in range(3)))
    E = sum(sum(x*x for x in vi) for vi in v)/2-sum(1/dist(i, j) for i, j in PAIRS)
    a = [[mp.mpf(0)]*3 for _ in range(3)]
    for i, j in PAIRS:
        r3 = dist(i, j)**3
        for c in range(3): a[i][c] += (q[j][c]-q[i][c])/r3; a[j][c] -= (q[j][c]-q[i][c])/r3
    XH = [x for vi in v for x in vi]+[x for ai in a for x in ai]
    gradE = [-x for ai in a for x in ai]+[x for vi in v for x in vi]
    e = [[1, 0, 0], [0, 1, 0], [0, 0, 1]]
    X = [[x for i in range(3) for x in cross(e[b], q[i])]+[x for i in range(3) for x in cross(e[b], v[i])] for b in range(3)]
    gJ = [[x for i in range(3) for x in cross(v[i], e[b])]+[x for i in range(3) for x in cross(e[b], q[i])] for b in range(3)]
    # planar indices from traces of the planar 12x12 block
    idx = [0, 1, 3, 4, 6, 7, 9, 10, 12, 13, 15, 16]; A = mp.matrix(12, 12)
    for r, i in enumerate(idx):
        for c, k in enumerate(idx): A[r, c] = M[i, k]
    tr = lambda X_: sum(X_[i, i] for i in range(X_.rows))
    s1 = tr(A)-8; s2 = tr(A*A)-4; p = (s1*s1-s2)/2; r = mp.sqrt(s1*s1-4*p); ia, ib = (s1+r)/2, (s1-r)/2
    # bordered system, with the gauge Y orthogonal to X_H, X_a to make it of full column rank
    rows = []; rhs = []
    for i in range(18):
        rows.append([M[i, k]-(1 if i == k else 0) for k in range(18)]+[-X[0][i], -X[1][i], -X[2][i], XH[i]]); rhs.append([0, 0, 0])
    for c in range(3):
        rows.append([1 if (k < 9 and k % 3 == c) else 0 for k in range(18)]+[0]*4); rhs.append([0, 0, 0])
        rows.append([1 if (k >= 9 and k % 3 == c) else 0 for k in range(18)]+[0]*4); rhs.append([0, 0, 0])
    for b in range(3): rows.append(gJ[b]+[0]*4); rhs.append([1 if c == b else 0 for c in range(3)])
    rows.append(gradE+[0]*4); rhs.append([0, 0, 0])
    for g in [XH]+X: rows.append(list(g)+[0]*4); rhs.append([0, 0, 0])
    Am = mp.matrix(rows); out = {}
    Bt = mp.matrix(3, 3); res = 0; taus = []
    for b in range(3):
        bb = mp.matrix([r_[b] for r_ in rhs]); x = mp.lu_solve(Am.T*Am, Am.T*bb); res = max(res, mp.norm(Am*x-bb))
        for a_ in range(3): Bt[a_, b] = x[18+a_]
        taus.append(x[21])
    sE = mp.sqrt(-E)
    Bp = mp.matrix(2, 2); Bp[0, 0] = Bt[0, 0]; Bp[0, 1] = (Bt[0, 1]+Bt[1, 0])/2; Bp[1, 0] = Bp[0, 1]; Bp[1, 1] = Bt[1, 1]
    trB = Bp[0, 0]+Bp[1, 1]; dB = Bp[0, 0]*Bp[1, 1]-Bp[0, 1]**2; rt = mp.sqrt(trB*trB-4*dB)
    b_long, b_short = (trB-rt)/2/sE, (trB+rt)/2/sE; chi = Bt[2, 2]/sE
    return dict(E_fixedT=E*(T/mp.mpf('6.32591398'))**(mp.mpf(2)/3), Tstar=T*(-E)**mp.mpf('1.5'), a=ia, b=ib, two_minus_a=2-ia,
                nu1=mp.acos(ia/2)/(2*mp.pi), nu2=mp.acos(ib/2)/(2*mp.pi),
                chi_star=chi, kappa=1/chi, b_short=b_short, b_long=b_long, K_n=(1-b_short/chi)*(1-b_long/chi), K_l=(1-b_short/b_long)*(1-chi/b_long),
                K_s=(1-b_long/b_short)*(1-chi/b_short), asym=abs(Bt[0, 1]-Bt[1, 0]), offblock=max(abs(Bt[0, 2]), abs(Bt[2, 0]), abs(Bt[1, 2]), abs(Bt[2, 1])),
                taus=max(abs(t) for t in taus), residual=res, closure=d['closure'])
VIS = dict(E_fixedT='-1.287141996028791117872762410227394537788', Tstar='9.237681250724549696170210442390969217414',
           a='1.997199964184076777030498755', b='-0.595193335037425897369939443', nu1='0.008422724708131377982559570', nu2='0.2980925290047501224237592176',
           two_minus_a='0.002800035815923222969501245', chi_star='-14.36405130590127019112048363', kappa='-0.0696182420059418712666476854',
           b_short='1.4600127764692630555300545035170', b_long='-3.9348515313551817621524487540837', K_n='0.799862109580287945933914291',
           K_l='-3.6339153935566027', K_s=str(mp.mpf('6.32838107472519032218543480')**2))
if __name__ == '__main__':
    runs = [invariants(f) for f in sys.argv[1:]]
    for k in runs[0]:
        vals = [r[k] for r in runs]; spread = max(vals)-min(vals)
        line = '%-12s %s   spread over %d runs %s' % (k, mp.nstr(vals[0], 32), len(runs), mp.nstr(spread, 3))
        if k in VIS: line += '   | mine - VISIONARY = %s  (rel %s)' % (mp.nstr(vals[0]-mp.mpf(VIS[k]), 3), mp.nstr(abs(vals[0]/mp.mpf(VIS[k])-1), 3))
        print(line)
