# SCHOLAR T001: check (1) the scalar mgf domination E[exp(theta S')|G] <= exp(phi (e^theta-1) S)
# for S = w.G, w=(w_F,w_M) = h/max(h), h=(1,1/(r phi)), exact binomial mgfs; (2) the constant c0 = lim phi^t theta_t, theta_0=1,
# theta_t = ln(1+theta_{t-1}/phi); (3) offset test T - ln N/ln(phi) vs lnlnln N/ln(phi) on Session-I data.
import numpy as np, math
phi=(1+5**.5)/2
rng=np.random.default_rng(1)
worst=-1e9
for _ in range(200000):
    N=int(rng.integers(5,2000)); r=float(np.exp(rng.uniform(-3,3))); M=max(1,int(round(r*N))); r=M/N
    h=np.array([1,1/(r*phi)]); w=h/h.max()
    GF=int(rng.integers(0,N+1)); GM=int(rng.integers(0,M+1)); th=float(rng.uniform(0,3))
    aF=GF/N; aM=GM/M
    pF=aF+aM-aF*aM; pM=aF
    # log exact mgf
    lm=N*math.log1p(pF*(math.exp(th*w[0])-1))+M*math.log1p(pM*(math.exp(th*w[1])-1))
    S=w[0]*GF+w[1]*GM
    lb=phi*(math.exp(th)-1)*S
    worst=max(worst,lm-lb)
print("max (log exact mgf - log bound) over 2e5 random states (must be <=0):",worst)
th=1.0; 
for t in range(1,60):
    th=math.log1p(th/phi)
    if t in (1,2,5,10,20,40,59): print(t, th*phi**t)
# data
data={1e2:10.86,1e3:15.98,1e4:20.95,1e5:26.00,1e6:31.3}
print("N, T, T-lnN/lnphi, lnlnlnN/lnphi")
for N,T in data.items():
    lN=math.log(N); print(int(N),T,round(T-lN/math.log(phi),2),round(math.log(math.log(lN))/math.log(phi),2))
dip={1e2:6.98,1e3:10.63,1e4:14.00,1e5:17.25,1e6:21.0}
for N,T in dip.items():
    lN=math.log(N); print("dip",int(N),T,round(T-lN/math.log(2),2),round(math.log(math.log(lN))/math.log(2),2))
