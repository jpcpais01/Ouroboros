import numpy as np
from scipy.optimize import minimize_scalar
# hex prism side a=1, base closed by 3 rhombi; apex height h below the hexagon-corner plane.
# rhombus area = (3*sqrt(3)/2... ) param: wax area of closure vs flat hexagon, volume fixed by shifting.
a=1.0
hexA=3*np.sqrt(3)/2*a*a
def area(h):  # three rhombi, each with diagonals: short = a*sqrt3 , long = sqrt(a^2*3... ) use geometry
    d1=np.sqrt(3)*a            # short diagonal (between alternate hexagon corners)
    d2=2*np.sqrt((a*0.5)**2*0+ (h*1.0)**2 + (a/2)**2*0)  # placeholder
    return None
# direct: apex at (0,0,-h); alternate corners at radius a, z=0 (three at angles 0,120,240 on 'rim', rhombus vertices)
# rhombus = apex, corner_i, far corner (angle 60+..), corner_{i+1}. Rhombus diagonals: corner_i-corner_{i+1} (length sqrt3 a)
# and apex-to-opposite hexagon vertex (at z=0, radius a, angle 60 offset): vector length sqrt(a^2+h^2)... 
def A(h):
    d1=np.sqrt(3)*a
    # opposite vertex is at distance a from axis, apex at depth h => distance sqrt(a^2+h^2)? only if on same side; yes
    # but rhombus needs the *midpoint* of the sides... use triangle areas:
    P=[np.array([a*np.cos(t),a*np.sin(t),0]) for t in np.deg2rad([0,120,240])]
    Q=[np.array([a*np.cos(t),a*np.sin(t),0]) for t in np.deg2rad([60,180,300])]
    apex=np.array([0,0,-h]) # 'dip' of three-rhombus cap: sphere-like
    tot=0
    for i in range(3):
        for j in (i,(i-1)%3):
            pass
    # rhombus i : apex, P_i, Q_i, P_{i+1}; Q_i between P_i,P_{i+1}? angle 60 between 0 and120 ok
    for i in range(3):
        p,q,r=P[i],Q[i],P[(i+1)%3]
        tot+=0.5*np.linalg.norm(np.cross(p-apex,q-apex))+0.5*np.linalg.norm(np.cross(q-apex,r-apex))
    return tot
# NOTE this cap has rim hexagon *vertices* at z=0 but rhombi must also bulge: true Maraldi cap has the 3 Q (alt vertices) at z=0 and P at z=0 too?
# real cell: alternate hexagon vertices lie at z=0 and the others at z=+? Skip; use known: save = (3sqrt2... )
print("flat hex area",hexA)
res=minimize_scalar(lambda h:A(h),bounds=(0.01,3),method='bounded');print(res.x,res.fun)
# known Koenig/Maraldi formula: total area S(th)=6as+ (3/2)a^2( sqrt3/2 ... ) compute with cot form
def S(th,a=1,s=0): # cap area increment vs flat hexagon: 3a^2*sqrt3/2... 
    return (3*np.sqrt(3)/2)*a*a*(1/np.sin(th)-... ) if False else None
th=np.arccos(1/3);print(np.degrees(np.pi-th),'Maraldi 109.47')
