from intuitionist_T012_common import *
d=load('polymarket'); S=stack(d)
print(len(S))
# 1. age bins: slope/intercept
S['ab']=pd.cut(S.age,[0.5,2,4,8,16,32,64,1000])
print('--- slope by age bin (all leads stacked), cluster event')
out=[]
for k,g in S.groupby('ab'):
    m=glm(g,['z']); out.append((str(k),len(g),m.params['const'],m.bse['const'],m.params['z'],m.bse['z']))
print(pd.DataFrame(out,columns=['age','n','a','se_a','b','se_b']).round(3))
# 2. intercept by lead with slope 1 offset
print('--- intercept by lead (offset z, slope fixed 1), cluster event / end-week')
out=[]
for N,g in S.groupby('lead'):
    m=glm(g,[],offset=g.z); m2=glm(g,[],groups='wk',offset=g.z)
    out.append((N,len(g),m.params.iloc[0],m.bse.iloc[0],m2.bse.iloc[0],(g.y-g.p).mean()))
print(pd.DataFrame(out,columns=['lead','n','a','se_ev','se_wk','gap']).round(3))
# 3. lead bins within age bins? intercept by lead x (age<8, age>=8)
print('--- intercept by lead, by age class')
for lab,msk in [('age<8',S.age<8),('8<=age<32',(S.age>=8)&(S.age<32)),('age>=32',S.age>=32)]:
    out=[]
    for N,g in S[msk].groupby('lead'):
        if len(g)<300: continue
        m=glm(g,[],offset=g.z); out.append((N,len(g),m.params.iloc[0],m.bse.iloc[0]))
    print(lab); print(pd.DataFrame(out,columns=['lead','n','a','se']).round(3).T)
