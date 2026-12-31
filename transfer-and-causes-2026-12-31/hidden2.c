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
static void solve(const Net*t,const Rule*tr,const Rule*r,int smart,int n,Data*d,double*out){memset(d,0,sizeof*d);double p[16];
  for(int s=0;s<n;s++){int a=(int)(U()*9);if(smart){post(d,r);double m[9][16]={{0}},h[9]={0};for(int k=0;k<K;k++){Net y=hyp();for(int c=0;c<9;c++){int f=c?1<<(c-1)/2:0,v=c&&(c-1)%2?f:0;dist(&y,r,f,v,p);for(int x=0;x<16;x++)if(p[x]>0){m[c][x]+=p[x]/K;h[c]+=p[x]*log(p[x])/K;}}}double bv=-1e9;for(int c=0;c<9;c++){double z=h[c];for(int x=0;x<16;x++)if(m[c][x]>0)z-=m[c][x]*log(m[c][x]);if(z>bv){bv=z;a=c;}}}
    int f=a?1<<(a-1)/2:0,v=a&&(a-1)%2?f:0;dist(t,tr,f,v,p);int x=pick(p,16);for(int i=0;i<4;i++)if(!(f>>i&1))d->c[i][x&~(1<<i)][x>>i&1]++;}
  post(d,r);int b=0;for(int g=1;g<N;g++)if(W[g]>W[b])b=g;int ok=1;for(int i=0;i<4;i++)ok&=(G[b]>>4*i&15)==t->ps[i];out[0]+=ok;
  Net y[K];for(int k=0;k<K;k++)y[k]=hyp();double e=0;int c=0; /* forcing two variables at once was never tried */
  for(int i=0;i<4;i++)for(int j=0;j<i;j++)for(int v=0;v<4;v++){int f=1<<i|1<<j,w=(v&1)<<i|(v>>1)<<j;double m[16]={0};for(int k=0;k<K;k++){dist(y+k,r,f,w,p);for(int x=0;x<16;x++)m[x]+=p[x]/K;}dist(t,tr,f,w,p);for(int q=0;q<4;q++)if(!(f>>q&1)){double u=0;for(int x=0;x<16;x++)if(x>>q&1)u+=m[x]-p[x];e+=fabs(u);c++;}}out[1]+=e/c;}
int main(int c,char**v){int worlds=atoi(v[1]),n=atoi(v[2]);S=0x9E3779B97F4A7C15ull^(atoi(v[3])*7919ull);for(int i=0;i<16;i++){U();pc[i]=__builtin_popcount(i);}for(int g=0;g<65536;g++){int s=0;for(int i=0;i<4;i++)s|=g>>(5*i)&1;if(!s&&dag(g))G[N++]=g;}if(N!=543)return 1;
  Rule set[36];int m=0;static const double MX[4][4]={{.85,.05,.05,.05},{.25,.25,.25,.25},{.1,.5,.3,.1},{.1,.1,.1,.7}},le[3]={.05,.18,.32},st[3]={.65,.8,.95};for(int a=0;a<3;a++)for(int b=0;b<3;b++)for(int g=0;g<4;g++){set[m].leak=le[a];set[m].str=st[b];memcpy(set[m++].mix,MX[g],32);}
  Rule add={.2,.9,{.97,.01,.01,.01}},even={.2,.8,{.25,.25,.25,.25}};
  for(int w=0;w<worlds;w++){Rule tr;tr.leak=.04+.3*U();tr.str=.62+.35*U();double z=0;for(int g=0;g<4;g++)z+=tr.mix[g]=-log(1-U())+.05;for(int g=0;g<4;g++)tr.mix[g]/=z;
    double R[8][2]={{0}},lp[36]={0};Data d;enum{Q=24,B=12};static Data H[Q];Rule cur=even;for(int k=0;k<Q;k++){Net t=rnd(&tr);if(k>=B){solve(&t,&tr,&tr,1,n,&d,R[0]);solve(&t,&tr,&tr,0,n,&d,R[1]);solve(&t,&tr,&even,1,n,&d,R[2]);solve(&t,&tr,&add,1,n,&d,R[3]);}
      int b=0;for(int s=1;s<36;s++)if(lp[s]>lp[b])b=s;double o[2]={0};solve(&t,&tr,k?&set[b]:&even,1,n,&d,o);if(k>=B){R[4][0]+=o[0];R[4][1]+=o[1];}for(int s=0;s<36;s++)lp[s]+=post(&d,&set[s]);
      double f[2]={0};solve(&t,&tr,&cur,1,n,&d,f);if(k>=B){R[5][0]+=f[0];R[5][1]+=f[1];}H[k]=d; /* fine textbook learner: climbs on the likelihood of all earlier tasks */
      double best=0;for(int j=0;j<=k;j++)best+=post(&H[j],&cur);for(int q=0;q<150;q++){Rule y=cur;double e=q%3?.15:.5;if(U()<.5){y.leak*=exp(e*(U()-.5)*2);double o=1-y.str;o*=exp(e*(U()-.5)*2);y.str=1-o;}else{double z=0;for(int g=0;g<4;g++){y.mix[g]*=exp(4*e*(U()-.5));z+=y.mix[g];}for(int g=0;g<4;g++)y.mix[g]=fmax(y.mix[g]/z,.005);}
        if(y.leak<.02||y.leak>.45||y.str<.5||y.str>.99)continue;double v=0;for(int g=0;g<4;g++)v+=.2*log(y.mix[g]);for(int g=0;g<4;g++)v-=.2*log(cur.mix[g]);for(int j=0;j<=k;j++)v+=post(&H[j],&y);if(v>best){double b0=0;cur=y;for(int j=0;j<=k;j++)b0+=post(&H[j],&cur);best=b0;}}}
    printf("%d",w);for(int i=0;i<6;i++)printf(" %.4f %.4f",R[i][0]/(Q-B),R[i][1]/(Q-B));printf("\n");fflush(stdout);}}
