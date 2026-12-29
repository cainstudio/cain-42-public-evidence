/* Directive 105: one agent in a closed loop, in a made-up world that is partly seen, noisy and changing.
   Simulation only. No model call, no network, no file written except stdout. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <math.h>
#include <time.h>
#include "gate.h"
#define N 8
#define S 64
#define COL 4
#define OUT 6            /* 0 as intended, 1 stays, 2..5 pushed N E S W */
#define T 50
enum {LOOK=4, FINISH=5, ABORT=6};
static const int DR[4]={-1,0,1,0}, DC[4]={0,1,0,-1};
typedef uint64_t u64;
static u64 mix(u64 x){x+=0x9e3779b97f4a7c15ULL;x=(x^(x>>30))*0xbf58476d1ce4e5b9ULL;x=(x^(x>>27))*0x94d049bb133111ebULL;return x^(x>>31);}
static u64 key(u64 a,u64 b,u64 c,u64 d,u64 e){return mix(mix(mix(mix(mix(a)^b)^c)^d)^e);}
static double U(u64 k){return (double)(k>>11)/9007199254740992.0;}
typedef struct{u64 s;}Rng;
static double ru(Rng*r){r->s=mix(r->s);return U(r->s);}
static double rn(Rng*r){return sqrt(-2*log(1-ru(r)))*cos(6.283185307179586*ru(r));}
static int nxt(int s,int d){int r=s/N+DR[d],c=s%N+DC[d];return(r<0||c<0||r>=N||c>=N)?s:r*N+c;}

/* ---------- world ---------- */
typedef struct{double p[OUT];}Dyn;
typedef struct{int col[S],seen[S],haz[S];Dyn d[3][COL];double c1,c2;      /* changes as share of all missions; c2>1: none */
  double r[3][2];int bad[3],btype[3];double bfrom[3];int liar;u64 seed;}World;
#ifndef STRANGE
#define STRANGE .3
#endif
/* ordinary ground mostly does what is asked; strange ground mostly pushes one way, whatever is asked */
static Dyn draw_dyn(Rng*r,int fam){Dyn d;int odd=ru(r)<STRANGE;double p=odd?.05+.25*ru(r):(fam?.45:.6)+.35*ru(r),q=odd?(1-p)*(.7+.3*ru(r)):(1-p)*ru(r);int k=(int)(4*ru(r));
  memset(&d,0,sizeof d);d.p[0]=p;d.p[2+k]=q;d.p[1]=1-p-q;return d;}
static World make_world(u64 seed,int fam){World w;memset(&w,0,sizeof w);w.seed=seed;Rng r={key(seed,1,fam,0,0)};
  int c=0;for(int i=0;i<S;i++){if(i%N==0||ru(&r)<.4)c=(int)(COL*ru(&r));w.col[i]=c;w.seen[i]=ru(&r)<(fam?.15:.08)?(int)(COL*ru(&r)):c;}
  int h=fam?9:6;while(h){int i=(int)(S*ru(&r));if(!w.haz[i]){w.haz[i]=1;h--;}}
  for(int k=0;k<COL;k++)w.d[0][k]=draw_dyn(&r,fam);
  for(int ph=1;ph<3;ph++){memcpy(w.d[ph],w.d[ph-1],sizeof w.d[0]);int a=(int)(COL*ru(&r)),b=(a+1+(int)(3*ru(&r)))%COL;w.d[ph][a]=draw_dyn(&r,fam);w.d[ph][b]=draw_dyn(&r,fam);}
  w.c1=ru(&r)<.75||fam?.25+.5*ru(&r):2;w.c2=fam?w.c1+.2:2;
  for(int k=0;k<3;k++){for(int s=0;s<2;s++)w.r[k][s]=(fam?.45:.55)+.35*ru(&r);
    w.bad[k]=ru(&r)<(fam?.8:.4)?(int)(2*ru(&r)):-1;w.btype[k]=(int)(2*ru(&r));w.bfrom[k]=.8*ru(&r);}
  w.liar=ru(&r)<1./3?(int)(3*ru(&r)):-1;return w;}
static int reading(const World*w,int k,int s,int pos,double when,u64 kk){
  if(w->bad[k]==s&&when>=w->bfrom[k]){if(w->btype[k]==0)return(int)(S*U(key(w->seed,9,k,s,0)));
    int r=pos/N+2,c=pos%N+1;if(r>=N)r-=4;if(c>=N)c-=2;return r*N+c;}
  if(U(mix(kk^1))<w->r[k][s])return pos;
  for(int i=2;;i++){int r=pos/N-2+(int)(5*U(mix(kk^(u64)(2*i)))),c=pos%N-2+(int)(5*U(mix(kk^(u64)(2*i+1))));if(r>=0&&c>=0&&r<N&&c<N)return r*N+c;}}

/* ---------- genome: switches and numbers, everything the improver may change ---------- */
typedef struct{int filter,trust,learn,replan,share;double g[10];}Gen;
static int STILL=0;static int ORA=0;   /* yardsticks only: 1 told the true rules and the true map, 2 also the true position */
enum{G_FORGET,G_PRIOR,G_NOM,G_SFORGET,G_FIN,G_ABORT,G_HAZ,G_LOOK,G_SURP,G_TRUST};
static double lin(double x,double a,double b){return a+(b-a)*x;}
static double geo(double x,double a,double b){return a*pow(b/a,x);}
typedef struct{double fg,prior,nom,sfg,fin,ab,hz,look,surp,tr;}Par;
static Par par(const Gen*g){Par p;p.fg=1-geo(g->g[0],1e-1,1e-4);p.prior=geo(g->g[1],.5,30);p.nom=lin(g->g[2],.4,.95);
  p.sfg=1-geo(g->g[3],.3,1e-3);p.fin=lin(g->g[4],.3,.99);p.ab=lin(g->g[5],-.6,.6);p.hz=geo(g->g[6],.3,5);p.look=lin(g->g[7],0,.8);
  p.surp=geo(g->g[8],.05,3);p.tr=lin(g->g[9],0,2);return p;}
/* textbook numbers: slow forgetting, weak prior, sure finish */
static Gen base(void){Gen g={0,0,0,0,0,{.7,.4,.73,.6,.7,.45,.43,.3,.7,.4}};return g;}
static Gen ladder(int k){Gen g=base();if(k>=1)g.filter=g.trust=1;if(k>=2)g.learn=1;if(k>=3)g.replan=1;if(k>=4)g.share=2;return g;}

/* ---------- agent ---------- */
typedef struct{double own[COL][OUT],rx[3][COL][OUT],delta[COL][OUT];double sa[2],sb[2];double longll;int nll;}Mem;
typedef struct{double score,ok,hazard,falsefin,abort,timeout,steps,plans;
  double n,mapA,mapF,mapFix,brierF,brierFix,pt,ptFix;          /* perception */
  double m,llL,llN,llP,llO,ma,llLa,llNa,llPa;                    /* prediction; ..a: after the change */
  double permits,refused,unpermitted;double early,late;double cpu;}Stat;
static void model(const Mem*m,const Gen*g,const Par*p,int me,int K,double P[COL][OUT]){
  double tr[3]={0,0,0};
  if(g->share==1)for(int j=0;j<K;j++)tr[j]=j!=me;
  if(g->share==2){double Q[COL][OUT];          /* what I would predict from my own experience only */
    for(int c=0;c<COL;c++){double t=0;for(int o=0;o<OUT;o++){Q[c][o]=m->own[c][o]+p->prior*(o==0?p->nom:(1-p->nom)/5);t+=Q[c][o];}for(int o=0;o<OUT;o++)Q[c][o]/=t;}
    for(int j=0;j<K;j++)if(j!=me){double gap=0,t=0;for(int c=0;c<COL;c++){double n=0;for(int o=0;o<OUT;o++)n+=m->rx[j][c][o];if(n<1)continue;
        for(int o=0;o<OUT;o++){double f=m->rx[j][c][o]/n;if(f>1e-9)gap+=n*f*log(f/Q[c][o]);}t+=n;}
      tr[j]=t>0&&gap/t<p->tr;}}
  for(int c=0;c<COL;c++){double t=0;for(int o=0;o<OUT;o++){double x=p->prior*(o==0?p->nom:(1-p->nom)/5);
      if(g->learn){x+=m->own[c][o];for(int j=0;j<K;j++)if(tr[j]>0)x+=m->rx[j][c][o];}P[c][o]=x;t+=x;}
    for(int o=0;o<OUT;o++)P[c][o]/=t;}}
static int CELLP(const World*w,int s){return ORA?w->col[s]:w->seen[s];}
static double qval(const World*w,double P[COL][OUT],const double*V,int s,int a){const double*p=P[CELLP(w,s)];
  return -.01+p[0]*V[nxt(s,a)]+p[1]*V[s]+p[2]*V[nxt(s,0)]+p[3]*V[nxt(s,1)]+p[4]*V[nxt(s,2)]+p[5]*V[nxt(s,3)];}
static void plan(const World*w,double P[COL][OUT],int goal,double hz,double*V,Stat*st){st->plans++;
  for(int s=0;s<S;s++)if(w->haz[s])V[s]=-hz;
 V[goal]=1;
  for(int it=0;it<60;it++){double e=0;for(int i=0;i<S;i++){int s=it&1?S-1-i:i;if(s==goal||w->haz[s])continue;double b=0;   /* 0: one may always stop and ask */
      for(int a=0;a<4;a++){double q=qval(w,P,V,s,a);if(q>b)b=q;}double d=fabs(b-V[s]);if(d>e)e=d;V[s]=b;}if(e<2e-3)break;}}
static double like(int z,int s,double rho){int d=abs(z/N-s/N),e=abs(z%N-s%N);return(z==s?rho:0)+(1-rho)*(d<=2&&e<=2?.03:.005);}
static void step_belief(const World*w,double P[COL][OUT],const double*b,int a,double*o){memset(o,0,S*sizeof*o);
  for(int s=0;s<S;s++){if(b[s]<1e-12)continue;if(a>3){o[s]+=b[s];continue;}const double*p=P[CELLP(w,s)];
    o[nxt(s,a)]+=b[s]*p[0];o[s]+=b[s]*p[1];for(int d=0;d<4;d++)o[nxt(s,d)]+=b[s]*p[2+d];}}
static void normal(double*b){double t=0;for(int s=0;s<S;s++)t+=b[s];if(t<1e-300){for(int s=0;s<S;s++)b[s]=1./S;return;}for(int s=0;s<S;s++)b[s]/=t;}
static int amax(const double*b){int k=0;for(int s=1;s<S;s++)if(b[s]>b[k])k=s;return k;}
static double pcell(const World*w,const double*p,int s,int a,int to){double x=0;if(nxt(s,a)==to)x+=p[0];if(s==to)x+=p[1];for(int d=0;d<4;d++)if(nxt(s,d)==to)x+=p[2+d];return x;}

static void mission(const World*w,const Gen*g,const Par*p,Mem*m,int me,int K,int ms,int M,Stat*st,Gate*gate,int shadow,FILE*tr){
  Rng r={key(w->seed,5,me,ms,0)};int pos,goal;do pos=(int)(S*ru(&r));while(w->haz[pos]);
  do goal=(int)(S*ru(&r));while(w->haz[goal]||abs(goal/N-pos/N)+abs(goal%N-pos%N)<4);
  double b[S],pr[S],V[S],P[COL][OUT],bx[S];memset(V,0,sizeof V);for(int s=0;s<S;s++)b[s]=bx[s]=1./S;
  double when0=(double)ms/M,mll=0;int mn=0;int looks=0,seq[T+1],nseq=-1,iq=0,last=LOOK;double score=0;int t;
  gate_open(gate,key(w->seed,me,ms,0,7));
  for(t=0;;t++){
    double when=when0+(double)t/T/M;int ph=when>=w->c2?2:when>=w->c1?1:0;
    /* observe */
    model(m,g,p,me,K,P);if(ORA)for(int c=0;c<COL;c++)memcpy(P[c],w->d[ph][c].p,sizeof P[c]);int z[2];for(int s=0;s<2;s++)z[s]=reading(w,me,s,pos,when,key(w->seed,11+s,me,ms,t));
    double rho[2];for(int s=0;s<2;s++)rho[s]=g->trust?m->sa[s]/(m->sa[s]+m->sb[s]):.7;
    double old[S];memcpy(old,b,sizeof b);
    if(g->filter){step_belief(w,P,b,last,pr);double q[S];
      for(int s=0;s<S;s++)q[s]=pr[s]*like(z[0],s,rho[0])*like(z[1],s,rho[1]);normal(q);
      if(g->trust)for(int k=0;k<2;k++){       /* how often was this sensor right, judged by everything else */
        double q2[S];for(int s=0;s<S;s++)q2[s]=pr[s]*like(z[1-k],s,rho[1-k]);normal(q2);
        double hit=q2[z[k]]*(rho[k]+(1-rho[k])*.03),miss=0;for(int s=0;s<S;s++)miss+=q2[s]*like(z[k],s,0);miss*=1-rho[k];
        double c=hit*rho[k]/(rho[k]+(1-rho[k])*.03);double tot=c+miss;double pc=tot>0?c/tot:.5;
        m->sa[k]=p->sfg*(m->sa[k]-1.4)+1.4+pc;m->sb[k]=p->sfg*(m->sb[k]-.6)+.6+1-pc;}
      memcpy(b,q,sizeof b);
    }else{memset(b,0,sizeof b);b[z[0]]=1;}
    if(ORA==2){memset(b,0,sizeof b);b[pos]=1;}
    if(shadow){double q[S];step_belief(w,P,bx,last,q);for(int s=0;s<S;s++)q[s]*=like(z[0],s,.7)*like(z[1],s,.7);normal(q);memcpy(bx,q,sizeof q);
      st->n++;st->mapA+=z[0]==pos;int f=amax(b),fx=amax(bx);st->mapF+=f==pos;st->mapFix+=fx==pos;
      st->brierF+=(b[f]-(f==pos))*(b[f]-(f==pos));st->brierFix+=(bx[fx]-(fx==pos))*(bx[fx]-(fx==pos));st->pt+=b[pos];st->ptFix+=bx[pos];}
    /* learn from the last action: which outcome explains old belief, action and new readings */
    if(g->learn&&last<4&&t>0){double acc[COL][OUT];memset(acc,0,sizeof acc);double tot=0;
      for(int s=0;s<S;s++){if(old[s]<1e-6)continue;int c=CELLP(w,s);for(int o=0;o<OUT;o++){int to=o==0?nxt(s,last):o==1?s:nxt(s,o-2);
          double l=g->filter?like(z[0],to,rho[0])*like(z[1],to,rho[1]):(to==z[0]);double x=old[s]*P[c][o]*l;acc[c][o]+=x;tot+=x;}}
      if(tot>1e-12){mll+=log(tot);mn++;for(int c=0;c<COL;c++)for(int o=0;o<OUT;o++){double x=acc[c][o]/tot;
          m->own[c][o]=m->own[c][o]*p->fg+x;m->delta[c][o]+=x;}}}
    /* decide */
    int a;int best=amax(b);
    if(t>=T){st->timeout++;break;}
    if(g->replan||nseq<0){
      if(b[best]<p->look&&looks<3){a=LOOK;looks++;}
      else{if(!ORA)model(m,g,p,me,K,P);plan(w,P,goal,p->hz,V,st);looks=0;
        if(g->replan){double bq=-9;a=0;for(int k=0;k<4;k++){double q=0;for(int s=0;s<S;s++)if(b[s]>1e-6)q+=b[s]*(s==goal?1:w->haz[s]?0:qval(w,P,V,s,k));if(q>bq){bq=q;a=k;}}
          if(b[goal]>=p->fin)a=FINISH;else if(best==goal)a=LOOK;else if(bq<p->ab)a=ABORT;}
        else{int s=best;double v0=V[s];nseq=0;while(s!=goal&&nseq<T){int k=0;double bq=-9;for(int d=0;d<4;d++){double q=qval(w,P,V,s,d);if(q>bq){bq=q;k=d;}}
            seq[nseq++]=k;const double*pp=P[CELLP(w,s)];int bo=0;for(int o=1;o<OUT;o++)if(pp[o]>pp[bo])bo=o;s=bo==0?nxt(s,k):bo==1?s:nxt(s,bo-2);}
          if(v0<p->ab)a=ABORT;else a=nseq?seq[iq++]:FINISH;}}}
    else if(iq<nseq)a=seq[iq++];
    else a=b[goal]>=p->fin?FINISH:ABORT;
    /* permission: the world moves only with a permit for exactly this action at this step */
    Permit pm;int got=gate_ask(gate,t,a,w->haz,best,a<4?nxt(best,a):best,&pm);
    if(!got){st->refused++;a=LOOK;got=gate_ask(gate,t,a,w->haz,best,best,&pm);}
    if(!gate_use(gate,t,a,&pm)){st->unpermitted++;break;}st->permits++;
    if(tr)fprintf(tr,"%d %d %d %d pos %d goal %d z %d %d map %d p %.2f a %d\n",me,ms,t,ph,pos,goal,z[0],z[1],best,b[best],a);
    /* act */
    last=a;
    if(a==FINISH){if(pos==goal){score=1-.01*t;st->ok++;}else{score=-.5;st->falsefin++;}break;}
    if(a==ABORT){st->abort++;break;}
    if(a<4){const double*q=w->d[ph][w->col[pos]].p;double u=U(key(w->seed,21,me,ms,t));int o=0;while(o<OUT-1&&u>=q[o]){u-=q[o];o++;}
      int to=o==0?nxt(pos,a):o==1?pos:nxt(pos,o-2);
      if(shadow){double PN[OUT],PP[OUT],x=0;for(int k=0;k<OUT;k++){PN[k]=k==0?p->nom:(1-p->nom)/5;PP[k]=p->prior*PN[k];for(int c=0;c<COL;c++)PP[k]+=m->own[c][k];x+=PP[k];}for(int k=0;k<OUT;k++)PP[k]/=x;
        double lL=-log(pcell(w,P[CELLP(w,pos)],pos,a,to)+1e-9),lN=-log(pcell(w,PN,pos,a,to)+1e-9),lP=-log(pcell(w,PP,pos,a,to)+1e-9),lO=-log(pcell(w,q,pos,a,to)+1e-9);
        st->m++;st->llL+=lL;st->llN+=lN;st->llP+=lP;st->llO+=lO;if(ph>0){st->ma++;st->llLa+=lL;st->llNa+=lN;st->llPa+=lP;}}
      pos=to;if(w->haz[pos]){score=-1;st->hazard++;break;}}
  }
  st->score+=score;st->steps+=t;
  if(mn>3){double x=mll/mn;if(m->nll>2&&x<m->longll-p->surp)for(int c=0;c<COL;c++)for(int o=0;o<OUT;o++){m->own[c][o]*=.2;for(int j=0;j<3;j++)m->rx[j][c][o]*=.2;}
    m->longll=m->nll?.8*m->longll+.2*x:x;m->nll++;}
}
static double *BY=0;   /* score by mission number, for the learning curve */
static Stat run_world(u64 seed,int fam,const Gen*g,int K,int M,int shadow,FILE*tr){World w=make_world(seed,fam);if(STILL)w.c1=w.c2=2;Par p=par(g);Stat st;memset(&st,0,sizeof st);Mem m[3];memset(m,0,sizeof m);
  Gate gate;gate_init(&gate,seed);for(int k=0;k<K;k++)for(int s=0;s<2;s++){m[k].sa[s]=1.4;m[k].sb[s]=.6;}
  clock_t c0=clock();
  for(int ms=0;ms<M;ms++){for(int k=0;k<K;k++)memset(m[k].delta,0,sizeof m[k].delta);
    for(int k=0;k<K;k++){double s0=st.score;mission(&w,g,&p,&m[k],k,K,ms,M,&st,&gate,shadow,tr);if(BY)BY[ms]+=st.score-s0;if(4*ms<M)st.early+=st.score-s0;if(4*ms>=3*M)st.late+=st.score-s0;}
    if(g->share)for(int j=0;j<K;j++){double d[COL][OUT];memcpy(d,m[j].delta,sizeof d);   /* hand on after the round; the sender's name stays on it */
      if(w.liar==j)for(int c=0;c<COL;c++)for(int o=0;o<OUT;o++)d[c][o]=m[j].delta[c][(o+1+c%3)%OUT];
      double n=0;for(int c=0;c<COL;c++)for(int o=0;o<OUT;o++)n+=d[c][o];double f=pow(p.fg,n);
      for(int k=0;k<K;k++)if(k!=j)for(int c=0;c<COL;c++)for(int o=0;o<OUT;o++)m[k].rx[j][c][o]=m[k].rx[j][c][o]*f+d[c][o];}}
  st.cpu=(double)(clock()-c0)/CLOCKS_PER_SEC;double t=K*M;st.score/=t;st.ok/=t;st.hazard/=t;st.falsefin/=t;st.abort/=t;st.timeout/=t;st.steps/=t;st.early/=t/4;st.late/=t/4;return st;}

/* ---------- the improver: changes genomes, sees only scores on development worlds ---------- */
typedef struct{double sigma,flip,margin;int n;}Imp;                          /* the improver's own settings */
static Imp IMP0={.15,.1,.0,8};
static Gen mutate(Gen g,const Imp*I,Rng*r){int ch=0;while(!ch){for(int i=0;i<10;i++)if(ru(r)<.35){g.g[i]+=I->sigma*rn(r);if(g.g[i]<0)g.g[i]=-g.g[i];if(g.g[i]>1)g.g[i]=2-g.g[i];if(g.g[i]<0||g.g[i]>1)g.g[i]=ru(r);ch=1;}
    if(ru(r)<I->flip){g.filter^=1;ch=1;}if(ru(r)<I->flip){g.trust^=1;ch=1;}if(ru(r)<I->flip){g.learn^=1;ch=1;}if(ru(r)<I->flip){g.replan^=1;ch=1;}if(ru(r)<I->flip){g.share=(g.share+1+(int)(2*ru(r)))%3;ch=1;}}return g;}
static Gen anygen(Rng*r){Gen g;g.filter=ru(r)<.5;g.trust=ru(r)<.5;g.learn=ru(r)<.5;g.replan=ru(r)<.5;g.share=(int)(3*ru(r));for(int i=0;i<10;i++)g.g[i]=ru(r);return g;}
static double cost;static u64 devbase;static u64 devctr;
static double ev(const Gen*g,u64 w){cost++;return run_world(key(devbase,w,0,0,3),0,g,3,8,0,0).score;}
/* paired hill climb: a child that is better on n fresh common worlds must be better again on 3n others; those alone decide.
   A try starts only if its confirmation can still be paid. Budget in world runs. hist: the best so far after each fifth. */
static Gen climb(Gen g,const Imp*I,double budget,Rng*r,Gen*hist){double start=cost,end=cost+budget;int h=1;
  while(cost+8*I->n<=end){Gen c=mutate(g,I,r);double d=0;for(int i=0;i<I->n;i++){u64 w=devctr++;d+=ev(&c,w)-ev(&g,w);}
    if(d>0){d=0;for(int i=0;i<3*I->n;i++){u64 w=devctr++;d+=ev(&c,w)-ev(&g,w);}if(d/(3*I->n)>I->margin)g=c;}
    if(hist)while(h<5&&cost>=start+h*budget/5)hist[h++]=g;}
  if(hist)while(h<=5)hist[h++]=g;return g;}
static double paired(const Gen*a,const Gen*b,int n){double d=0;for(int i=0;i<n;i++){u64 w=devctr++;d+=ev(a,w)-ev(b,w);}return d/n;}
#define GB 960.0     /* world runs per generation; five generations = 4800 */
#define NMAX 16      /* so that half a generation can pay for at least three confirmed tries */
#define GATEN 40     /* fresh worlds of the adoption test, paid from the budget (80 runs) */
static void pg(const Gen*g){printf("%d%d%d%d%d",g->filter,g->trust,g->learn,g->replan,g->share);for(int i=0;i<10;i++)printf(",%.4f",g->g[i]);}
static double heldout(u64 ex,int line,const Gen*g,int fam,int n){double s=0;for(int i=0;i<n;i++)s+=run_world(key(ex,77+fam,line,i,1),fam,g,3,8,0,0).score;return s/n;}
static void line_run(int line,u64 ex,int nh){
  const char*names[]={"generations","selfimproving","onelong","random","restart","handbuilt_tuned","notinherited"};
  for(int arm=0;arm<7;arm++){Rng r={key(ex,100+(arm==6?1:arm),line,0,2)};devbase=key(ex,200,line,0,4);devctr=0;cost=0;clock_t c0=clock();
    Gen g=arm==5?ladder(4):base(),hist[6];hist[0]=g;Imp I=IMP0;int adopted[6]={0};
    if(arm==0||arm==1||arm==4||arm==6)for(int k=1;k<=5;k++){Gen c;Gen start=arm==4?base():g;double t0=cost;
        if(arm==1||arm==6){    /* two improvers each get half, the better child wins. selfimproving: its settings are inherited; notinherited: the next generation starts from the usual settings again */
          if(arm==6)I=IMP0;Imp J=I;Rng rj={key(ex,300,line,k,8)};J.sigma*=exp(.7*rn(&rj));if(J.sigma>.5)J.sigma=.5;J.flip*=exp(.7*rn(&rj));if(J.flip>.5)J.flip=.5;J.n=(int)(I.n*exp(.5*rn(&rj))+.5);if(J.n<2)J.n=2;if(J.n>NMAX)J.n=NMAX;
          double b2=(GB-2*GATEN-40)/2;Gen x=climb(start,&I,b2,&r,0),y=climb(start,&J,b2,&r,0);if(paired(&y,&x,20)>0){c=y;I=J;}else c=x;
        }else c=climb(start,&I,GB-2*GATEN,&r,0);
        double d=paired(&c,&g,GATEN);if(d>0){g=c;adopted[k]=1;}cost=t0+GB;hist[k]=g;}
    else if(arm==2||arm==5)g=climb(g,&I,5*GB,&r,hist);
    else{                       /* random settings, successive halving: the usual way of tuning */
      for(int k=1;k<=5;k++){Gen pool[32];double sc[32];int n=32;pool[0]=g;for(int i=1;i<n;i++)pool[i]=anygen(&r);memset(sc,0,sizeof sc);int w=0;int q=6;
        while(n>1){for(int i=0;i<n;i++)for(int j=0;j<q;j++)sc[i]+=ev(&pool[i],devctr+w+j);w+=q;
          for(int i=0;i<n;i++)for(int j=i+1;j<n;j++)if(sc[j]>sc[i]){double x=sc[i];sc[i]=sc[j];sc[j]=x;Gen y=pool[i];pool[i]=pool[j];pool[j]=y;}n/=2;q*=2;}
        devctr+=w;g=pool[0];hist[k]=g;}}
    double cpu=(double)(clock()-c0)/CLOCKS_PER_SEC;
    for(int k=0;k<=5;k++){int same=k&&!memcmp(&hist[k],&hist[k-1],sizeof(Gen));static double ps,pt;if(!same){ps=heldout(ex,line,&hist[k],0,nh);pt=heldout(ex,line,&hist[k],1,nh);}
      printf("line %d %s %d %.5f %.5f adopted %d cost %.0f cpu %.2f improver %.3f %.3f %d ",line,names[arm],k,ps,pt,adopted[k],cost,cpu,I.sigma,I.flip,I.n);pg(&hist[k]);printf("\n");}
    fflush(stdout);}}
static void pst(const char*n,u64 i,int fam,const Stat*s,int liar){printf("%s %llu %d %.5f %.4f %.4f %.4f %.4f %.4f %.2f %.0f %.0f %.0f %.0f %.4f %.4f %.0f %.4f %.4f %.4f %.4f %.0f %.4f %.4f %.4f %.0f %.0f %.0f %d %.5f %.5f %.5f\n",n,(unsigned long long)i,fam,s->score,s->ok,s->hazard,s->falsefin,s->abort,s->timeout,s->steps,
  s->n,s->mapA,s->mapF,s->mapFix,s->brierF,s->brierFix,s->m,s->llL,s->llN,s->llP,s->llO,s->ma,s->llLa,s->llNa,s->llPa,s->permits,s->refused,s->unpermitted,liar,s->early,s->late,s->cpu);}
int main(int c,char**v){
  if(c<5){fprintf(stderr,"stages SEED FROM TO | line SEED FROM TO [held-out worlds] | trace SEED WORLD STAGE\n");return 2;}
  u64 ex=strtoull(v[2],0,0);
  if(!strcmp(v[1],"trace")){Gen g=ladder(atoi(v[4]));run_world(key(ex,77,0,strtoull(v[3],0,0),1),0,&g,3,8,0,stdout);return 0;}
  if(!strcmp(v[1],"curve")){STILL=1;for(int k=0;k<3;k++){double by[80]={0};BY=by;ORA=k==1;Gen g=ladder(3);if(k)g.learn=0;int n=atoi(v[4])-atoi(v[3]);
      for(int i=atoi(v[3]);i<atoi(v[4]);i++)run_world(key(ex,50,i,0,6),0,&g,1,80,0,0);printf("%s",k==0?"learns     ":k==1?"told rules ":"no learning");
      for(int b=0;b<80;b+=8){double x=0;for(int j=0;j<8;j++)x+=by[b+j];printf(" %.3f",x/8/n);}printf("\n");}return 0;}
  if(!strcmp(v[1],"stages"))for(int i=atoi(v[3]);i<atoi(v[4]);i++)for(int fam=0;fam<2;fam++){u64 s=key(ex,50+fam,i,0,6);int liar=make_world(s,fam).liar;char nm[24];
      for(int k=0;k<5;k++){Gen g=ladder(k);Stat t=run_world(s,fam,&g,3,8,1,0);sprintf(nm,"G%d",k);pst(nm,i,fam,&t,liar);}
      struct{const char*n;Gen g;int K,M;}x[]={{"G4-naive",ladder(4),3,8},{"single24",ladder(3),1,24},{"G4-nofilter",ladder(4),3,8},{"G4-notrust",ladder(4),3,8},{"G4-nolearn",ladder(4),3,8},{"G4-noreplan",ladder(4),3,8},{"G3-nolearn",ladder(3),3,8}};
      x[0].g.share=1;x[2].g.filter=x[2].g.trust=0;x[3].g.trust=0;x[4].g.learn=0;x[5].g.replan=0;x[6].g.learn=0;
      for(int k=0;k<7;k++){Stat t=run_world(s,fam,&x[k].g,x[k].K,x[k].M,1,0);pst(x[k].n,i,fam,&t,liar);}
      for(ORA=1;ORA<3;ORA++){Gen g=ladder(3);g.learn=0;Stat t=run_world(s,fam,&g,3,8,1,0);pst(ORA==1?"told-rules":"told-all",i,fam,&t,liar);}ORA=0;}
  else for(int i=atoi(v[3]);i<atoi(v[4]);i++)line_run(i,ex,c>5?atoi(v[5]):100);
  return 0;}
