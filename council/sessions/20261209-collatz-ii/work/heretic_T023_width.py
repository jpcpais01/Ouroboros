# HERETIC T023: width of A_eps = {a : d(B(a)) >= eps}. A_eps is forward-closed, so (in the tree
# rooted at the cycle {1,2}) its maximal antichains are its leaves (no predecessor in A_eps).
# Theorem (FatPoints.lean, antichain_card_mul_le): #leaves * eps <= sum_{leaves} d <= 1.
import numpy as np, sys
X=int(sys.argv[1]); V=np.fromfile(sys.argv[2],dtype=np.uint32).astype(np.float64); d=V/(X/2)
AREL=int(sys.argv[3]); A=len(d)-1
for eps in [0.3,0.1,0.03,0.01,0.003,0.001]:
    S=set((np.nonzero(d[1:AREL+1]>=eps)[0]+1).tolist())
    leaves=[]
    for a in S:
        if a<=2: continue
        kids=[2*a]+([(2*a-1)//3] if a%3==2 else [])
        if not any(k in S or (k<=A and d[k]>=eps and k>AREL) for k in kids): leaves.append(a)
    sd=sum(d[a] for a in leaves)
    print("eps=%-6g |A|=%5d leaves(width)=%4d  1/eps=%6.0f  sum_leaves d=%.4f  max leaf=%d"%(eps,len(S),len(leaves),1/eps,sd,max(leaves)))
