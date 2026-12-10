"""Leave-one-out check of the one- and two-letter laws (data from intuitionist_T0xx_fit.py, hard-coded)."""
import numpy as np
D = [("Figure-8",9.2356,6,6),("Butterfly I",19.9356,13,11),("Bumblebee",101.1845,65,59),("Moth I",24.2049,16,14),
     ("Moth II",42.7836,27,23),("Butterfly III",34.7988,24,18),("Moth III",53.8598,35,27),("Goggles",39.6511,27,19),
     ("Butterfly IV",244.1753,171,123),("Dragonfly",36.7691,24,22),("Yarn",72.6434,48,42),("Yin-yang Ia",29.6013,20,16),
     ("Yin-yang IIa",118.3969,79,61)]
e1=[];e2=[]
for k in range(len(D)):
    tr=[d for i,d in enumerate(D) if i!=k]; nm,T,n,r=D[k]
    y=np.array([d[1] for d in tr])
    c1=np.linalg.lstsq(np.array([[d[2]] for d in tr],float),y,rcond=None)[0]
    c2=np.linalg.lstsq(np.array([[d[3],d[2]-d[3]] for d in tr],float),y,rcond=None)[0]
    e1.append(100*(T-c1[0]*n)/T); e2.append(100*(T-c2[0]*r-c2[1]*(n-r))/T)
    print(f"{nm:14s} LOO err one-letter {e1[-1]:6.2f}%  two-letter {e2[-1]:6.2f}%")
print("RMS one-letter %.2f%%  two-letter %.2f%%" % (np.sqrt(np.mean(np.square(e1))), np.sqrt(np.mean(np.square(e2)))))
