import numpy as np, math
for j in (10,11,12):
    P=np.load(f'phi{j}.npy'); q=3**j; ab=np.abs(P).copy(); ab[np.arange(q)%3==0]=0
    dl={}; v=1
    for s in range(2*3**(j-1)): dl[v]=s; v=v*2%q
    idx=np.argsort(-ab)[:14]
    print("j",j, "jlog2 3=%.1f"%(j*math.log2(3)))
    for x in idx:
        x=int(x); s=dl[x]; sm=dl[(-x)%q]; o=2*3**(j-1)
        s2 = s if s<o/2 else s-o; sm2= sm if sm<o/2 else sm-o
        print(f"  xi/q={x/q:.4f} |Phi|={ab[x]:.5f}  s(xi)={s2}  s(-xi)={sm2}")
