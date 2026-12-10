# drive craftsman_T027_window.run: phi(m)=Phi_m(1) for all m<=J, and sup over s in [lo,hi] of |Phi_m(2^s)|
import sys, math, numpy as np, time
sys.path.insert(0, '.')
from craftsman_T027_window import run
J = int(sys.argv[1]); base = int(sys.argv[2]) if len(sys.argv) > 2 else 3
lo = -80; hi = int(2.2*J*math.log2(base)) + 80
t = time.time()
_, _, res = run(J, lo, hi, base, M=64, levels_out=set(range(1, J+1)))
eta = 1 - (lambda p: -(p*math.log2(p)+(1-p)*math.log2(1-p)))(1/math.log2(3))
print(f"# base={base} J={J} window s in [{lo},{hi}] time={time.time()-t:.1f}s eta={eta:.6f}")
print("# m  phi(m).real  phi(m).imag  |phi(m)|  sup_window|Phi_m|  argmax_s  s-m*log2(base)  sup*m*3^(eta m)  sup*e^sqrt(m)")
for m in range(1, J+1):
    s0, G = res[m]
    phi = G[0 - s0]
    seg = np.abs(G[lo - s0: hi - s0 + 1])
    i = int(seg.argmax()); smax = lo + i
    sup = seg[i]
    print(f"{m:4d} {phi.real:+.6e} {phi.imag:+.6e} {abs(phi):.6e} {sup:.6e} {smax:5d} {smax-m*math.log2(base):+7.2f} {sup*m*3**(eta*m):.4f} {sup*math.exp(math.sqrt(m)):.4f}")
