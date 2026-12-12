from intuitionist_T012_common import *
d=load('polymarket'); S=stack(d); S['la_z']=S.z*S.la
med=S.end.median()
for lab,g in [('ALL',S),('D1',S[S.end<med]),('D2',S[S.end>=med])]:
    for grp in ('event','wk'):
        m=glm(g,['negrisk','z','la_z'],groups=grp)
        print(lab,grp,'a_single %.3f  legs-minus-single %.3f (se %.3f, z %.1f)'%(m.params['const'],m.params['negrisk'],m.bse['negrisk'],m.params['negrisk']/m.bse['negrisk']))
