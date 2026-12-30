import csv, math, random, re, collections as K
R=[r for r in csv.DictReader(open('claims.csv')) if r['outcome'] in('SUPPORTED','NOT_SHOWN','CONTRADICTED')]
Y=[int(r['outcome']=='SUPPORTED') for r in R]; G=[r['folder'] for r in R]; n=len(R)
TOK=[re.findall(r'[a-z]+',r['question'].lower()) for r in R]
S='best|textbook|known rule|strong|rival|usual|standard|optimal|simple rule'; Wk='random|chance|blind|rotation|without|new start|nothing|first|before|old'
def kind(q):
    q=q.lower(); return 'strong' if re.search(rf'\b({S})',q) else 'weak' if re.search(rf'\b({Wk})\b',q) else 'other'
KD=[kind(r['question']) for r in R]
def sims(i,mem):
    df=K.Counter(w for j in mem for w in set(TOK[j])); N=len(mem)
    v=lambda t:{w:c*math.log((1+N)/(1+df[w])) for w,c in K.Counter(t).items()}
    a=v(TOK[i]); na=math.sqrt(sum(x*x for x in a.values())) or 1; out=[]
    for j in mem:
        b=v(TOK[j]); nb=math.sqrt(sum(x*x for x in b.values())) or 1; out.append(sum(x*b.get(w,0) for w,x in a.items())/na/nb)
    return out
rnd=random.Random(158)
def fore(allowed,shuf=True):
    P={k:[None]*n for k in('base','memory','opponent','shuffled')}
    for i in range(n):
        m=[j for j in range(n) if G[j]!=G[i] and allowed(i,j)]
        if len(m)<20: continue
        b=sum(Y[j] for j in m)/len(m); s=sims(i,m); f=lambda ys:(3*b+sum(x*y for x,y in zip(s,ys)))/(3+sum(s))
        P['base'][i]=b; P['memory'][i]=f([Y[j] for j in m]); q=[Y[j] for j in m if KD[j]==KD[i]]; P['opponent'][i]=(3*b+sum(q))/(3+len(q))
        if shuf:
            ys=[Y[j] for j in m]; z=0
            for _ in range(200): rnd.shuffle(ys); z+=(f(ys)-Y[i])**2
            P['shuffled'][i]=z/200
    return P
def diff(P,a,b,sq=lambda k,p,i:p if k=='shuffled' else (p-Y[i])**2):
    d=K.defaultdict(list)
    for i in range(n):
        if P['base'][i] is not None: d[G[i]].append(sq(a,P[a][i],i)-sq(b,P[b][i],i))
    g=[(sum(x),len(x)) for x in d.values()]; q=random.Random(158); bs=[]
    for _ in range(10000): c=q.choices(g,k=len(g)); bs.append(sum(x for x,_ in c)/sum(l for _,l in c))
    bs.sort(); return f'{sum(x for x,_ in g)/sum(l for _,l in g):+.4f} ({bs[249]:+.4f} to {bs[9749]:+.4f}), {sum(l for _,l in g)} claims, {len(g)} packages'
P=fore(lambda i,j:True)
print('claims',n,'supported',sum(Y),'packages',len(set(G)))
print('Brier base',round(sum((p-y)**2 for p,y in zip(P['base'],Y))/n,4))
print('MAIN memory - base      ',diff(P,'memory','base'))
print('memory - shuffled memory',diff(P,'memory','shuffled')); print('opponent rule - base    ',diff(P,'opponent','base'))
for k in('strong','weak','other'): q=[Y[i] for i in range(n) if KD[i]==k]; print('  opponent',k,sum(q),'of',len(q))
for name in('memory','opponent'):
    o=sorted(range(n),key=lambda i:P[name][i])[:n//3]; print(f'lowest third by {name}: supported lost {sum(Y[i] for i in o)} of {sum(Y)} = {sum(Y[i] for i in o)/sum(Y):.2f}; not supported avoided {len(o)-sum(Y[i] for i in o)} of {n-sum(Y)}')
T=fore(lambda i,j:R[j]['date']<R[i]['date'],False); print('earlier dates only: memory - base  ',diff(T,'memory','base')); print('earlier dates only: opponent - base',diff(T,'opponent','base'))
al=list(range(n)); pr=sorted(((s,i,j) for i in al for j,s in zip(al,sims(i,al)) if i<j and G[i]!=G[j]),reverse=True)[:12]
print('most similar pairs'); [print(f'{s:.2f} {R[i]["outcome"]}/{R[j]["outcome"]} | {R[i]["claim"]}: {R[i]["question"]} || {R[j]["claim"]}: {R[j]["question"]}') for s,i,j in pr]
