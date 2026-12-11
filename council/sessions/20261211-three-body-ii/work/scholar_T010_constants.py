# SCHOLAR T010: compare syzygy-clock constants.
#  Tsygvintsev (Nonlinearity 36 (2023) 6827, Thm 2.1):  C_T = sqrt(2)*pi*Sigma,  Sigma = sum (m_i m_j)^{3/2}/(m_i+m_j)^{1/2}
#  Delta/sqrt(I) route (FFKOY oscillator + Chebyshev):   C_F = pi*Sigma/sqrt(1-1/F0), F0 = min_shapes Q*I/U
#  Lagrange homothety lifetime (lower bound for the sharp constant): C_L = (pi/sqrt2)*sigma2^{3/2}/sqrt(M)
import numpy as np
from scipy.optimize import minimize
def consts(m):
    m1,m2,m3 = m; M = sum(m)
    w = [m2*m3, m1*m3, m1*m2]; s = [m2+m3, m1+m3, m1+m2]
    Sigma = sum(wi**1.5/si**0.5 for wi,si in zip(w,s))
    sigma2 = sum(w)
    def ratio(p):
        # triangle with vertices (0,0),(1,0),(x,y); scale invariant
        x,y = p
        r3 = 1.0; r2 = np.hypot(x,y); r1 = np.hypot(x-1,y)   # r_k opposite body k: r3=|q1q2|, r2=|q1q3|, r1=|q2q3|
        r = [r1,r2,r3]
        Q = sum(si/ri**3 for si,ri in zip(s,r)); I = sum(wi*ri**2 for wi,ri in zip(w,r))/M; U = sum(wi/ri for wi,ri in zip(w,r))
        return Q*I/U
    best = 1e9
    rng = np.random.default_rng(1)
    for _ in range(400):
        p0 = rng.normal(size=2)*2
        res = minimize(ratio, p0, method='Nelder-Mead', options={'xatol':1e-12,'fatol':1e-14,'maxiter':4000})
        best = min(best, res.fun)
    F0 = best
    CT = np.sqrt(2)*np.pi*Sigma
    CF = np.pi*Sigma/np.sqrt(1-1/F0)
    CL = np.pi/np.sqrt(2)*sigma2**1.5/np.sqrt(M)
    return Sigma, F0, CT, CF, CL
print("%-18s %9s %9s %10s %10s %10s %8s" % ("masses","Sigma","F0","C_Tsyg","C_Liouv","C_Lagr","CT/CL"))
for m in [(1,1,1),(1,1,0.5),(1,1,2),(1,1,0.1),(1,1,10),(1,0.37,2.9),(1,1,1e-3),(3,4,5)]:
    S,F0,CT,CF,CL = consts(m)
    print("%-18s %9.5f %9.5f %10.5f %10.5f %10.5f %8.4f" % (str(m),S,F0,CT,CF,CL,CT/CL))
