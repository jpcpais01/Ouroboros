# random uniform-ish 2-regular configurations (switch chain) : mean # same mod-2 class non-axis pairs
import random
def rand2reg(n,steps=None):
    # start: rows y have columns y, y+1 mod n ; then random switches preserving margins
    P=set(); 
    for y in range(n): P.add((y,y)); P.add(((y+1)%n,y))
    P=list(P); S=set(P)
    for _ in range(steps or 50*n*n):
        i,j=random.randrange(2*n),random.randrange(2*n)
        (x1,y1),(x2,y2)=P[i],P[j]
        if x1==x2 or y1==y2: continue
        a,b=(x2,y1),(x1,y2)
        if a in S or b in S: continue
        S-= {P[i],P[j]}; P[i],P[j]=a,b; S|={a,b}
    return P
for n in [8,9,10]:
    tot=0; R=400
    for _ in range(R):
        P=rand2reg(n); s=0
        for i in range(len(P)):
            for j in range(i+1,len(P)):
                (x1,y1),(x2,y2)=P[i],P[j]
                if x1!=x2 and y1!=y2 and (x1-x2)%2==0 and (y1-y2)%2==0: s+=1
        tot+=s
    print(n,"random 2-regular mean same-class non-axis pairs:",tot/R)
