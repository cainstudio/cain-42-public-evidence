/* Four yes/no variables, a hidden cause-and-effect network (all 543 possible ones). A variable is on with chance .9 if any of its
   causes is on, else .2. Actions: watch, or force one variable on or off (9 actions). Beliefs are exact (Bayes), so any difference
   comes from the choice of experiments or from what was carried over, not from a poor learner. */
#include <math.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static uint64_t S; static double U(void){S^=S<<13;S^=S>>7;S^=S<<17;return (S>>11)*0x1p-53;}
static int G[600],N; static double P[600][9][16],H[600][9];
static int dag(int g){int left=15;for(int r=0;r<4;r++){int hit=0;for(int i=0;i<4;i++)if(left>>i&1&&!((g>>4*i&15)&left)){left&=~(1<<i);hit=1;break;}if(!hit)return 0;}return 1;}
static int acts(int a,int i,int*v){if(!a)return 0;if((a-1)/2!=i)return 0;*v=(a-1)%2;return 1;}
static int draw(int g,int a){double u=U();for(int x=0;x<15;x++){u-=P[g][a][x];if(u<0)return x;}return 15;}
#define T 80
static const int AT[4]={10,20,40,80};
/* how: 0 only watch, 1 random action, 2 most informative action. prior: weight put on network src */
static void run(int truth,int src,double w,int how,double*ok){static double b[600];for(int g=0;g<N;g++)b[g]=(1-w)/N;if(src>=0)b[src]+=w;int k=0;
  for(int t=1;t<=T;t++){int a=0;if(how==1)a=(int)(U()*9);if(how==2){double bv=-1;for(int c=0;c<9;c++){double m[16]={0},h=0;for(int g=0;g<N;g++)if(b[g]>1e-9){h-=b[g]*H[g][c];for(int x=0;x<16;x++)m[x]+=b[g]*P[g][c][x];}for(int x=0;x<16;x++)if(m[x]>0)h-=m[x]*log(m[x]);if(h>bv+1e-12){bv=h;a=c;}}}
    int x=draw(truth,a);double z=0;for(int g=0;g<N;g++)z+=b[g]*=P[g][a][x];for(int g=0;g<N;g++)b[g]/=z;
    if(t==AT[k]){int m=0;for(int g=1;g<N;g++)if(b[g]>b[m])m=g;ok[k++]+=m==truth;}}}
int main(int c,char**v){int n=atoi(v[1]);for(int g=0;g<65536;g++){int s=0;for(int i=0;i<4;i++)s|=g>>(4*i+i)&1;if(!s&&dag(g))G[N++]=g;}
  if(N!=543){printf("wrong number of networks %d\n",N);return 1;}
  for(int g=0;g<N;g++)for(int a=0;a<9;a++){double s=0;for(int x=0;x<16;x++){double p=1;for(int i=0;i<4;i++){int f,on=x>>i&1;if(acts(a,i,&f))p*=on==f;else{double q=(G[g]>>4*i&15)&x?.9:.2;p*=on?q:1-q;}}P[g][a][x]=p;s+=p;if(p>0)H[g][a]-=p*log(p);}if(fabs(s-1)>1e-12)return 2;}
  S=0x9E3779B97F4A7C15ull^atoi(v[2]);for(int i=0;i<9;i++)U();
  const char*L[]={"nothing carried over: only watching","nothing carried over: random experiments","nothing carried over: most informative","SAME cause carried over, blind trust","SAME cause carried over, half trust","LOOKALIKE carried over, blind trust","LOOKALIKE carried over, half trust"};double R[7][4]={{0}};
  for(int r=0;r<n;r++){int t,o;for(;;){t=(int)(U()*N);int e[12],k=0;for(int i=0;i<4;i++)for(int j=0;j<4;j++)if(G[t]>>(4*i+j)&1){int g=(G[t]&~(1<<(4*i+j)))|1<<(4*j+i);if(dag(g))e[k++]=g;}if(!k)continue;int z=e[(int)(U()*k)];for(o=0;G[o]!=z;o++);break;}
    for(int h=0;h<3;h++)run(t,-1,0,h,R[h]);run(t,t,.9999,2,R[3]);run(t,t,.5,2,R[4]);run(t,o,.9999,2,R[5]);run(t,o,.5,2,R[6]);}
  printf("right network found, percent, %d worlds; largest standard error %.1f\n%-44s 10 samples    20    40    80\n",n,50/sqrt(n),"");
  for(int i=0;i<7;i++){printf("%-44s",L[i]);for(int k=0;k<4;k++)printf(" %6.1f",100*R[i][k]/n);printf("\n");}}
