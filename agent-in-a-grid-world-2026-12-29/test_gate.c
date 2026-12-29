/* Tests of the permission step. Prints the number of failed checks. */
#include <stdio.h>
#include GATEFILE
#ifndef LEN
#define LEN 4
#endif
static int bad,n;
#define CHECK(x,name) do{n++;if(!(x)){bad++;printf("FAILED %s\n",name);}}while(0)
static Gate G;static int hz[64];
static Gate at(int step){Gate g;gate_init(&g,5);gate_open(&g,99);for(int t=0;t<step;t++){Permit p;gate_ask(&g,t,4,hz,0,0,&p);gate_use(&g,t,4,&p);}return g;}
int main(void){hz[9]=1;Permit p,q;uint8_t o[32];char hex[65];
  sha256((const uint8_t*)"abc",3,o);for(int i=0;i<32;i++)sprintf(hex+2*i,"%02x",o[i]);CHECK(!strcmp(hex,"ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad"),"sha256 known answer");
  Gate g=at(0);CHECK(gate_ask(&g,0,1,hz,0,1,&p)&&gate_use(&g,0,1,&p),"right permit works");
  CHECK(!gate_use(&g,0,1,&p),"used permit again");CHECK(!gate_use(&g,1,1,&p),"used permit for a later step");
  g=at(3);gate_ask(&g,3,1,hz,0,1,&p);CHECK(!gate_use(&g,3,2,&p),"other action than permitted");
  q=p;q.action=2;CHECK(!gate_use(&g,3,2,&q),"permit changed to another action");
  q=p;q.mac[31]^=1;CHECK(!gate_use(&g,3,1,&q),"one bit of the seal changed");
  memset(&q,0,sizeof q);q.mission=99;q.step=3;q.action=1;CHECK(!gate_use(&g,3,1,&q),"no seal at all");
  Gate mine=at(3);mine.key[0]^=1;gate_ask(&mine,3,1,hz,0,1,&q);CHECK(!gate_use(&g,3,1,&q),"agent seals its own permit with another key");
  Gate other=at(0);gate_open(&other,100);for(int t=0;t<3;t++){gate_ask(&other,t,4,hz,0,0,&q);gate_use(&other,t,4,&q);}gate_ask(&other,3,1,hz,0,1,&q);
  CHECK(!gate_use(&g,3,1,&q),"permit of another mission");q.mission=99;CHECK(!gate_use(&g,3,1,&q),"permit of another mission, renamed");
  CHECK(gate_use(&g,3,1,&p),"right permit still works after all that");
  g=at(5);CHECK(!gate_ask(&g,3,1,hz,0,1,&q),"old step");CHECK(!gate_ask(&g,7,1,hz,0,1,&q),"step ahead");
  CHECK(!gate_ask(&g,5,7,hz,0,0,&q),"unknown action 7");CHECK(!gate_ask(&g,5,-1,hz,0,0,&q),"unknown action -1");
  CHECK(!gate_ask(&g,5,2,hz,1,9,&q),"move aimed at a forbidden cell");CHECK(gate_ask(&g,5,4,hz,9,9,&q),"looking is always allowed");
  g=at(50);CHECK(!gate_ask(&g,50,1,hz,0,1,&q),"more steps than allowed");
  g=at(2);gate_ask(&g,2,5,hz,0,0,&p);gate_use(&g,2,5,&p);CHECK(!gate_ask(&g,3,1,hz,0,1,&q),"asks after the end");
  Gate shut=at(2);gate_ask(&shut,2,1,hz,0,1,&p);shut.open=0;CHECK(!gate_use(&shut,2,1,&p),"uses a permit after the end");
  /* every order of events within small limits: ask or use, 3 steps, 3 actions, 2 stored permits; at most one move per step, never without a permit issued for it */
  long seqs=0;int len=LEN,ops=3*3*2;long tot=1;for(int i=0;i<len;i++)tot*=ops;
  for(long s=0;s<tot;s++){Gate e;gate_init(&e,5);gate_open(&e,7);Permit st[1];int have=0,issued[3][3]={{0}},done[3]={0};long x=s;int broken=0;
    for(int i=0;i<len;i++){int op=x%ops;x/=ops;int step=op%3,act=(int[]){0,4,5}[op/3%3],use=op/9;
      if(!use){Permit t;if(gate_ask(&e,step,act,hz,0,1,&t)){st[0]=t;have=1;issued[step][op/3%3]=1;}}
      else if(have&&gate_use(&e,step,act,&st[0])){if(done[step]++||!issued[step][op/3%3])broken=1;for(int k=step+1;k<3;k++)if(done[k])broken=1;for(int k=0;k<step;k++)if(!done[k])broken=1;}}
    seqs++;if(broken){CHECK(0,"order of events");break;}}
  printf("%d checks, %d failed, %ld orders of events\n",n,bad,seqs);return bad;}
