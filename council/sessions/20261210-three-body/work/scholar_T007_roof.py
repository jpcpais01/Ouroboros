# "Roof-function" test: is T* = T|E|^{3/2} a Birkhoff sum of a LOCAL function of the cyclic word?
# Model_k: T*(w) ~ sum over cyclic positions i of f(w_i..w_{i+k-1}) = <counts of cyclic k-grams, f>.
# k=1 with one parameter = Li-Liao quasi-Kepler law (T* ~ 2.433 L_f). Fit by least squares (tiny ridge),
# report 5-fold cross-validated RMS of the RELATIVE error. Hyperbolic-dynamics prediction (Bowen-Series coding
# + Hoelder roof function): error decays geometrically in k.
import csv, numpy as np, itertools, sys
rows = list(csv.DictReader(open('data/liao2017_equal_mass.csv')))
W = [r['word'] for r in rows]; T = np.array([float(r['Tstar']) for r in rows])
inv = {'a':'A','A':'a','b':'B','B':'b'}
def grams(k):
    G = [''.join(p) for p in itertools.product('aAbB', repeat=k) if all(p[i+1]!=inv[p[i]] for i in range(k-1))]
    return G, {g:i for i,g in enumerate(G)}
def X(k):
    G, idx = grams(k); M = np.zeros((len(W), len(G)))
    for j,w in enumerate(W):
        ww = w*( (k//len(w))+2 )
        for i in range(len(w)):
            g = ww[i:i+k]
            if g in idx: M[j, idx[g]] += 1
    return M
rng = np.random.default_rng(0); perm = rng.permutation(len(W)); folds = np.array_split(perm, 5)
def cv(M, lam=1e-6):
    errs = np.zeros(len(W))
    for f in folds:
        tr = np.setdiff1d(perm, f)
        A = M[tr]; coef = np.linalg.solve(A.T@A + lam*np.eye(A.shape[1]), A.T@T[tr])
        errs[f] = (M[f]@coef - T[f]) / T[f]
    return np.sqrt((errs**2).mean()), np.max(np.abs(errs)), errs
Lf = np.array([len(w) for w in W], float)[:,None]
print('k=0 (one constant per letter, i.e. T*=c L_f): rel RMS %.4f  max %.3f' % cv(Lf)[:2])
for k in range(1,6):
    M = X(k); keep = M.sum(0)>0; M = M[:,keep]
    for lam in [1e-6, 1e-2, 1.0]:
        r, mx, e = cv(M, lam)
        print(f'k={k}: {M.shape[1]:4d} features, ridge {lam:g}: CV rel RMS {r:.5f}, max {mx:.4f}')
# in-sample fit for k=3 to show coefficients
M = X(2); G,_ = grams(2); coef = np.linalg.lstsq(M, T, rcond=None)[0]
print('k=2 coefficients:', {g: round(c,4) for g,c in zip(G,coef)})
