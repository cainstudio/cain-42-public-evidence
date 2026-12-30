"""Independent re-implementation of the operations and the search, written only to compare with the C program."""
M=65535
F=[lambda v:((v<<1)|(v>>15))&M,lambda v:((v<<5)|(v>>11))&M,lambda v:(v+1)&M,lambda v:v^0x5A3C,lambda v:v*3&M,lambda v:v^(v>>3),lambda v:(v^(v<<7))&M,lambda v:(v+0x0F0F)&M]
T=[[f(v) for v in range(65536)] for f in F]
assert all(len(set(t))==65536 for t in T)
I=[]
for t in T:
    q=[0]*65536
    for a,b in enumerate(t): q[b]=a
    I.append(q)
def run(s,xs):
    for p in s: t=T[p]; xs=[t[x] for x in xs]
    return tuple(xs)
def back(s,xs):
    for p in reversed(s): t=I[p]; xs=[t[x] for x in xs]
    return tuple(xs)
def search(a,b,ops,budget):
    a,b=tuple(a),tuple(b)
    if a==b: return [],0
    seen=[{a:[]},{b:[]}]; fr=[[a],[b]]; c=0
    while True:
        s=0 if len(fr[0])<=len(fr[1]) else 1
        if not fr[s]: s=1-s
        if not fr[s]: return None,c
        new=[]
        for st in fr[s]:
            for o,seq in enumerate(ops):
                if c+len(seq)>budget: return None,c
                c+=len(seq); k=run(seq,st) if s==0 else back(seq,st)
                if k in seen[s]: continue
                p=seen[s][st]+[o] if s==0 else [o]+seen[s][st]
                if k in seen[1-s]: return (p+seen[1][k] if s==0 else seen[0][k]+p),c
                seen[s][k]=p; new.append(k)
        fr[s]=new
