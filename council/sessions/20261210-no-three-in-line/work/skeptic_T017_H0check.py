# SKEPTIC T017: check of the elementary Proposition H0 for two hyperbolas H_k1 u H_k2 on {1..p-1}^2:
# chi(k1)=chi(k2)=1  => the main diagonal y=x holds 4 points; chi(-k1)=chi(-k2)=1 => the line x+y=p holds 4 points.
def chi(a,p): return 1 if pow(a%p,(p-1)//2,p)==1 else -1
bad=0; tested=0
for p in [q for q in range(5,200) if all(q%r for r in range(2,int(q**.5)+1))]:
    inv={x:pow(x,p-2,p) for x in range(1,p)}
    for k1 in range(1,p):
        for k2 in range(k1+1,p):
            S=[(x,k1*inv[x]%p) for x in range(1,p)]+[(x,k2*inv[x]%p) for x in range(1,p)]
            diag=sum(1 for x,y in S if x==y); anti=sum(1 for x,y in S if x+y==p)
            if chi(k1,p)==chi(k2,p)==1:
                tested+=1; bad+= diag!=4
            if chi(-k1,p)==chi(-k2,p)==1:
                tested+=1; bad+= anti!=4
print("cases tested",tested,"failures",bad)
