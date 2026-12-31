/* Four unlike problem families behind one interface. A solver is 10 weights over properties that mean the same thing everywhere:
   0 cost now, 1 progress, 2 cost per progress, 3 regret if not done now, 4 scarcity of alternatives, 5 mean cost to what remains,
   6 best next cost afterwards, 7 size, 8 junk, 9 product of 0 and 6. Quality = exact optimum / cost reached, 0 to 1.
   ROUTE shortest tour, COVER cheapest cover, MACHINES shortest finishing time on unlike machines, SITES places nearest to all. */
#include <math.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#define D 10
static uint64_t S; static double U(void){ S^=S<<13; S^=S>>7; S^=S<<17; return (S>>11)*0x1p-53; }
static double G(void){ return sqrt(-2*log(1-U()))*cos(6.283185307179586*U()); }
static void seed(uint64_t a){ S=a*0x9E3779B97F4A7C15ull^0xD1B54A32D192ED03ull; if(!S)S=1; for(int i=0;i<8;i++)U(); }
typedef struct { int f,n,m; double d[20][20], c[20], opt; uint32_t cov[20]; } Task;
static double best;
static void mk(const Task*t,int j,double*l){ double mx=0; for(int k=0;k<t->m;k++) if(l[k]>mx)mx=l[k]; if(mx>=best)return; if(j==t->n){best=mx;return;} for(int k=0;k<t->m;k++){l[k]+=t->d[j][k];mk(t,j+1,l);l[k]-=t->d[j][k];} }
static double dp[1<<16][12];
static void make(Task*t,int f,uint64_t world,int idx){ /* two numbers describe a world; tasks vary inside it */
  seed(world*7919+f); double a=U(), b=U(); seed(world*1000003+idx*97+f+1); t->f=f;
  if(f==0||f==3){ int n=t->n= f==0?11:14; double x[20],y[20],cx[4],cy[4]; for(int i=0;i<4;i++){cx[i]=U();cy[i]=U();}
    for(int i=0;i<n;i++){ if(U()<a){int c=(int)(U()*4);x[i]=cx[c]+.08*G();y[i]=cy[c]+.08*G();}else{x[i]=U();y[i]=U();} t->c[i]=f==3?(.2+b*U()*3):1; }
    for(int i=0;i<n;i++)for(int j=0;j<n;j++) t->d[i][j]=hypot(x[i]-x[j],(y[i]-y[j])*(1+(f==0)*3*b));
    if(f==0){ t->m=n; int N=1<<(n-1); for(int s=0;s<N;s++)for(int j=0;j<n-1;j++)dp[s][j]=1e9; for(int j=0;j<n-1;j++)dp[1<<j][j]=t->d[0][j+1];
      for(int s=1;s<N;s++)for(int j=0;j<n-1;j++)if(dp[s][j]<1e8)for(int k=0;k<n-1;k++)if(!(s>>k&1)){double v=dp[s][j]+t->d[j+1][k+1];if(v<dp[s|1<<k][k])dp[s|1<<k][k]=v;}
      t->opt=1e9; for(int j=0;j<n-1;j++){double v=dp[N-1][j]+t->d[j+1][0]; if(v<t->opt)t->opt=v;} }
    else { t->m=4; t->opt=1e9; for(int i=0;i<n;i++)for(int j=0;j<i;j++)for(int k=0;k<j;k++)for(int l=0;l<k;l++){double s=0;for(int q=0;q<n;q++)s+=t->c[q]*fmin(fmin(t->d[i][q],t->d[j][q]),fmin(t->d[k][q],t->d[l][q]));if(s<t->opt)t->opt=s;} } }
  else if(f==1){ int n=t->n=16,m=t->m=13; uint32_t all=0; for(int i=0;i<n;i++){t->cov[i]=0;double p=.12+.25*U()*(1+a);for(int e=0;e<m;e++)if(U()<p*(e<m/2?1:1-.7*b))t->cov[i]|=1u<<e; int k=__builtin_popcount(t->cov[i]); t->c[i]=.3+k*(.3+.7*a)*(.5+U());all|=t->cov[i];}
    for(int e=0;e<m;e++)if(!(all>>e&1))t->cov[(int)(U()*n)]|=1u<<e; static double q[1<<13]; for(int s=0;s<1<<m;s++)q[s]=1e9; q[0]=0; for(int s=0;s<1<<m;s++)if(q[s]<1e8)for(int i=0;i<n;i++){int z=s|t->cov[i];if(q[s]+t->c[i]<q[z])q[z]=q[s]+t->c[i];} t->opt=q[(1<<m)-1]; }
  else { int n=t->n=9,m=t->m=3; double sp[3]; for(int k=0;k<m;k++)sp[k]=1+2*b*U(); for(int i=0;i<n;i++){double z=exp(a*G()); for(int k=0;k<m;k++)t->d[i][k]=z*sp[k]*(1+1.5*U());} best=1e9; double l[3]={0}; mk(t,0,l); t->opt=best; } }
static int choose(double r[][D],int n,const double*w){ double s[64]={0}; for(int g=0;g<D;g++)if(w[g]!=0){double m=0,v=0;for(int k=0;k<n;k++)m+=r[k][g];m/=n;for(int k=0;k<n;k++)v+=(r[k][g]-m)*(r[k][g]-m);v=sqrt(v/n);if(v>1e-9)for(int k=0;k<n;k++)s[k]+=w[g]*(r[k][g]-m)/v;} int b=0;for(int k=1;k<n;k++)if(s[k]>s[b]+1e-12)b=k;return b; }
static double play(const Task*t,const double*w){ double r[64][D],cost=0; int n=t->n,m=t->m,id[64]; uint32_t left=(1u<<n)-1;
#define ROW(c0,pr,rg,sc,mn,nx,sz,J) {double*x=r[k];x[0]=c0;x[1]=pr;x[2]=(c0)/((pr)+1e-6);x[3]=rg;x[4]=sc;x[5]=mn;x[6]=nx;x[7]=sz;x[8]=(double)((J)*7%11);x[9]=(c0)*(nx);id[k++]=J;}
  if(t->f==0){ int cur=0; left&=~1u; while(left){int k=0;for(int j=0;j<n;j++)if(left>>j&1){double b1=9,mn=0,far=t->d[j][0];int q=0;for(int i=0;i<n;i++)if(i!=j&&(left>>i&1)){q++;mn+=t->d[j][i];if(t->d[j][i]<b1)b1=t->d[j][i];} if(!q){b1=far;mn=far;q=1;} ROW(t->d[cur][j],1,b1-t->d[cur][j],-(double)q,mn/q,b1,far,j)} int j=id[choose(r,k,w)];cost+=t->d[cur][j];cur=j;left&=~(1u<<j);} cost+=t->d[cur][0]; }
  else if(t->f==1){ uint32_t need=(1u<<m)-1; while(need){int k=0;for(int j=0;j<n;j++){uint32_t z=t->cov[j]&need;if(!z)continue;int g=__builtin_popcount(z);double sc=0,rg=0;for(int e=0;e<m;e++)if(z>>e&1){int q=0;double alt=9;for(int i=0;i<n;i++)if(i!=j&&(t->cov[i]>>e&1)){q++;double c=t->c[i]/__builtin_popcount(t->cov[i]&need);if(c<alt)alt=c;}sc+=1.0/(q+1);rg+=alt-t->c[j]/g;} uint32_t rest=need&~z;double nx=rest?9:0,mn=0;int q=0;for(int i=0;i<n;i++)if(t->cov[i]&rest){double c=t->c[i]/__builtin_popcount(t->cov[i]&rest);q++;mn+=c;if(c<nx)nx=c;} ROW(t->c[j],g,rg,sc,q?mn/q:0,nx,__builtin_popcount(t->cov[j]),j)} int j=id[choose(r,k,w)];cost+=t->c[j];need&=~t->cov[j];} }
  else if(t->f==2){ double l[3]={0}; while(left){int k=0;for(int j=0;j<n;j++)if(left>>j&1)for(int q=0;q<m;q++){double e=l[q]+t->d[j][q],alt=1e9,pm=0;for(int z=0;z<m;z++){pm+=t->d[j][z]/m;if(z!=q&&l[z]+t->d[j][z]<alt)alt=l[z]+t->d[j][z];} double nx=1e9,mn=0;int c=0;for(int i=0;i<n;i++)if(i!=j&&(left>>i&1)){double b=1e9;for(int z=0;z<m;z++){double v=(z==q?e:l[z])+t->d[i][z];if(v<b)b=v;}c++;mn+=b;if(b<nx)nx=b;} if(!c)nx=mn=e,c=1; ROW(e,pm,alt-e,t->d[j][q]/pm,mn/c,nx,pm,j*m+q)} int c=id[choose(r,k,w)],j=c/m,q=c%m;l[q]+=t->d[j][q];left&=~(1u<<j);} for(int q=0;q<m;q++)cost=fmax(cost,l[q]); }
  else { double near[20];for(int i=0;i<n;i++)near[i]=1.5; for(int o=0;o<m;o++){int k=0;for(int j=0;j<n;j++)if(left>>j&1){double c=0,g=0,mn=0,sc=0,nx=9;for(int i=0;i<n;i++){double v=fmin(near[i],t->d[i][j]);c+=t->c[i]*v;g+=t->c[i]*(near[i]-v);mn+=t->d[i][j]/n;sc+=t->d[i][j]<.2;if(i!=j&&t->d[i][j]<nx)nx=t->d[i][j];} ROW(c,g,near[j]*t->c[j],-sc,mn,nx,t->c[j],j)} int j=id[choose(r,k,w)];left&=~(1u<<j);for(int i=0;i<n;i++)near[i]=fmin(near[i],t->d[i][j]);} for(int i=0;i<n;i++)cost+=t->c[i]*near[i]; }
  return t->opt/cost; }
#define TR 320
#define TE 400
static Task T[4][TR],E[4][TE];
static double q(Task*t,int n,const double*w){double s=0;for(int i=0;i<n;i++)s+=play(t+i,w);return s/n;}

static double climb(int f,double*w,int steps,int n,int off,uint64_t sd){ seed(sd); double b=q(T[f]+off,n,w); for(int i=0;i<steps;i++){double v[D];memcpy(v,w,sizeof v);if(U()<.15)for(int g=0;g<D;g++)v[g]=G();else for(int k=1+(int)(U()*3);k--;)v[(int)(U()*D)]+=G()*(U()<.5?.2:.8);double z=q(T[f]+off,n,v);if(z>b){b=z;memcpy(w,v,sizeof v);}} return b; }
int main(int c,char**v){ int rep=atoi(v[1]); double W[4][D]; for(int f=0;f<4;f++){for(int i=0;i<TR;i++)make(&T[f][i],f,2000000+rep*1000+i/16,i);for(int i=0;i<TE;i++)make(&E[f][i],f,3000000+rep*1000+i/10,i);
  memset(W[f],0,sizeof W[f]);W[f][0]=-1;climb(f,W[f],300,TR,0,rep*31+f+900);double z=0;for(int g=0;g<D;g++)z+=W[f][g]*W[f][g];for(int g=0;g<D;g++)W[f][g]/=sqrt(z);}
  for(int t=0;t<4;t++){ int o[3],k=0;for(int f=0;f<4;f++)if(f!=t)o[k++]=f; double C[8][D]={{-1}}; /* start, a, b, c, ab, ac, bc, abc */
    static const int M[8]={0,1,2,4,3,5,6,7}; for(int x=1;x<8;x++)for(int j=0;j<3;j++)if(M[x]>>j&1)for(int g=0;g<D;g++)C[x][g]+=W[o[j]][g];
    double e[8],oracle=0;for(int x=0;x<8;x++){e[x]=q(E[t],TE,C[x]);if(e[x]>oracle)oracle=e[x];}
    printf("%d %d",rep,t);for(int x=0;x<8;x++)printf(" %.5f",e[x]); printf(" %.5f",oracle);
    int P[3]={2,8,32}; for(int p=0;p<3;p++){double s=0;for(int h=0;h<10;h++){int b=0;double bv=0;for(int x=0;x<8;x++){double z=0;for(int y=0;y<P[p];y++)z+=play(&T[t][(h*32+y*(32/P[p]))%TR],C[x]);if(z>bv){bv=z;b=x;}}s+=e[b]/10;}printf(" %.5f",s);}
    double a0=0,a1=0;for(int h=0;h<4;h++){double w[D];memcpy(w,C[0],sizeof w);climb(t,w,39,64,h*64,rep*77+h);a0+=q(E[t],TE,w)/4; int b=0;double bv=0;for(int x=0;x<8;x++){double z=q(T[t]+h*64,64,C[x]);if(z>bv){bv=z;b=x;}}memcpy(w,C[b],sizeof w);climb(t,w,31,64,h*64,rep*77+h);a1+=q(E[t],TE,w)/4;}
    printf(" %.5f %.5f %.5f\n",a0,a1,q(E[t],TE,W[t])); fflush(stdout);} }
