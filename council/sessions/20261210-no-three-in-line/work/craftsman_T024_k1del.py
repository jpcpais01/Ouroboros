"""CRAFTSMAN T024, kill test K1 (targeted version) for X(kappa): take Flammenkamp 2n solutions S (1997 database),
choose the k = floor(kappa n) deleted points K by annealing to MAXIMIZE free(S minus K); surplus = free - k.
(Random K gives surplus ~0.1-0.7, ARCHITECT T020.)  X(kappa) at this n would need surplus < 0; any 2n solution gives >= 0,
so the question is the GROWTH of the maximal surplus with n.  usage: python3 craftsman_T024_k1del.py free_bin db kappa iters per_n"""
import sys, subprocess, random, collections
FREE,DB,kap,IT,PER=sys.argv[1],sys.argv[2],float(sys.argv[3]),sys.argv[4],int(sys.argv[5])
AL="0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz#$%&@?!()[]<>{}=*+|-/~^_:;,."
byn=collections.defaultdict(list)
for l in open(DB,encoding='latin-1').read().split():
    n=(len(l)-1)//2; byn[n].append([(AL.index(l[1+i]),i//2) for i in range(2*n)])
rng=random.Random(5)
print(f"kappa={kap}: n, #configs tried, k, surplus with random K (iters=0), max surplus annealed K (per config)")
for n in sorted(byn):
    if n<int(sys.argv[6] if len(sys.argv)>6 else 12): continue
    k=int(kap*n); cf=rng.sample(byn[n],min(PER,len(byn[n]))); r0=[];r1=[]
    for j,S in enumerate(cf):
        inp="\n".join(f"{x} {y}" for x,y in S)
        o0=subprocess.run([FREE,'del',str(n),str(k),'0',str(j+1),'1','1'],input=inp,capture_output=True,text=True).stdout
        o1=subprocess.run([FREE,'del',str(n),str(k),IT,str(j+1),'1.0','0.05'],input=inp,capture_output=True,text=True).stdout
        r0.append(int(o0.split('surplus=')[1].split()[0])); r1.append(int(o1.split('surplus=')[1].split()[0]))
    print(f"n={n:3d} cfg={len(cf)} k={k:3d} randomK={r0}  annealedK max={max(r1):3d} all={r1}  surplus/n={max(r1)/n:.3f}",flush=True)
