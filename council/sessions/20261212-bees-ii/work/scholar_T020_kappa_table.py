# rho(r), kappa(r)=ln(1/rho)/ln(phi), c2(r) for the two-type Poisson process (female: Poi(1) daughters + Poi(r) sons; male: Poi(1/r) daughters)
import numpy as np
from scipy.optimize import fsolve
phi=(1+5**.5)/2
def q_of(r):
    f=lambda x:[np.exp(x[0]-1+r*(x[1]-1))-x[0], np.exp((x[0]-1)/r)-x[1]]
    x=np.array([0.,0.])
    for _ in range(20000): x=np.array([np.exp(x[0]-1+r*(x[1]-1)),np.exp((x[0]-1)/r)])  # f^n(0) -> q
    return fsolve(f,x)
print("r      q_F      q_M     rho       kappa    c2=1/ln phi+1/ln(1/rho)")
for r in [0.05,0.1,0.25,0.5,1,2,4,10,20]:
    q=q_of(r); L=np.array([[1,r],[1/r,0]]); J=np.diag(q)@L
    rho=max(abs(np.linalg.eigvals(J))); kap=np.log(1/rho)/np.log(phi)
    print(f"{r:5} {q[0]:.5f} {q[1]:.5f} {rho:.6f} {kap:.4f}  {1/np.log(phi)+1/np.log(1/rho):.4f}")
