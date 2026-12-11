import re,sys
data=open(sys.argv[1],'rb').read().decode('latin-1')
# keep only after %%EndProlog / first %%Page
i=data.find('%%Page:')
data=data[i:]
out=[]
for line in data.split('\n'):
    if line.startswith('%%Page:'):
        out.append('\n\n=== PAGE '+line.split()[1]+' ===\n')
        continue
    if line.startswith('%'): continue
    # skip binary/hex image data lines
    if re.fullmatch(r'[0-9A-Fa-f]{40,}',line.strip()): continue
    toks=re.findall(r'\((?:\\.|[^()\\])*\)|\by\b',line)
    for t in toks:
        if t=='y': out.append('\n'); continue
        s=t[1:-1]
        s=s.replace('\\014','fi').replace('\\013','ff').replace('\\015','fl').replace('\\016','ffi').replace('\\017','ffl')
        s=re.sub(r'\\([()\\])',r'\1',s)
        s=re.sub(r'\\(\d{3})',lambda m: chr(int(m.group(1),8)) if 32<=int(m.group(1),8)<127 else '~',s)
        out.append(s+' ')
open(sys.argv[2],'w').write(''.join(out))
