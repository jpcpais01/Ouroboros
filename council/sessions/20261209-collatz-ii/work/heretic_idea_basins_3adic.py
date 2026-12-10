# Is kappa(y)=y*dens(Pred*(y)) a function on Z_3 (the density of a stationary measure)?
import numpy as np
b=np.loadtxt("heretic_idea_basins_X2e8.out"); y=b[:,0].astype(np.int64); c=b[:,1]; k=b[:,2]
# 1) exact tree identity: count(y)=count(2y)+[y=2 mod 3]count((2y-1)/3)  (+1 if y itself in (X/2,X], never here)
bad=0
for yy in range(4,50000):
    if yy%3==0: continue
    rhs=c[2*yy-1]+(c[(2*yy-1)//3-1] if yy%3==2 else 0)
    if rhs!=c[yy-1]: bad+=1
print("tree identity violations y<5e4:",bad)
# 2) class structure mod 3^j, using y in [33333,100000)
m=(y>=33333)&(y%3!=0)
Y=y[m]; K=k[m]; tot=K.var()
for j in range(1,9):
    r=Y%3**j; means={}; within=0
    for cl in np.unique(r):
        s=K[r==cl]; means[cl]=s.mean(); within+=((s-s.mean())**2).sum()
    mv=np.array(list(means.values()))
    print(f"mod 3^{j}: classes={len(mv)} (~{len(Y)//len(mv)}/class) min mean={mv.min():.3f} max mean={mv.max():.2f} max/min={mv.max()/mv.min():.1f}  within-class var / total = {within/len(Y)/tot:.4f}")
# 3) harmonic equation on Z_3 numerically: kappa(y) vs kappa(2y)/2 + 3y/(2y-1) kappa((2y-1)/3)
yy=np.arange(10000,50000); yy=yy[yy%3!=0]
lhs=k[yy-1]; rhs=k[2*yy-1]/2+np.where(yy%3==2,3*yy/(2*yy-1)*k[np.maximum((2*yy-1)//3-1,0)],0)
print("harmonic eq kappa=L kappa: max rel err",np.max(abs(lhs-rhs)/lhs))
