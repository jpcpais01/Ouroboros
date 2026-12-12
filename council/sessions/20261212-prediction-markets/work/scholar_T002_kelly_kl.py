# Check: max_x f ln(1+x(1-p)/p)+(1-f) ln(1-x) equals KL(f||p) at x*=(f-p)/(1-p); second-order approx; spread effect.
import numpy as np
from scipy.optimize import minimize_scalar
def g(x,f,p): return f*np.log(1+x*(1-p)/p)+(1-f)*np.log(1-x)
def kl(f,p): return f*np.log(f/p)+(1-f)*np.log((1-f)/(1-p))
for p,f in [(0.5,0.51),(0.03,0.021),(0.97,0.978),(0.2,0.18),(0.9,0.89)]:
    r=minimize_scalar(lambda x:-g(x,f,p),bounds=(0,0.999),method='bounded',options={'xatol':1e-12})
    approx=(f-p)**2/(2*p*(1-p))
    print(f"p={p} f={f}: numeric max growth={-r.fun:.3e} x*={r.x:.5f} formula x*={(f-p)/(1-p):.5f}  KL={kl(f,p):.3e}  quad approx={approx:.3e}")
# Net of a half-spread cost c paid on entry: buy at ask a=p+c
for p,f,c in [(0.5,0.51,0.01),(0.5,0.51,0.005),(0.97,0.978,0.002),(0.97,0.978,0.01)]:
    a=p+c
    gr = kl(f,a) if f>a else 0.0
    print(f"mid p={p}, f={f}, half-spread c={c}: net Kelly growth per bet = {gr:.3e}  (gross {kl(f,p):.3e})")
