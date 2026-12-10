# Averaged renewal model in u=log2 n for the weighted node measure G of a backward tree:
#   G = delta_{u_a} + K*G,  K = 1/2 delta_{+1} + 1/2 delta_{1-log2 3}   (mass 1, mean m1 = 1 - (log2 3)/2)
# (child 2y has weight-ratio 1/2; child (2y-1)/3 exists for 1/3 of y and has weight ratio ~3/2 -> 1/2 on average)
# R(U)=N(2^U)/2^U = int 2^{u-U} G(du).  Modes: complex zeros of 1-phi(xi), phi(xi)=E e^{i xi step}.
import numpy as np
from scipy.optimize import fsolve
lam=np.log2(3); m1=1-lam/2
print("m1=%.6f  kappa=1/(m1 ln2)=%.6f  (2/ln(4/3)=%.6f)"%(m1,1/(m1*np.log(2)),2/np.log(4/3)))
def phi(x): return 0.5*np.exp(1j*x)+0.5*np.exp(1j*x*(1-lam))
def dphi(x): return 0.5j*np.exp(1j*x)+0.5j*(1-lam)*np.exp(1j*x*(1-lam))
print(" q   ||q lam||   zero xi*/(2pi)        decay/octave  e-fold(octaves)  rel.amp in R   (amp = residue ratio)")
for q in [1,2,5,7,12,17,24,29,41,53,65,94,106,147,200,253,306,359,665]:
    def f(v):
        z=v[0]+1j*v[1]; w=1-phi(z); return [w.real,w.imag]
    x0=2*np.pi*q
    sol=fsolve(f,[x0,0.01],xtol=1e-14); z=sol[0]+1j*sol[1]
    # mode in G: e^{i z (u-u_a)} * 1/(-phi'(z)) * i ... compare with mean component 1/m1
    # R-mode / R-mean = [ (1/(ln2 + i z)) / (-i phi'(z)) ] / [ (1/ln2)/m1 ]  (times 2 for the conjugate pair)
    amp=2*abs((1/(np.log(2)+1j*z))/(-1j*dphi(z)))/((1/np.log(2))/m1)
    th=q*lam-round(q*lam)
    print("%4d  %+.5f   %.6f %+.6fi   %.2e      %9.1f        %.2e"%(q,th,z.real/(2*np.pi),z.imag/(2*np.pi),z.imag,1/z.imag if z.imag>0 else np.inf,amp))
