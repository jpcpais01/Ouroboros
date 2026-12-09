# SCHOLAR T027: lower-bound scan of E(TM)=limsup n/(s+P) via longest previous factor (suffix automaton).
# dio = 1 + E.  Finite prefix => lower bound only.
import sys
N = 1 << 17
t = [bin(i).count('1') & 1 for i in range(N)]
# suffix automaton, tracking for each j the longest suffix of t[0..j] that occurred ending earlier
link=[-1]; length=[0]; nxt=[{}]; firstend=[-1]; last=0
best=0.0; bestj=None
cur_state=0; cur_len=0
for j,c in enumerate(t):
    # match step: longest suffix of t[0..j] occurring in t[0..j-1]
    while cur_state!=-1 and c not in nxt[cur_state]:
        cur_state=link[cur_state]; cur_len = length[cur_state] if cur_state!=-1 else 0
    if cur_state==-1: cur_state=0; cur_len=0
    else: cur_state=nxt[cur_state][c]; cur_len+=1
    l=cur_len
    if l>0 and j+1-l>0:
        r=l/(j+1-l)
        if r>best+1e-12: best=r; bestj=(j,l)
    # extend automaton with c
    p=last; q=len(length); length.append(length[p]+1); link.append(0); nxt.append({}); firstend.append(j)
    while p!=-1 and c not in nxt[p]:
        nxt[p][c]=q; p=link[p]
    if p==-1: link[q]=0
    else:
        r_=nxt[p][c]
        if length[p]+1==length[r_]: link[q]=r_
        else:
            cl=len(length); length.append(length[p]+1); link.append(link[r_]); nxt.append(dict(nxt[r_])); firstend.append(firstend[r_])
            while p!=-1 and nxt[p].get(c)==r_:
                nxt[p][c]=cl; p=link[p]
            link[r_]=cl; link[q]=cl
    last=q
    # keep matched state valid w.r.t. clones: cur_state remains a valid state of the old automaton
    if (j+1) & j == 0 and j>=1023: print(f"N={j+1}: max n/(s+P) so far = {best:.6f} at (j,l)={bestj}; dio lower bound {1+best:.6f}")
print("final", 1+best)
