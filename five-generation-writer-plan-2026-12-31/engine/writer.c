/* CAIN-42 D229-R27/R28: program writer for list functions. No language model, no outside library.
 * It builds programs bottom-up, cheapest first; programs that answer alike on the examples count once.
 * Everything that may evolve is read from an engine file: prices of the building blocks (general and per task feature),
 * own functions, decomposition, self-made tests, split of the budget.
 *   writer ENGINE TASKS [BUDGET]     one result line per task on stdout
 * Work is counted in steps: one building block applied to all examples of a task = 1 step. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#define MAXE 48            /* visible examples + self-made inputs + inputs to answer */
#define MAXL 20
#define LIM 100000
#define MAXOWN 64
#define MAXC 200
#define NFEAT 8
typedef struct { int8_t n; int32_t v[MAXL]; } Val;              /* a number is stored as n = -1, v[0] */
enum { I, L, M, NT };                                           /* number, list, list of yes/no */
typedef struct { const char *name; int nargs, out, in[3]; const char *py; } Op;
enum { ADD,SUB,MUL,DIV,MOD,GT,EQ,LEN,SUM,MAX,MIN,FIRST,LAST,AT,COUNT,
  REV,SORT,UNIQ,TAIL,INIT,INDEX,CUMSUM,CUMMAX,CUMMUL,OCC,PREV,NEXT,RANGE,ONE,
  LADD,LSUB,LRSUB,LMUL,LDIV,LMOD,TAKE,DROP,APP,PRE,REP,
  LLADD,LLSUB,LLMUL,LLMAX,LLMIN,CAT,GATHER,SORTBY,
  MGT,MLT,MEQ,MMGT,MMEQ,NOT,AND,KEEP,WHICH,MCOUNT,TOL,
  WHERE,IF,SET,INS,ABSD,ZIP,REPEACH,NOPS };
static const Op OPS[NOPS] = {
 {"add",2,I,{I,I},"add"},{"sub",2,I,{I,I},"sub"},{"mul",2,I,{I,I},"mul"},{"div",2,I,{I,I},"div"},{"mod",2,I,{I,I},"mod"},{"gt",2,I,{I,I},"gt"},{"eq",2,I,{I,I},"eq"},
 {"len",1,I,{L},"length"},{"sum",1,I,{L},"total"},{"max",1,I,{L},"largest"},{"min",1,I,{L},"smallest"},{"first",1,I,{L},"first"},{"last",1,I,{L},"last"},{"at",2,I,{L,I},"at"},{"count",2,I,{L,I},"count"},
 {"rev",1,L,{L},"rev"},{"sort",1,L,{L},"ordered"},{"uniq",1,L,{L},"uniq"},{"tail",1,L,{L},"tail"},{"init",1,L,{L},"init"},{"index",1,L,{L},"index"},{"cumsum",1,L,{L},"cumsum"},{"cummax",1,L,{L},"cummax"},{"cummul",1,L,{L},"cummul"},{"occ",1,L,{L},"occ"},{"prev",1,L,{L},"prev"},{"next",1,L,{L},"nxt"},{"range",1,L,{I},"upto"},{"one",1,L,{I},"one"},
 {"ladd",2,L,{L,I},"ladd"},{"lsub",2,L,{L,I},"lsub"},{"lrsub",2,L,{L,I},"lrsub"},{"lmul",2,L,{L,I},"lmul"},{"ldiv",2,L,{L,I},"ldiv"},{"lmod",2,L,{L,I},"lmod"},{"take",2,L,{L,I},"take"},{"drop",2,L,{L,I},"drop"},{"app",2,L,{L,I},"app"},{"pre",2,L,{L,I},"pre"},{"rep",2,L,{I,I},"rep"},
 {"lladd",2,L,{L,L},"lladd"},{"llsub",2,L,{L,L},"llsub"},{"llmul",2,L,{L,L},"llmul"},{"llmax",2,L,{L,L},"llmax"},{"llmin",2,L,{L,L},"llmin"},{"cat",2,L,{L,L},"cat"},{"gather",2,L,{L,L},"gather"},{"sortby",2,L,{L,L},"sortby"},
 {"mgt",2,M,{L,I},"mgt"},{"mlt",2,M,{L,I},"mlt"},{"meq",2,M,{L,I},"meq"},{"mmgt",2,M,{L,L},"mmgt"},{"mmeq",2,M,{L,L},"mmeq"},{"not",1,M,{M},"no"},{"and",2,M,{M,M},"both"},{"keep",2,L,{L,M},"keep"},{"which",1,L,{M},"which"},{"mcount",1,I,{M},"total"},{"tol",1,L,{M},"same"},
 {"where",3,L,{M,L,L},"where"},{"if",3,L,{I,L,L},"choose"},{"set",3,L,{L,I,I},"put"},{"ins",3,L,{L,I,I},"insert"},{"absd",2,L,{L,L},"absd"},{"zip",2,L,{L,L},"weave"},{"repeach",2,L,{L,L},"repeach"} };

static inline int num(Val *o, int64_t x) { if (x > LIM || x < -LIM) return 0; o->n = -1; o->v[0] = (int32_t)x; return 1; }
static int fdiv(int a, int b) { int q = a / b; return (a % b && ((a < 0) != (b < 0))) ? q - 1 : q; }
/* One building block on one example. 0 = no value. Positions count from 1. */
static int apply1(int op, const Val *a, const Val *b, const Val *c, Val *o) {
  int n = a->n, i, j, k = 0; int64_t s = 0; const int x = a->v[0], y = b ? b->v[0] : 0;
  switch (op) {
  case ADD: return num(o,(int64_t)x+y); case SUB: return num(o,(int64_t)x-y); case MUL: return num(o,(int64_t)x*y);
  case DIV: return y ? num(o,fdiv(x,y)) : 0; case MOD: return y ? num(o,x-(int64_t)fdiv(x,y)*y) : 0; case GT: return num(o,x>y); case EQ: return num(o,x==y);
  case LEN: return num(o,n); case SUM: case MCOUNT: for (i=0;i<n;i++) s+=a->v[i]; return num(o,s);
  case MAX: if(!n) return 0; j=a->v[0]; for(i=1;i<n;i++) if(a->v[i]>j) j=a->v[i]; return num(o,j);
  case MIN: if(!n) return 0; j=a->v[0]; for(i=1;i<n;i++) if(a->v[i]<j) j=a->v[i]; return num(o,j);
  case FIRST: return n ? num(o,a->v[0]) : 0; case LAST: return n ? num(o,a->v[n-1]) : 0; case AT: return (y>=1&&y<=n) ? num(o,a->v[y-1]) : 0;
  case COUNT: for(i=0;i<n;i++) k+=a->v[i]==y; return num(o,k);
  case REV: for(i=0;i<n;i++) o->v[i]=a->v[n-1-i]; o->n=n; return 1;
  case SORT: *o=*a; for(i=1;i<n;i++){ int t=o->v[i]; for(j=i;j&&o->v[j-1]>t;j--) o->v[j]=o->v[j-1]; o->v[j]=t; } return 1;
  case UNIQ: for(i=0;i<n;i++){ for(j=0;j<k&&o->v[j]!=a->v[i];j++); if(j==k) o->v[k++]=a->v[i]; } o->n=k; return 1;
  case TAIL: if(!n) return 0; for(i=1;i<n;i++) o->v[i-1]=a->v[i]; o->n=n-1; return 1; case INIT: if(!n) return 0; *o=*a; o->n=n-1; return 1;
  case INDEX: for(i=0;i<n;i++) o->v[i]=i+1; o->n=n; return 1;
  case CUMSUM: for(i=0;i<n;i++){ s+=a->v[i]; if(s>LIM||s<-LIM) return 0; o->v[i]=(int)s; } o->n=n; return 1;
  case CUMMAX: for(i=0;i<n;i++) o->v[i]=i&&o->v[i-1]>a->v[i]?o->v[i-1]:a->v[i]; o->n=n; return 1;
  case CUMMUL: s=1; for(i=0;i<n;i++){ s*=a->v[i]; if(s>LIM||s<-LIM) return 0; o->v[i]=(int)s; } o->n=n; return 1;
  case OCC: for(i=0;i<n;i++){ k=0; for(j=0;j<=i;j++) k+=a->v[j]==a->v[i]; o->v[i]=k; } o->n=n; return 1;           /* how often seen so far */
  case PREV: for(i=0;i<n;i++) o->v[i]=i?a->v[i-1]:0; o->n=n; return 1; case NEXT: for(i=0;i<n;i++) o->v[i]=i+1<n?a->v[i+1]:0; o->n=n; return 1;
  case RANGE: if(x<0||x>MAXL) return 0; for(i=0;i<x;i++) o->v[i]=i+1; o->n=x; return 1; case ONE: o->n=1; o->v[0]=x; return 1;
#define EACH(e) for(i=0;i<n;i++){ s=(e); if(s>LIM||s<-LIM) return 0; o->v[i]=(int)s; } o->n=n; return 1
  case LADD: EACH((int64_t)a->v[i]+y); case LSUB: EACH((int64_t)a->v[i]-y); case LRSUB: EACH((int64_t)y-a->v[i]); case LMUL: EACH((int64_t)a->v[i]*y);
  case LDIV: if(!y) return 0; EACH(fdiv(a->v[i],y)); case LMOD: if(!y) return 0; EACH(a->v[i]-(int64_t)fdiv(a->v[i],y)*y);
  case TAKE: if(y<0) return 0; *o=*a; o->n=y<n?y:n; return 1; case DROP: if(y<0) return 0; k=y<n?y:n; for(i=k;i<n;i++) o->v[i-k]=a->v[i]; o->n=n-k; return 1;
  case APP: if(n>=MAXL) return 0; *o=*a; o->v[n]=y; o->n=n+1; return 1; case PRE: if(n>=MAXL) return 0; o->v[0]=y; for(i=0;i<n;i++) o->v[i+1]=a->v[i]; o->n=n+1; return 1;
  case REP: if(y<0||y>MAXL) return 0; for(i=0;i<y;i++) o->v[i]=x; o->n=y; return 1;
  case LLADD: if(b->n!=n) return 0; EACH((int64_t)a->v[i]+b->v[i]); case LLSUB: if(b->n!=n) return 0; EACH((int64_t)a->v[i]-b->v[i]); case LLMUL: if(b->n!=n) return 0; EACH((int64_t)a->v[i]*b->v[i]);
  case LLMAX: if(b->n!=n) return 0; EACH(a->v[i]>b->v[i]?a->v[i]:b->v[i]); case LLMIN: if(b->n!=n) return 0; EACH(a->v[i]<b->v[i]?a->v[i]:b->v[i]); case ABSD: if(b->n!=n) return 0; EACH(abs(a->v[i]-b->v[i]));
  case CAT: if(n+b->n>MAXL) return 0; *o=*a; for(i=0;i<b->n;i++) o->v[n+i]=b->v[i]; o->n=n+b->n; return 1;
  case GATHER: for(i=0;i<b->n;i++) if(b->v[i]>=1&&b->v[i]<=n) o->v[k++]=a->v[b->v[i]-1]; o->n=k; return 1;                 /* positions outside are skipped */
  case SORTBY: { if(b->n!=n) return 0; int key[MAXL]; for(i=0;i<n;i++){ int t=a->v[i],q=b->v[i]; for(j=i;j&&key[j-1]>q;j--){ key[j]=key[j-1]; o->v[j]=o->v[j-1]; } key[j]=q; o->v[j]=t; } o->n=n; return 1; }
  case MGT: EACH(a->v[i]>y); case MLT: EACH(a->v[i]<y); case MEQ: EACH(a->v[i]==y); case MMGT: if(b->n!=n) return 0; EACH(a->v[i]>b->v[i]); case MMEQ: if(b->n!=n) return 0; EACH(a->v[i]==b->v[i]);
  case NOT: EACH(!a->v[i]); case AND: if(b->n!=n) return 0; EACH(a->v[i]&&b->v[i]); case TOL: *o=*a; return 1;
  case KEEP: if(b->n!=n) return 0; for(i=0;i<n;i++) if(b->v[i]) o->v[k++]=a->v[i]; o->n=k; return 1; case WHICH: for(i=0;i<n;i++) if(a->v[i]) o->v[k++]=i+1; o->n=k; return 1;
  case WHERE: if(b->n!=n||c->n!=n) return 0; EACH(a->v[i]?b->v[i]:c->v[i]); case IF: *o = x ? *b : *c; return 1;
  case SET: *o=*a; if(y>=1&&y<=n) o->v[y-1]=c->v[0]; return 1;                                                         /* a[y] = c; outside: unchanged */
  case INS: if(y<1||y>n+1||n>=MAXL) return 0; for(i=0;i<y-1;i++) o->v[i]=a->v[i]; o->v[y-1]=c->v[0]; for(i=y-1;i<n;i++) o->v[i+1]=a->v[i]; o->n=n+1; return 1;
  case ZIP: if(b->n!=n||2*n>MAXL) return 0; for(i=0;i<n;i++){ o->v[2*i]=a->v[i]; o->v[2*i+1]=b->v[i]; } o->n=2*n; return 1;
  case REPEACH: if(b->n!=n) return 0; for(i=0;i<n;i++) for(j=0;j<b->v[i];j++){ if(k>=MAXL) return 0; o->v[k++]=a->v[i]; } o->n=k; return 1;
  } return 0;
}

/* ---- programs in prefix form: tokens; op index, 1000+c number, 2000 = xs, 3000+i = i-th input of an own function, 4000+f = own function f ---- */
#define XS 2000
#define ARG 3000
#define OWN 4000
typedef struct { char name[24]; int nargs, out, in[3], ntok, tok[40], steps; } Own;
static Own own[MAXOWN]; static int nown;
static int run_own(int f, const Val **args, Val *out);
static int run_tok(const int **t, const Val **args, Val *out) {
  int k = *(*t)++;
  if (k >= OWN) { Val v[3]; const Val *p[3]; for (int i=0;i<own[k-OWN].nargs;i++){ if(!run_tok(t,args,&v[i])) return 0; p[i]=&v[i]; } return run_own(k-OWN,p,out); }
  if (k >= ARG) { *out = *args[k-ARG]; return 1; }
  if (k >= 1000) return num(out, k-1000);
  Val v[3]; for (int i=0;i<OPS[k].nargs;i++) if(!run_tok(t,args,&v[i])) return 0;
  return apply1(k,&v[0],OPS[k].nargs>1?&v[1]:0,OPS[k].nargs>2?&v[2]:0,out);
}
static int run_own(int f, const Val **args, Val *out) { const int *t = own[f].tok; return run_tok(&t,args,out); }

/* ---- engine ---- */
typedef struct { int price[NFEAT+1][NOPS], cprice[NFEAT+1][101], ownprice[NFEAT+1][MAXOWN], has[NFEAT+1], xsprice, back, split, votes, minecost, budget2, maxback; double extra; } Engine;
static Engine E;
static int opindex(const char *s) { for (int i=0;i<NOPS;i++) if(!strcmp(OPS[i].name,s)) return i; return -1; }
static int token(const char *s) { if(!strcmp(s,"xs")) return XS; if(s[0]=='$') return ARG+atoi(s+1); if(s[0]>='0'&&s[0]<='9') return 1000+atoi(s); for(int i=0;i<nown;i++) if(!strcmp(own[i].name,s)) return OWN+i; int o=opindex(s); if(o<0){ fprintf(stderr,"unknown word %s\n",s); exit(2);} return o; }
static void load_engine(const char *path) {
  FILE *f=fopen(path,"r"); char line[4096]; if(!f){ perror(path); exit(2);} memset(&E,0,sizeof E); E.xsprice=1; E.maxback=1; E.minecost=4;
  for(int g=0;g<=NFEAT;g++){ for(int i=0;i<NOPS;i++) E.price[g][i]=g?-1:3; for(int i=0;i<=100;i++) E.cprice[g][i]=g?-1:(i<=10?3:6); for(int i=0;i<MAXOWN;i++) E.ownprice[g][i]=g?-1:3; }
  while(fgets(line,sizeof line,f)) { char *w=strtok(line," \n"); if(!w||*w=='#') continue;
    if(!strcmp(w,"own")) { if(nown>=MAXOWN) continue; Own *o=&own[nown]; memset(o,0,sizeof *o); snprintf(o->name,sizeof o->name,"%s",strtok(0," \n")); char *ty=strtok(0," \n"); /* e.g. LI>L */
      for(;*ty!='>';ty++) o->in[o->nargs++] = *ty=='I'?I:*ty=='L'?L:M; ty++; o->out=*ty=='I'?I:*ty=='L'?L:M;
      for(char *t;(t=strtok(0," \n"))&&o->ntok<40;) { int k=token(t); o->tok[o->ntok++]=k; if(k<1000) o->steps++; else if(k>=OWN) o->steps+=own[k-OWN].steps; } nown++; }
    else if(!strcmp(w,"price")) { int g=atoi(strtok(0," \n")); char *n=strtok(0," \n"); int p=atoi(strtok(0," \n")), k=token(n); if(g<0||g>NFEAT||p<1) exit(2); if(g) E.has[g]=1; if(k>=OWN) E.ownprice[g][k-OWN]=p; else if(k==XS) E.xsprice=p; else if(k>=1000) E.cprice[g][k-1000<=100?k-1000:100]=p; else E.price[g][k]=p; }
    else { double v=atof(strtok(0," \n")); if(!strcmp(w,"back")) E.back=(int)v; else if(!strcmp(w,"split")) E.split=(int)v; else if(!strcmp(w,"votes")) E.votes=(int)v; else if(!strcmp(w,"extra")) E.extra=v; else if(!strcmp(w,"mine")) E.minecost=(int)v; else { fprintf(stderr,"unknown setting %s\n",w); exit(2);} } }
  fclose(f);
}

/* ---- one task ---- */
typedef struct { int32_t tok, a, b, c; int32_t cost; uint8_t type; uint64_t hash; int32_t off; } Node;       /* off: packed values */
static int ntrain, nask; static Val inp[MAXE], want[MAXE];
static Node *nodes; static int nnodes, capnodes; static int32_t *pack; static size_t npack, cappack;
static int32_t *table; static size_t tabsize; static int *bucket[NT][MAXC]; static int nb[NT][MAXC], cb[NT][MAXC]; static long steps, budget; static int feat;
static uint64_t mix(uint64_t h, uint64_t x) { h ^= x + 0x9e3779b97f4a7c15ULL + (h<<6) + (h>>2); h *= 0xff51afd7ed558ccdULL; return h ^ (h>>32); }
static uint64_t hval(const Val *v, int from, int to) { uint64_t h=1469598103934665603ULL; for(int e=from;e<to;e++){ h=mix(h,(uint64_t)(v[e].n+7)); int m=v[e].n<0?1:v[e].n; for(int i=0;i<m;i++) h=mix(h,(uint32_t)v[e].v[i]); } return h; }
static void unpack(int id, Val *v) { int32_t *p=pack+nodes[id].off; for(int e=0;e<ntrain;e++){ v[e].n=(int8_t)*p++; int m=v[e].n<0?1:v[e].n; memcpy(v[e].v,p,4*m); p+=m; } }
static int same(const Val *a, const Val *b) { return a->n==b->n && !memcmp(a->v,b->v,4*(a->n<0?1:a->n)); }

/* goals of the decomposition: "if some part equals this value, the task is solved by wrapping it" */
typedef struct { uint64_t hash; Val v[MAXE]; int parent, how, k, used; } Goal;          /* how: building block that turns the part into the parent */
#define MAXG 400
static Goal goals[MAXG]; static int ngoals;
typedef struct { int kind, a, b, c; } Fit; static Fit fits[64]; static int nfits;        /* kind 0: node a through goal b; kind 1: if a then b else c */
static int ncmask;
static void add_goal(int parent, int how, int k, Val *v) {
  if(ngoals>=MAXG) return; uint64_t h=hval(v,0,ntrain); for(int i=0;i<ngoals;i++) if(goals[i].hash==h) return;
  Goal *g=&goals[ngoals++]; g->hash=h; memcpy(g->v,v,sizeof(Val)*ntrain); g->parent=parent; g->how=how; g->k=k; g->used=0; steps++;
}
static void make_goals(void) {
  ngoals=0; add_goal(-1,-1,0,want); int from=0;
  for(int d=0; d<E.back; d++) { int to=ngoals; for(int g=from; g<to; g++) { Val v[MAXE], *w=goals[g].v; int e, ok;
      if(w[0].n<0||(goals[g].parent>=0&&goals[g].how==KEEP)) continue;                         /* numbers and yes/no lists are not taken apart further */
      if(goals[g].how!=REV){ for(e=0;e<ntrain;e++) if(!apply1(REV,&w[e],0,0,&v[e])) break; if(e==ntrain) add_goal(g,REV,0,v); }
      /* first or last item split off; the item must be the same number everywhere, or an easy number of the input */
      for(int side=0; side<2; side++) for(int k=0;k<5;k++) { ok=1; int c0=0; for(e=0;e<ntrain&&ok;e++) { int n=w[e].n; if(n<1){ ok=0; break; } int item=side?w[e].v[n-1]:w[e].v[0]; int m=inp[e].n; int ref;
              if(k==0){ if(!e) c0=item; ref=c0; } else { if(!m){ ok=0; break; } Val q; if(!apply1(k==1?FIRST:k==2?LAST:k==3?MAX:MIN,&inp[e],0,0,&q)){ ok=0; break; } ref=q.v[0]; }
              if(item!=ref) ok=0; else apply1(side?INIT:TAIL,&w[e],0,0,&v[e]); }
          if(ok&&(k||(c0>=0&&c0<=99))) add_goal(g,side?APP:PRE,k?-k:c0,v); }
      /* the same number added to, or multiplied with, every item */
      { int c0=0,seen=0; ok=1; for(e=0;e<ntrain&&ok;e++) for(int i=0;i<w[e].n;i++){ if(!seen||w[e].v[i]<c0) c0=w[e].v[i]; seen=1; } if(ok&&seen&&c0>0){ for(e=0;e<ntrain;e++){ v[e]=w[e]; for(int i=0;i<w[e].n;i++) v[e].v[i]-=c0; } add_goal(g,LADD,c0,v); } }
      for(int c0=2;c0<=10;c0++){ ok=1; int any=0; for(e=0;e<ntrain&&ok;e++) for(int i=0;i<w[e].n;i++){ if(w[e].v[i]%c0) ok=0; any|=w[e].v[i]!=0; } if(ok&&any){ for(e=0;e<ntrain;e++){ v[e]=w[e]; for(int i=0;i<w[e].n;i++) v[e].v[i]/=c0; } add_goal(g,LMUL,c0,v); } }
      /* output = input followed by something, or something followed by the input */
      for(int side=0;side<2;side++){ ok=1; for(e=0;e<ntrain&&ok;e++){ int m=inp[e].n,n=w[e].n; if(n<m){ ok=0; break; } int o=side?n-m:0; for(int i=0;i<m;i++) if(w[e].v[o+i]!=inp[e].v[i]) ok=0; if(ok){ v[e].n=n-m; for(int i=0;i<n-m;i++) v[e].v[i]=w[e].v[(side?0:m)+i]; } } if(ok) add_goal(g,CAT,side,v); }
      /* single item: the number itself (type number) */
      ok=1; for(e=0;e<ntrain&&ok;e++) if(w[e].n!=1) ok=0; else { v[e].n=-1; v[e].v[0]=w[e].v[0]; } if(ok) add_goal(g,ONE,0,v);
      /* output is a selection of the input: the yes/no list, if it is the only possible one */
      ok=1; for(e=0;e<ntrain&&ok;e++){ int m=inp[e].n,n=w[e].n,j=0,left[MAXL]; if(n>m){ ok=0; break; } v[e].n=m; for(int i=0;i<m;i++){ v[e].v[i]=0; if(j<n&&inp[e].v[i]==w[e].v[j]){ v[e].v[i]=1; left[j++]=i; } } if(j<n){ ok=0; break; } j=n-1; for(int i=m-1;i>=0&&j>=0;i--) if(inp[e].v[i]==w[e].v[j]){ if(left[j]!=i) ok=0; j--; } }
      if(ok) add_goal(g,KEEP,0,v);
    } from=to; }
}
static void check_node(int id, const Val *v) {
  if(nfits>=64) return; int t=nodes[id].type;
  for(int g=0;g<ngoals;g++) if(goals[g].hash==nodes[id].hash && !goals[g].used) { int need=goals[g].v[0].n<0?I:(goals[g].parent>=0&&goals[g].how==KEEP)?M:L; if(t!=need) continue; int e=0; while(e<ntrain&&same(&goals[g].v[e],&v[e])) e++; if(e==ntrain){ goals[g].used=1; fits[nfits++]=(Fit){0,id,g,0}; if(nfits>=64) return; } }
  if(E.split) { /* divide the examples: one program for some, another for the rest, and a number that tells them apart */
    uint32_t full=(1u<<ntrain)-1, m=0; if(t==L){ for(int e=0;e<ntrain;e++) if(same(&v[e],&want[e])) m|=1u<<e; }
    else if(t==I){ for(int e=0;e<ntrain;e++) if(v[e].v[0]) m|=1u<<e; }
    if((t==L&&__builtin_popcount(m)>=2&&m!=full)||(t==I&&m&&m!=full)) { steps++;
      static int seenm[2][512]; static uint32_t mk[2][512]; static int nm[2]; int q=t==L?0:1; if(!ncmask){ nm[0]=nm[1]=0; ncmask=1; }
      for(int i=0;i<nm[q];i++) if(mk[q][i]==m) return; if(nm[q]>=512) return; mk[q][nm[q]]=m; seenm[q][nm[q]++]=id;
      if(q==0){ for(int j=0;j<nm[0]-1;j++) if((mk[0][j]|m)==full) for(int k=0;k<nm[1];k++){ uint32_t c=mk[1][k]; int A,B; if((c&~m)==0&&((full&~c)&~mk[0][j])==0){A=id;B=seenm[0][j];} else if((c&~mk[0][j])==0&&((full&~c)&~m)==0){A=seenm[0][j];B=id;} else continue; if(nfits<64) fits[nfits++]=(Fit){1,seenm[1][k],A,B}; return; } }
      else for(int i=0;i<nm[0];i++) if((m&~mk[0][i])==0) for(int j=0;j<nm[0];j++) if(((full&~m)&~mk[0][j])==0){ if(nfits<64) fits[nfits++]=(Fit){1,id,seenm[0][i],seenm[0][j]}; return; }
    } }
}
static int add_node(int tok, int a, int b, int c, int cost, int type, Val *v) {
  uint64_t h=hval(v,0,ntrain); size_t s=mix(h,type)&(tabsize-1); while(table[s]>=0){ Node *q=&nodes[table[s]]; if(q->hash==h&&q->type==type) return -1; s=(s+1)&(tabsize-1); }
  if(nnodes>=capnodes||npack+(size_t)ntrain*(MAXL+1)>cappack||cost>=MAXC) return -1;
  int id=nnodes++; table[s]=id; Node *q=&nodes[id]; *q=(Node){tok,a,b,c,cost,(uint8_t)type,h,(int32_t)npack};
  for(int e=0;e<ntrain;e++){ pack[npack++]=v[e].n; int m=v[e].n<0?1:v[e].n; memcpy(pack+npack,v[e].v,4*m); npack+=m; }
  if(nb[type][cost]==cb[type][cost]){ cb[type][cost]=cb[type][cost]?2*cb[type][cost]:64; bucket[type][cost]=realloc(bucket[type][cost],sizeof(int)*cb[type][cost]); } bucket[type][cost][nb[type][cost]++]=id; check_node(id,v); return id;
}
/* features of a task, seen in its examples only */
static int feature(void) {
  int same_len=1, shorter=1, longer=1, single=1, inside=1, fixed=1;
  for(int e=0;e<ntrain;e++){ int n=inp[e].n,m=want[e].n; same_len&=n==m; shorter&=m<=n; longer&=m>=n; single&=m==1; fixed&=same(&want[e],&want[0]); for(int i=0;i<m;i++){ int j=0; while(j<n&&inp[e].v[j]!=want[e].v[i]) j++; if(j==n) inside=0; } }
  if(fixed) return 1; if(single) return inside?2:3; if(same_len) return inside?4:5; if(shorter) return inside?6:7; return longer?8:7;
}
static int pr(int k) { int *g, *l; if(k>=OWN){ g=&E.ownprice[0][k-OWN]; l=&E.ownprice[feat][k-OWN]; } else if(k==XS) return E.xsprice; else if(k>=1000){ int c=k-1000<=100?k-1000:100; g=&E.cprice[0][c]; l=&E.cprice[feat][c]; } else { g=&E.price[0][k]; l=&E.price[feat][k]; } return (E.has[feat]&&*l>0)?*l:*g; }
static int stop(long limit) { return steps>=limit||nnodes>=capnodes||nfits>=(E.votes>1?E.votes:1); }
static void search(void) {
  Val v[MAXE]; steps=0; nnodes=0; npack=0; nfits=0; ncmask=0; memset(table,-1,tabsize*sizeof *table); for(int t=0;t<NT;t++) for(int c=0;c<MAXC;c++) nb[t][c]=0;
  feat=feature(); make_goals(); long limit=budget; int isconst[101]; for(int c=0;c<=100;c++) isconst[c]=pr(1000+c);
  if(E.minecost) for(int c=0;c<=99;c++){ int all=1; for(int e=0;e<ntrain&&all;e++){ int hit=0; for(int i=0;i<want[e].n;i++) hit|=want[e].v[i]==c; if(!hit) all=0; } if(all&&E.minecost<isconst[c]) isconst[c]=E.minecost; }        /* numbers that stand in every answer */
  int kinds[NOPS+MAXOWN], nk=0; for(int i=0;i<NOPS;i++) kinds[nk++]=i; for(int i=0;i<nown;i++) kinds[nk++]=OWN+i;
  for(int cost=1; cost<MAXC && !stop(limit); cost++) {
    if(cost==E.xsprice) { for(int e=0;e<ntrain;e++) v[e]=inp[e]; steps++; add_node(XS,-1,-1,-1,cost,L,v); }
    for(int c=0;c<=99;c++) if(isconst[c]==cost){ for(int e=0;e<ntrain;e++) num(&v[e],c); steps++; add_node(1000+c,-1,-1,-1,cost,I,v); }
    for(int q=0;q<nk&&!stop(limit);q++){ int k=kinds[q], p=pr(k), na=k>=OWN?own[k-OWN].nargs:OPS[k].nargs, out=k>=OWN?own[k-OWN].out:OPS[k].out, st=k>=OWN?own[k-OWN].steps:1; const int *in=k>=OWN?own[k-OWN].in:OPS[k].in; int rest=cost-p; if(rest<na) continue;
      for(int c1=1;c1<=rest-(na-1);c1++){ int hi2=na>1?rest-c1-(na-2):0; for(int c2=na>1?(na==2?rest-c1:1):0;c2<=hi2;c2++){ int c3=na>2?rest-c1-c2:0; if(na==1&&c1!=rest) continue;
          int n1=nb[in[0]][c1], n2=na>1?nb[in[1]][c2]:1, n3=na>2?nb[in[2]][c3]:1;
          for(int x=0;x<n1&&!stop(limit);x++){ if(!n2||!n3) break; int A=bucket[in[0]][c1][x]; Val va[MAXE]; unpack(A,va);
            for(int y=0;y<n2&&!stop(limit);y++){ int B=na>1?bucket[in[1]][c2][y]:-1; if(na==2&&in[0]==in[1]&&(k==ADD||k==MUL||k==EQ||k==LLADD||k==LLMUL||k==LLMAX||k==LLMIN||k==MMEQ||k==AND||k==ABSD)&&B<A) continue; Val vb[MAXE]; if(na>1) unpack(B,vb);
              for(int z=0;z<n3&&!stop(limit);z++){ int C=na>2?bucket[in[2]][c3][z]:-1; Val vc[MAXE]; if(na>2) unpack(C,vc); steps+=st; int e;
                for(e=0;e<ntrain;e++){ if(k<OWN){ if(!apply1(k,&va[e],na>1?&vb[e]:0,na>2?&vc[e]:0,&v[e])) break; } else { const Val *ar[3]={&va[e],&vb[e],&vc[e]}; if(!run_own(k-OWN,ar,&v[e])) break; } }
                if(e==ntrain){ int before=nfits; add_node(k,A,B,C,cost,out,v); if(nfits>before&&before==0&&E.votes>1){ long more=steps+(long)(E.extra*steps)+2000; if(more<limit) limit=more; } } } } } } } }
  }
}
static int emit_node(int id, char *o, int cap) { Node *q=&nodes[id]; int n=0; if(q->tok==XS) return snprintf(o,cap,"xs "); if(q->tok>=1000&&q->tok<XS) return snprintf(o,cap,"%d ",q->tok-1000); n+=snprintf(o,cap,"%s ",q->tok>=OWN?own[q->tok-OWN].name:OPS[q->tok].name); if(q->a>=0) n+=emit_node(q->a,o+n,cap-n); if(q->b>=0) n+=emit_node(q->b,o+n,cap-n); if(q->c>=0) n+=emit_node(q->c,o+n,cap-n); return n; }
static const char *EASY[5]={"","first","last","max","min"};
static int emit_goal(int g, int node, char *o, int cap) { /* wraps the part: outermost block is the one nearest the task's own answer */
  int n=0; char suffix[512]=""; int chain[16],m=0; for(int x=g;goals[x].parent>=0;x=goals[x].parent) chain[m++]=x; for(int i=m-1;i>=0;i--){ Goal *q=&goals[chain[i]]; char s[64]="";
    if(q->how==CAT) { if(q->k==0) n+=snprintf(o+n,cap-n,"cat xs "); else { n+=snprintf(o+n,cap-n,"cat "); snprintf(s,sizeof s,"xs "); } }
    else if(q->how==KEEP) n+=snprintf(o+n,cap-n,"keep xs "); else { n+=snprintf(o+n,cap-n,"%s ",OPS[q->how].name); if(q->how==PRE||q->how==APP||q->how==LADD||q->how==LMUL){ if(q->k<0) snprintf(s,sizeof s,"%s xs ",EASY[-q->k]); else snprintf(s,sizeof s,"%d ",q->k); } }
    char t[512]; snprintf(t,sizeof t,"%s%s",s,suffix); strcpy(suffix,t); }
  n+=emit_node(node,o+n,cap-n); n+=snprintf(o+n,cap-n,"%s",suffix); return n; }
static int parse(char *s, int *tok, int cap) { int n=0; char b[4096]; snprintf(b,sizeof b,"%s",s); for(char *t=strtok(b," ");t&&n<cap;t=strtok(0," ")) tok[n++]=token(t); return n; }
static int run_prog(const int *tok, const Val *x, Val *out) { /* xs is written as input 0 */ int t2[256]; int n=0; for(;tok[n]!=-1&&n<255;n++) t2[n]=tok[n]==XS?ARG:tok[n]; const Val *a[1]={x}; const int *p=t2; return run_tok(&p,a,out); }
static int read_list(char **s, Val *v) { v->n=0; char *p=strchr(*s,'['); if(!p) return 0; p++; while(*p&&*p!=']'){ if((*p>='0'&&*p<='9')||*p=='-'){ long x=strtol(p,&p,10); if(v->n>=MAXL) return 0; v->v[v->n++]=(int)x; } else p++; } *s=p+(*p!=0); return 1; }
int main(int argc, char **argv) {
  if(argc<3){ fprintf(stderr,"writer ENGINE TASKS [BUDGET]\n"); return 2; } load_engine(argv[1]); budget=argc>3?atol(argv[3]):200000;
  capnodes=(int)(budget<3000000?budget+1000:3000000); cappack=(size_t)capnodes*70; tabsize=1; while(tabsize<(size_t)capnodes*2) tabsize*=2; nodes=malloc(sizeof(Node)*capnodes); pack=malloc(4*cappack); table=malloc(sizeof(int32_t)*tabsize); if(!nodes||!pack||!table) return 3;
  /* task line:  ID | [in] [out] ; ... | [ask] ; ... */
  FILE *f=fopen(argv[2],"r"); static char line[1<<16]; if(!f){ perror(argv[2]); return 2; }
  while(fgets(line,sizeof line,f)) { char *b=strchr(line,'|'); if(!b) continue; *b++=0; char *c=strchr(b,'|'); if(!c) continue; *c++=0; char id[64]; if(sscanf(line,"%63s",id)!=1) continue; ntrain=nask=0; int bad=0;
    while(strchr(b,'[')&&ntrain<24){ if(!read_list(&b,&inp[ntrain])||!read_list(&b,&want[ntrain])){ bad=1; break; } ntrain++; } static Val ask[MAXE*4]; while(strchr(c,'[')&&nask<MAXE*4){ if(!read_list(&c,&ask[nask])){ bad=1; break; } nask++; }
    if(bad||!ntrain){ printf("%s\t0\t0\t-\t-\n",id); continue; } search(); int best=-1; static char src[64][2048]; static int toks[64][257];
    for(int i=0;i<nfits;i++){ if(fits[i].kind==0) emit_goal(fits[i].b,fits[i].a,src[i],2048); else { int n=snprintf(src[i],2048,"if "); n+=emit_node(fits[i].a,src[i]+n,2048-n); n+=emit_node(fits[i].b,src[i]+n,2048-n); emit_node(fits[i].c,src[i]+n,2048-n); } int n=parse(src[i],toks[i],256); toks[i][n]=-1; }
    if(nfits==1) best=0; else if(nfits>1) { /* own tests: variants of the inputs, made without knowing the answers; the program most others agree with wins, earlier ones break ties */
      static Val out[64][64]; static int ok[64][64]; int nv=0; uint64_t r=88172645463325252ULL; Val tests[64]; for(int e=0;e<ntrain&&nv<40;e++) for(int j=0;j<4&&nv<40;j++){ Val x=inp[e]; for(int s=0;s<2;s++){ r^=r<<13; r^=r>>7; r^=r<<17; int w=(int)(r%4), at=x.n?(int)((r>>8)%x.n):0; if(w==0&&x.n>1){ for(int i=at;i<x.n-1;i++) x.v[i]=x.v[i+1]; x.n--; } else if(w==1&&x.n) x.v[at]=(int)((r>>20)%100); else if(w==2&&x.n) x.v[at]=x.v[(r>>30)%x.n]; else if(x.n<10){ x.v[(int)x.n]=(int)((r>>20)%10); x.n++; } } tests[nv++]=x; }
      double top=-1; for(int i=0;i<nfits;i++) for(int t=0;t<nv;t++){ ok[i][t]=run_prog(toks[i],&tests[t],&out[i][t]); steps++; }
      for(int i=0;i<nfits;i++){ double s=0; for(int t=0;t<nv;t++) for(int j=0;j<nfits;j++) if(j!=i&&ok[i][t]&&ok[j][t]&&same(&out[i][t],&out[j][t])) s+=1.0/(1+j); for(int t=0;t<nv;t++) if(ok[i][t]) s+=2.0/(1+i); if(s>top+1e-9){ top=s; best=i; } } }
    printf("%s\t%d\t%ld\t%s\t",id,nfits,steps,best<0?"-":src[best]); if(best>=0) for(int q=0;q<nask;q++){ Val o; if(!run_prog(toks[best],&ask[q],&o)||o.n<0) printf("!"); else { printf("["); for(int i=0;i<o.n;i++) printf(i?",%d":"%d",o.v[i]); printf("]"); } if(q+1<nask) printf(";"); } printf("\n"); fflush(stdout); }
  return 0;
}
