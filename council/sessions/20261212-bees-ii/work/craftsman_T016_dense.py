import numpy as np, math, json
from multiprocessing import Pool
import craftsman_T016_curve as C
if __name__=="__main__":
    es=np.round(np.arange(3.0,100.001,0.2),2)
    with Pool(3) as p: res=p.map(C.t1,[10.0**e for e in es])
    out=[dict(e=float(e),t1=float(r[0]),off=float(r[0]-e*math.log(10)/math.log(C.phi))) for e,r in zip(es,res)]
    json.dump(out,open('craftsman_T016_t1_dense.json','w'))
