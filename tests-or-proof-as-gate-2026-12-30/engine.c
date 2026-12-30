// Straight-line programs on one 32-bit input. Values: 0 = x, 1..NC = constants, NC+1.. = results of earlier instructions.
#include <stdint.h>
#include <string.h>
#define ML 40
#define MT 512
enum {ADD,SUB,AND,OR,XOR,SHL,SHR,SAR,LTU,LTS,EQ,NOP};
typedef struct {int n; int8_t op[ML]; int16_t a[ML], b[ML];} P;
static uint64_t S; static uint32_t rnd(void){S^=S<<13;S^=S>>7;S^=S<<17;return (uint32_t)((S*2685821657736338717ULL)>>32);}
#define F(E) for(int i=0;i<m;i++){uint32_t x=p[i],y=q[i];r[i]=(E);} break
static void ins(int op,const uint32_t*p,const uint32_t*q,uint32_t*r,int m){switch(op){
 case ADD:F(x+y);case SUB:F(x-y);case AND:F(x&y);case OR:F(x|y);case XOR:F(x^y);case SHL:F(x<<(y&31));case SHR:F(x>>(y&31));
 case SAR:F((uint32_t)((int32_t)x>>(y&31)));case LTU:F(x<y);case LTS:F((int32_t)x<(int32_t)y);case EQ:F(x==y);}}
static int same(const P*p,const uint32_t*x,const uint32_t*y,int m,const uint32_t*c,int nc,uint32_t*last){
 static uint32_t C[96][MT],R[ML][MT]; const uint32_t*v[1+96+ML]; v[0]=x;
 static uint32_t K[96];static int kn=0;   // constants are written out only when they change
 if(kn!=nc||memcmp(K,c,4*nc)){for(int i=0;i<nc;i++)for(int j=0;j<MT;j++)C[i][j]=c[i];memcpy(K,c,4*nc);kn=nc;}
 for(int i=0;i<nc;i++)v[1+i]=C[i];
 for(int i=0;i<p->n;i++){v[1+nc+i]=R[i];ins(p->op[i],v[p->a[i]],v[p->b[i]],R[i],m);}
 const uint32_t*o=p->n?R[p->n-1]:x; if(last)memcpy(last,o,4*m); return y?!memcmp(o,y,4*m):0;}
static void clean(P*p,int nc){ // remove instructions nobody uses
 int f=1+nc,use[ML]={0},map[ML]; if(!p->n)return; use[p->n-1]=1;
 for(int i=p->n-1;i>=0;i--)if(use[i]){if(p->a[i]>=f)use[p->a[i]-f]=1;if(p->b[i]>=f)use[p->b[i]-f]=1;}
 int k=0;for(int i=0;i<p->n;i++)if(use[i]){P q=*p;int a=q.a[i],b=q.b[i];p->op[k]=q.op[i];p->a[k]=a>=f?f+map[a-f]:a;p->b[k]=b>=f?f+map[b-f]:b;map[i]=k++;}p->n=k;}
// random steps from p; a step is kept if all tests agree and the program is not longer. Stops at the first shorter program or when the budget is used up.
int shorten(P*p,const uint32_t*x,const uint32_t*y,int m,const uint32_t*c,int nc,uint64_t*seed,long*budget){
 S=*seed;int f=1+nc,n0=p->n;P q;
 while(*budget>0&&p->n>0){--*budget;q=*p;int k=1+(rnd()%3==0)+(rnd()%6==0);
  while(k--){int i=rnd()%q.n,hi=f+i,z=rnd()%8;
   if(z<2)q.op[i]=rnd()%NOP; else if(z<4){int v=rnd()%2&&i?f+rnd()%i:rnd()%hi;if(z==2)q.a[i]=v;else q.b[i]=v;}
   else if(z==4){int t=q.a[i];q.a[i]=q.b[i];q.b[i]=t;}
   else if(z<7){int v=rnd()%hi;for(int j=i+1;j<q.n;j++){if(q.a[j]==f+i)q.a[j]=v;if(q.b[j]==f+i)q.b[j]=v;} if(i==q.n-1){if(v<f)continue;q.n=v-f+1;}}
   else if(q.n<n0&&q.n<ML){memmove(q.op+i+1,q.op+i,q.n-i);memmove(q.a+i+1,q.a+i,2*(q.n-i));memmove(q.b+i+1,q.b+i,2*(q.n-i));q.n++;
     for(int j=i+1;j<q.n;j++){if(q.a[j]>=f+i)q.a[j]++;if(q.b[j]>=f+i)q.b[j]++;}q.op[i]=rnd()%NOP;q.a[i]=rnd()%hi;q.b[i]=rnd()%hi;int j=i+1+rnd()%(q.n-i-1);if(rnd()%2)q.a[j]=f+i;else q.b[j]=f+i;}
  }
  clean(&q,nc);if(!q.n||q.n>n0)continue;int h=m<16?m:16;
  if(!same(&q,x,y,h,c,nc,0)||!same(&q,x,y,m,c,nc,0))continue;
  *p=q;if(q.n<n0){*seed=S;return 1;}
 }*seed=S;return 0;}
void out(const P*p,const uint32_t*x,int m,const uint32_t*c,int nc,uint32_t*y){same(p,x,0,m,c,nc,y);}
// all inputs from lo to hi: number of disagreements, first one in *w
long all(const P*p,const P*q,const uint32_t*c,int nc,uint64_t lo,uint64_t hi,uint32_t*w){
 uint32_t x[MT],a[MT],b[MT];long bad=0;for(uint64_t s=lo;s<hi;s+=MT){for(int i=0;i<MT;i++)x[i]=(uint32_t)(s+i);
  same(p,x,0,MT,c,nc,a);same(q,x,0,MT,c,nc,b);if(memcmp(a,b,sizeof a))for(int i=0;i<MT;i++)if(a[i]!=b[i]&&!bad++)*w=x[i];}return bad;}
// n random inputs: 1 if a disagreement is found
int many(const P*p,const P*q,const uint32_t*c,int nc,long n,uint64_t seed,uint32_t*w){S=seed;uint32_t x[MT],a[MT],b[MT];
 for(long s=0;s<n;s+=MT){for(int i=0;i<MT;i++)x[i]=rnd();same(p,x,0,MT,c,nc,a);same(q,x,0,MT,c,nc,b);for(int i=0;i<MT;i++)if(a[i]!=b[i]){*w=x[i];return 1;}}return 0;}
