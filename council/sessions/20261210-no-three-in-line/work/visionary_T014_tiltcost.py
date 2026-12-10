# VISIONARY T014: is the I-tilt a "cheap strategy" for the lower tail P(T=0)?
# Using CRAFTSMAN's sampler P_lam(S) ~ exp(-lam*I(S)) on 2-regular S (craftsman_T012_maxent.c):
#   KL(lam) = KL(P_lam||P_0) = -lam*E_lam[I] + int_0^lam E_s[I] ds      (thermodynamic integration)
#   mean-field cost f(lam) = KL(lam) + E_lam[T]   (Poisson cost of T=0 inside the tilted ensemble)
# Compare min_lam f with f(0)=E_0[T] (Guy-Kelly) and with the exact -ln P_0(T=0) = ln(M(n)/Z(n)).
# usage: python3 visionary_T014_tiltcost.py n Z(n) [maxent binary]
import sys, subprocess, re, math, numpy as np
from math import comb, factorial
n=int(sys.argv[1]); Z=int(sys.argv[2]); exe=sys.argv[3] if len(sys.argv)>3 else '/tmp/vis/maxent'
def M2(n):  # number of n x n 0/1 matrices with all row and column sums 2 (A001499)
    return sum((-1)**k*factorial(n)**2*factorial(2*n-2*k)//(factorial(k)*factorial(n-k)**2*2**(2*n-k)) for k in range(n+1))
M=M2(n); exact=math.log(M/Z) if Z>0 else float("nan")
grid=np.linspace(0,5.0,26)/n
EI=[];ET=[];P0=[]
for lam in grid:
    out=subprocess.run([exe,str(n),f"{lam:.6f}","3000","2","7","/dev/null"],capture_output=True,text=True).stdout
    m=re.search(r"meanI=([\d.]+) meanT=([\d.]+) P\(T=0\)=([\d.]+)",out)
    EI.append(float(m.group(1)));ET.append(float(m.group(2)));P0.append(float(m.group(3)))
EI=np.array(EI);ET=np.array(ET)
cum=np.concatenate([[0],np.cumsum((EI[1:]+EI[:-1])/2*np.diff(grid))])
KL=-grid*EI+cum
f=KL+ET
print(f"n={n}: M={M}, Z={Z}, exact -ln P0(T=0) = {exact:.2f};  Guy-Kelly E0[T] = {ET[0]:.2f}")
print(" lam*n   E[I]     E[T]   P(T=0)    KL     f=KL+E[T]")
for i in range(0,len(grid),2):
    print(f" {grid[i]*n:4.1f}  {EI[i]:7.1f}  {ET[i]:6.2f}  {P0[i]:.4f}  {KL[i]:6.2f}  {f[i]:6.2f}")
k=int(np.argmin(f)); print(f"min f = {f[k]:.2f} at lam*n={grid[k]*n:.1f};  exact/E0T = {exact/ET[0]:.3f},  minf/E0T = {f[k]/ET[0]:.3f}")
