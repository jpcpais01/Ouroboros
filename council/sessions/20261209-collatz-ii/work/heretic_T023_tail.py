# HERETIC T023: the (N)-function D(Y)=max_{Y<=a<2Y} d(a) on dyadic blocks (any fat ray or fat divergent
# orbit of mass L forces D(Y)>=L for all large Y). Also A_eps counts. Data: heretic_T023_visits.c.
import numpy as np, sys, math
X=int(sys.argv[1]); V=np.fromfile(sys.argv[2],dtype=np.uint32).astype(np.float64); d=V/(X/2)
AREL=int(sys.argv[3])
print("# X=%d  block [Y,2Y): max d, argmax, max d * Y^log3(2), argmax base3 tail, mean d*a"%X)
Y=8
while 2*Y<=AREL:
    blk=d[Y:2*Y]; i=int(np.argmax(blk)); a=Y+i
    t=np.base_repr(a,3)[-8:]
    print("%9d %.4e %9d %7.3f %s %.3f"%(Y,blk[i],a,blk[i]*Y**(math.log(2)/math.log(3)),t,(blk*np.arange(Y,2*Y)).mean()))
    Y*=2
for eps in [0.1,0.03,0.01,0.003,0.001]:
    S=np.nonzero(d[1:AREL+1]>=eps)[0]+1
    print("eps=%g: |A_eps cap [1,%d]|=%d, max element %d"%(eps,AREL,len(S),S.max()))
