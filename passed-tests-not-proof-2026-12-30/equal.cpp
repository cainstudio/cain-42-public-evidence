// eq: stdin lines "id a,b,.. c,d,.." ; compares two programs on ALL 65536 inputs; prints id and number of inputs with different results
#include <cstdio>
#include <cstdint>
#include <cstring>
#include <cstdlib>
typedef uint16_t u; static u A[65536],B[65536];
static void run(u*v,char*s){ for(int i=0;i<65536;i++)v[i]=i; for(char*t=strtok(s,",");t;t=strtok(0,",")){ int p=atoi(t);
#define L(e) for(int i=0;i<65536;i++){u x=v[i];v[i]=(u)(e);} break;
 switch(p){case 0:L((x<<1)|(x>>15))case 1:L((x<<5)|(x>>11))case 2:L(x+1)case 3:L(x^0x5A3C)case 4:L(x*3)case 5:L(x^(x>>3))case 6:L(x^(x<<7))case 7:L(x+0x0F0F)default:abort();}}}
int main(){ static char id[200],a[4000],b[4000]; while(scanf("%199s %3999s %3999s",id,a,b)==3){run(A,a);run(B,b);int d=0;for(int i=0;i<65536;i++)d+=A[i]!=B[i];printf("%s %d\n",id,d);} }
