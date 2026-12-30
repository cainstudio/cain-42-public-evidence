/* Permission step. The agent asks; the gate answers with a permit bound to mission, step and action (HMAC-SHA-256);
   the world moves only when a permit is valid, for this step, this action, and not used before.
   One process: the separation is by module, not by system user. This is NOT MCPGate. */
#ifndef GATE_H
#define GATE_H
#include <stdint.h>
#include <string.h>
typedef struct{uint8_t key[32];uint64_t mission;int used;int open;}Gate;
typedef struct{uint64_t mission;int step,action;uint8_t mac[32];}Permit;
static const uint32_t K2[64]={0x428a2f98,0x71374491,0xb5c0fbcf,0xe9b5dba5,0x3956c25b,0x59f111f1,0x923f82a4,0xab1c5ed5,0xd807aa98,0x12835b01,0x243185be,0x550c7dc3,0x72be5d74,0x80deb1fe,0x9bdc06a7,0xc19bf174,0xe49b69c1,0xefbe4786,0x0fc19dc6,0x240ca1cc,0x2de92c6f,0x4a7484aa,0x5cb0a9dc,0x76f988da,0x983e5152,0xa831c66d,0xb00327c8,0xbf597fc7,0xc6e00bf3,0xd5a79147,0x06ca6351,0x14292967,0x27b70a85,0x2e1b2138,0x4d2c6dfc,0x53380d13,0x650a7354,0x766a0abb,0x81c2c92e,0x92722c85,0xa2bfe8a1,0xa81a664b,0xc24b8b70,0xc76c51a3,0xd192e819,0xd6990624,0xf40e3585,0x106aa070,0x19a4c116,0x1e376c08,0x2748774c,0x34b0bcb5,0x391c0cb3,0x4ed8aa4a,0x5b9cca4f,0x682e6ff3,0x748f82ee,0x78a5636f,0x84c87814,0x8cc70208,0x90befffa,0xa4506ceb,0xbef9a3f7,0xc67178f2};
static void sha_block(uint32_t*h,const uint8_t*p){uint32_t w[64],a=h[0],b=h[1],c=h[2],d=h[3],e=h[4],f=h[5],g=h[6],x=h[7];
#define RR(v,n) (((v)>>(n))|((v)<<(32-(n))))
  for(int i=0;i<16;i++)w[i]=(uint32_t)p[4*i]<<24|(uint32_t)p[4*i+1]<<16|(uint32_t)p[4*i+2]<<8|p[4*i+3];
  for(int i=16;i<64;i++)w[i]=w[i-16]+w[i-7]+(RR(w[i-15],7)^RR(w[i-15],18)^(w[i-15]>>3))+(RR(w[i-2],17)^RR(w[i-2],19)^(w[i-2]>>10));
  for(int i=0;i<64;i++){uint32_t t=x+(RR(e,6)^RR(e,11)^RR(e,25))+((e&f)^(~e&g))+K2[i]+w[i],u=(RR(a,2)^RR(a,13)^RR(a,22))+((a&b)^(a&c)^(b&c));x=g;g=f;f=e;e=d+t;d=c;c=b;b=a;a=t+u;}
  h[0]+=a;h[1]+=b;h[2]+=c;h[3]+=d;h[4]+=e;h[5]+=f;h[6]+=g;h[7]+=x;}
static void sha256(const uint8_t*m,size_t n,uint8_t*o){uint32_t h[8]={0x6a09e667,0xbb67ae85,0x3c6ef372,0xa54ff53a,0x510e527f,0x9b05688c,0x1f83d9ab,0x5be0cd19};uint8_t b[64];size_t i=0;
  for(;i+64<=n;i+=64)sha_block(h,m+i);size_t r=n-i;memset(b,0,64);memcpy(b,m+i,r);b[r]=0x80;if(r>=56){sha_block(h,b);memset(b,0,64);}
  uint64_t l=(uint64_t)n*8;for(int k=0;k<8;k++)b[63-k]=(uint8_t)(l>>(8*k));sha_block(h,b);for(int k=0;k<8;k++)for(int j=0;j<4;j++)o[4*k+j]=(uint8_t)(h[k]>>(24-8*j));}
static void mac_of(const Gate*g,uint64_t mission,int step,int action,uint8_t*o){uint8_t a[64+16],b[96],t[32];memset(a,0x36,64);memset(b,0x5c,64);for(int i=0;i<32;i++){a[i]^=g->key[i];b[i]^=g->key[i];}
  memcpy(a+64,&mission,8);memcpy(a+72,&step,4);memcpy(a+76,&action,4);sha256(a,80,t);memcpy(b+64,t,32);sha256(b,96,o);}
static void gate_init(Gate*g,uint64_t seed){memset(g,0,sizeof*g);uint8_t s[16]="d105-gate-key";memcpy(s+8,&seed,8);sha256(s,16,g->key);}
static void gate_open(Gate*g,uint64_t mission){g->mission=mission;g->used=-1;g->open=1;}
/* scope: known actions, at most 50 steps, never a move aimed at a forbidden cell from the place the agent claims */
static int gate_ask(const Gate*g,int step,int action,const int*forbidden,int claimed,int target,Permit*p){memset(p,0,sizeof*p);
  if(!g->open||step<0||step>=50||step!=g->used+1||action<0||action>6)return 0;if(action<4&&target!=claimed&&forbidden[target])return 0;
  p->mission=g->mission;p->step=step;p->action=action;mac_of(g,p->mission,step,action,p->mac);return 1;}
static int gate_use(Gate*g,int step,int action,const Permit*p){uint8_t m[32];if(!g->open||p->mission!=g->mission||p->step!=step||p->action!=action||step!=g->used+1)return 0;
  mac_of(g,p->mission,step,action,m);int d=0;for(int i=0;i<32;i++)d|=m[i]^p->mac[i];if(d)return 0;g->used=step;if(action>=5)g->open=0;return 1;}
#endif
