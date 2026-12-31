/* Worlds with hidden rules. Four yes/no variables; each has causes and a way they act: ANY, TOGETHER (all needed), ODD (two cancel), BLOCK.
   A world fixes strength, leak and how common each way is; tasks in a world share these but have their own networks.
   Learners are exact Bayes under the rules they ASSUME; they differ in the assumed rules and in how they choose experiments. */
#include <math.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static uint64_t S; static double U(void){S^=S<<13;S^=S>>7;S^=S<<17;return (S>>11)*0x1p-53;}
static int G[600],N,pc[16];
typedef struct{double leak,str,mix[4];}Rule; typedef struct{int ps[4],gt[4];}Net;
static int dag(int g){int left=15;for(int r=0;r<4;r++){int hit=0;for(int i=0;i<4;i++)if((left>>i&1)&&!((g>>4*i&15)&left)){left&=~(1<<i);hit=1;break;}if(!hit)return 0;}return 1;}
static int act(int ps,int gt,int x){int k=pc[x&ps],n=pc[ps];if(!n)return 0;return gt==0?k>0:gt==1?k==n:gt==2?k&1:!k;}
static double gp(const Rule*r,int ps,int g){int n=pc[ps];if(!n)return g==0;if(n==1)return g==0?(r->mix[0]+r->mix[1]+r->mix[2]):g==3?r->mix[3]:0;return r->mix[g];}
static int pick(const double*p,int n){double z=0;for(int i=0;i<n;i++)z+=p[i];double u=U()*z;for(int i=0;i<n-1;i++){u-=p[i];if(u<0)return i;}return n-1;}
static Net rnd(const Rule*r){Net t;int g=G[(int)(U()*N)];for(int i=0;i<4;i++){t.ps[i]=g>>4*i&15;double q[4];for(int k=0;k<4;k++)q[k]=gp(r,t.ps[i],k);t.gt[i]=pick(q,4);}return t;}
/* fix: variables forced (mask) and their values */
static void dist(const Net*t,const Rule*r,int fix,int val,double*p){for(int x=0;x<16;x++){double q=1;if((x&fix)!=val){p[x]=0;continue;}for(int i=0;i<4;i++)if(!(fix>>i&1)){double on=act(t->ps[i],t->gt[i],x)?r->str:r->leak;q*=x>>i&1?on:1-on;}p[x]=q;}}
typedef struct{int c[4][16][2];}Data; static double L[4][16][4],A[4][16],W[600];
static double post(const Data*d,const Rule*r){double lo[2][2]={{log(1-r->leak),log(r->leak)},{log(1-r->str),log(r->str)}},mx=-1e300;
  for(int i=0;i<4;i++)for(int ps=0;ps<16;ps++)if(!(ps>>i&1)){double m=-1e300;for(int g=0;g<4;g++){double q=gp(r,ps,g);if(q<=0){L[i][ps][g]=-1e300;continue;}double s=log(q);for(int x=0;x<16;x++)if(!(x>>i&1)){int a=act(ps,g,x);s+=d->c[i][x][0]*lo[a][0]+d->c[i][x][1]*lo[a][1];}L[i][ps][g]=s;if(s>m)m=s;}double z=0;for(int g=0;g<4;g++)z+=exp(L[i][ps][g]-m);A[i][ps]=m+log(z);}
  for(int g=0;g<N;g++){W[g]=0;for(int i=0;i<4;i++)W[g]+=A[i][G[g]>>4*i&15];if(W[g]>mx)mx=W[g];}double z=0;for(int g=0;g<N;g++)z+=W[g]=exp(W[g]-mx);return mx+log(z/N);}
static Net hyp(void){Net t;int g=G[pick(W,N)];for(int i=0;i<4;i++){t.ps[i]=g>>4*i&15;double q[4],m=A[i][t.ps[i]];for(int k=0;k<4;k++)q[k]=exp(L[i][t.ps[i]][k]-m);t.gt[i]=pick(q,4);}return t;}
#define K 40
/* The solver holds the true ordinary rules (best possible contract). kind 0 ordinary; 1 hidden common cause of two variables; 2 strength and leak have changed.
   Monitor: running surprise of each outcome under the solver's own forecast, minus the surprise it expected, in standard units. */
static void truth(const Net*t,const Rule*tr,int kind,int ha,int hb,int f,int v,double*p){Rule r=*tr;if(kind==2){r.str=.5+.5*(r.str-.5);r.leak=r.leak*.5+.25;}if(kind!=1){dist(t,&r,f,v,p);return;}
  for(int x=0;x<16;x++){p[x]=0;if((x&f)!=v)continue;for(int h=0;h<2;h++){double q=.5;for(int i=0;i<4;i++)if(!(f>>i&1)){double on=act(t->ps[i],t->gt[i],x)?r.str:r.leak;if(h&&(i==ha||i==hb))on=1-(1-on)*.2;q*=x>>i&1?on:1-on;}p[x]+=q;}}}
int main(int c,char**v){int worlds=atoi(v[1]),n=atoi(v[2]);S=0x9E3779B97F4A7C15ull^(atoi(v[3])*7919ull);for(int i=0;i<16;i++){U();pc[i]=__builtin_popcount(i);}for(int g=0;g<65536;g++){int s=0;for(int i=0;i<4;i++)s|=g>>(5*i)&1;if(!s&&dag(g))G[N++]=g;}
  for(int w=0;w<worlds;w++){Rule r;r.leak=.04+.3*U();r.str=.62+.35*U();double z=0;for(int g=0;g<4;g++)z+=r.mix[g]=-log(1-U())+.05;for(int g=0;g<4;g++)r.mix[g]/=z;
   for(int kind=0;kind<3;kind++){Net t=rnd(&r);int ha=(int)(U()*4),hb=(ha+1+(int)(U()*3))%4;Data d;memset(&d,0,sizeof d);double p[16],su=0,va=0,z20=0;
    for(int s=0;s<n;s++){post(&d,&r);double m[9][16]={{0}},h[9]={0};for(int k=0;k<K;k++){Net y=hyp();for(int a=0;a<9;a++){int f=a?1<<(a-1)/2:0,q=a&&(a-1)%2?f:0;dist(&y,&r,f,q,p);for(int x=0;x<16;x++)if(p[x]>0){m[a][x]+=p[x]/K;h[a]+=p[x]*log(p[x])/K;}}}
      int a=0;double bv=-1e9;for(int k=0;k<9;k++){double e=h[k];for(int x=0;x<16;x++)if(m[k][x]>0)e-=m[k][x]*log(m[k][x]);if(e>bv){bv=e;a=k;}}
      int f=a?1<<(a-1)/2:0,q=a&&(a-1)%2?f:0;truth(&t,&r,kind,ha,hb,f,q,p);int x=pick(p,16);double E=0,V=0;for(int k=0;k<16;k++)if(m[a][k]>0){double l=-log(m[a][k]);E+=m[a][k]*l;V+=m[a][k]*l*l;}su+=-log(m[a][x])-E;va+=V-E*E;if(s==n/2-1)z20=su/sqrt(va);
      for(int i=0;i<4;i++)if(!(f>>i&1))d.c[i][x&~(1<<i)][x>>i&1]++;}
    post(&d,&r);double e=0;int c2=0;Net y[K];for(int k=0;k<K;k++)y[k]=hyp();for(int i=0;i<4;i++)for(int j=0;j<i;j++)for(int b=0;b<4;b++){int f=1<<i|1<<j,q=(b&1)<<i|(b>>1)<<j;double m[16]={0};for(int k=0;k<K;k++){dist(y+k,&r,f,q,p);for(int x=0;x<16;x++)m[x]+=p[x]/K;}truth(&t,&r,kind,ha,hb,f,q,p);for(int g=0;g<4;g++)if(!(f>>g&1)){double u=0;for(int x=0;x<16;x++)if(x>>g&1)u+=m[x]-p[x];e+=fabs(u);c2++;}}
    printf("%d %.4f %.4f %.4f\n",kind,z20,su/sqrt(va),e/c2);}fflush(stdout);}}
