# Fibre sizes of the one-octave entrance map F: [2Y,4Y) -> [Y,2Y), x'' -> first orbit value below 2Y.
import numpy as np
for j in (16,20,22):
    Y=2**j; x=np.arange(2*Y,4*Y,dtype=np.int64); steps=np.zeros(len(x),np.int64)
    while True:
        a=x>=2*Y
        if not a.any(): break
        xa=x[a]; x[a]=np.where(xa&1,(3*xa+1)//2,xa//2); steps[a]+=1
    cnt=np.bincount(x-Y,minlength=Y)
    h=np.bincount(cnt)
    print(f"Y=2^{j}: mean fibre={cnt.mean():.4f} var={cnt.var():.3f} max={cnt.max()} P(size=k) k=0..: "+" ".join(f"{v/Y:.2e}" for v in h)+f"  mean steps={steps.mean():.2f} max steps={steps.max()}")
