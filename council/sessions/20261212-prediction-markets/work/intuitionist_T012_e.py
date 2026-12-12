from intuitionist_T012_common import *
d=load('polymarket'); S=stack(d)
S['life']=S.age+S.lead; S['lf']=np.log(S.life); S['ph']=S.age/S.life   # phase of life elapsed
for c in ['la','ll','lf','ph']: S[c+'_z']=S.z*S[c]
def show(cols,label,grp='wk'):
    m=glm(S,cols,groups=grp); print(label); print(tab(m).T.to_string()); print('llf',round(m.llf,1))
show(['z','la_z'],'age')
show(['z','lf_z'],'log sched life')
show(['z','ph_z'],'phase')
show(['z','la_z','lf_z'],'age + life')
show(['z','la_z','ph_z'],'age + phase')
show(['z','la_z','ll_z','lf_z','ph_z'],'all four')
# category regex
q=S.q.fillna('').str.lower()
S['crypto']=q.str.contains('bitcoin|btc|ethereum|solana|xrp|crypto|price of|ethereum').astype(float)
S['sports']=q.str.contains(r' vs\.? |nba|nfl|mlb|nhl|spread|o/u|map |set |match').astype(float)
S['crypto_z']=S.crypto*S.z; S['sports_z']=S.sports*S.z
show(['z','la_z','lf_z','crypto','crypto_z','sports','sports_z'],'age+life+category')
show(['z','la_z','negrisk'],'age + negrisk intercept')
S['neg_z']=S.negrisk*S.z
show(['z','la_z','negrisk','neg_z'],'age + negrisk int+slope')
