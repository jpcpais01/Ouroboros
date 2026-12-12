"""E2: question-wording model. Features: bag of words/bigrams, numbers, 'by'/'before', length. Model: logit y = a + b*logit(p) + w.x (L2).
Fit on half 1 (t_end < median), score on half 2, and the reverse. Gain in log-loss over price-only fit on the SAME training half. Trade: net 2c half-spread."""
import sys, re; sys.path.insert(0,'.')
from heretic_T012_lib import *
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.linear_model import LogisticRegression
import scipy.sparse as sp
d=load()
def logit(p): p=np.clip(p,0.005,0.995); return np.log(p/(1-p))
def norm(q):
    q=q.lower(); q=re.sub(r"\d{4}-\d{2}-\d{2}"," DATE ",q); q=re.sub(r"\$?\d[\d,\.]*[kmb]?%?"," NUM ",q); return q
out=[]
for col in ["p_s7","p_s3","p_a7"]:
    x=d[d[col].notna()].reset_index(drop=True); x["qn"]=x.question.fillna("").map(norm)
    for tr,te in [(1,2),(2,1)]:
        A=x[x.half==tr]; B=x[x.half==te]
        cv=CountVectorizer(min_df=25,ngram_range=(1,2),binary=True,max_features=3000).fit(A.qn)
        def feat(D): 
            X=cv.transform(D.qn)
            return sp.hstack([sp.csr_matrix(logit(D[col].values)[:,None]),X]).tocsr()
        XA,XB=feat(A),feat(B)
        # baseline: price only recalibration on train
        base=LogisticRegression(C=1e6,max_iter=500).fit(XA[:,:1],A.y); pb=base.predict_proba(XB[:,:1])[:,1]
        raw=np.clip(B[col].values,0.005,0.995)
        ll=lambda p,y:-(y*np.log(np.clip(p,1e-6,1))+(1-y)*np.log(np.clip(1-p,1e-6,1))).mean()
        best=None
        for C in [0.003,0.01,0.03,0.1]:
            # inner choice of C by 3-fold grouped cv on train (by endweek)
            from sklearn.model_selection import GroupKFold
            sc=[]
            for a,b in GroupKFold(3).split(XA,A.y,A.endweek):
                m=LogisticRegression(C=C,max_iter=1000).fit(XA[a],A.y.values[a]); sc.append(ll(m.predict_proba(XA[b])[:,1],A.y.values[b]))
            if best is None or np.mean(sc)<best[0]: best=(np.mean(sc),C)
        m=LogisticRegression(C=best[1],max_iter=2000).fit(XA,A.y); pm=m.predict_proba(XB)[:,1]
        yb=B.y.values; cb=cl(B)
        # bootstrap-free paired se of per-market logloss difference, cluster by endday
        dl=(-(yb*np.log(pb)+(1-yb)*np.log(1-pb)))-(-(yb*np.log(pm)+(1-yb)*np.log(1-pm)))
        g,se=se_cluster(dl,cb)
        dl_raw=(-(yb*np.log(raw)+(1-yb)*np.log(1-raw)))-(-(yb*np.log(pm)+(1-yb)*np.log(1-pm))); gr,ser=se_cluster(dl_raw,cb)
        print(f"{col} train half{tr}->test half{te}: n_test={len(B)} C={best[1]} logloss gain vs recalibrated price {g:+.5f} (se {se:.5f}, t={g/se:+.2f}); vs raw price {gr:+.5f} (se {ser:.5f})")
        log(id=f"E2_{col}_{tr}to{te}",family="E2_text",desc="BoW+logit(p) L2 trained on one half scored on other: logloss gain vs recalibrated price",n=len(B),ncl=int(cb.max()+1),net=g,se=se,t=g/se,note=f"C={best[1]}; vs raw gain {gr:+.5f}")
        # trading on test half
        for thr in [0.03,0.05,0.08]:
            for side in ["yes","no"]:
                edge=(pm-B[col].values) if side=="yes" else (B[col].values-pm)
                k=edge>thr
                if k.sum()<30: continue
                S=B[k]; r=evaluate(S,col,side)
                if r.get("n",0)>=30:
                    print(f"     trade {side} when model edge>{thr}: n={r['n']} net/contract={r['net']:+.4f} se={r['se']:.4f} t={r['t']:+.2f} ncl={r['ncl']} gross={r['gross']:+.4f}")
                    log(id=f"E2trade_{col}_{tr}to{te}_{side}_{thr}",family="E2_trade",desc="text-model trade on test half",n=r["n"],ncl=r["ncl"],net=r["net"],se=r["se"],t=r["t"])
        if col=="p_s7":
            names=np.array(["logit_p"]+list(cv.get_feature_names_out())); co=m.coef_[0]; o=np.argsort(co)
            print("     most negative words (price too high):",list(names[o[:10]])," most positive:",list(names[o[-10:]]))
