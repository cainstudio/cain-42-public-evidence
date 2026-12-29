/* Directive 107, row W21 (a): a MADE-UP queue of jobs with unknown running times on four made-up machines. Simulation only.
   Value counts only if a job ends before its deadline. One job per machine; a stopped or crashed job starts again from zero. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <math.h>
#include <time.h>
#define NJ 160
#define NM 4
#define NK 6
typedef uint64_t u64;
static u64 mix(u64 x){x+=0x9e3779b97f4a7c15ULL;x=(x^(x>>30))*0xbf58476d1ce4e5b9ULL;x=(x^(x>>27))*0x94d049bb133111ebULL;return x^(x>>31);}
typedef struct{u64 s;}Rng;
static double ru(Rng*r){r->s=mix(r->s);return(double)(r->s>>11)/9007199254740992.0;}
static double rn(Rng*r){return sqrt(-2*log(1-ru(r)))*cos(6.283185307179586*ru(r));}
static double Phi(double z){return .5*erfc(-z/1.4142135623730951);}
typedef struct{double at,due,w,x,work,said;int k,mem;}Job;
typedef struct{Job j[NJ];int n;double sp[NM][2],change,crash[NM][3];int mem[NM];u64 seed;}World;
static World make(u64 seed,int fam){World w;memset(&w,0,sizeof w);w.seed=seed;Rng r={mix(mix(seed)^(u64)(fam+1))};double a[NK],b[NK],s[NK],lie[NK];
  for(int k=0;k<NK;k++){a[k]=.2+1.6*ru(&r);b[k]=.2+1.1*ru(&r);s[k]=(fam?.3:.15)+.6*ru(&r);lie[k]=-.8+1.2*ru(&r);}
  int mm[NM]={1,1,2,4};memcpy(w.mem,mm,sizeof mm);w.change=(.3+.4*ru(&r))*NJ;
  for(int m=0;m<NM;m++){w.sp[m][0]=.7+.6*ru(&r);w.sp[m][1]=w.sp[m][0];}int m=(int)(NM*ru(&r));w.sp[m][1]*=fam?.35:.5;           /* one machine slows down without notice */
  for(int i=0;i<NM;i++){double t=0;for(int c=0;c<3;c++)w.crash[i][c]=t+=(fam?60:120)*-log(1-ru(&r));}
  double t=0;w.n=NJ;for(int i=0;i<NJ;i++){Job*j=&w.j[i];double rush=fam&&i>NJ/2&&i<3*NJ/4?.35:1;t+=-log(1-ru(&r))*rush;j->at=t;j->k=(int)(NK*ru(&r));j->x=rn(&r);
    j->work=exp(a[j->k]+b[j->k]*j->x+s[j->k]*rn(&r));if(j->work>60)j->work=60;j->mem=ru(&r)<.6?1:ru(&r)<.6?2:4;double q=ru(&r);j->w=q<.6?1:q<.9?2:5;
    double typ=exp(a[j->k]+b[j->k]*j->x);j->due=t+typ*(1.2+3*ru(&r))+4*ru(&r);j->said=typ*exp(lie[j->k]+.3*rn(&r));}
  return w;}
static double wall(const World*w,int m,double t0,double work){            /* when does it end if nothing crashes */
  double s0=w->sp[m][0],s1=w->sp[m][1];if(t0>=w->change)return t0+work/s1;double d=(w->change-t0)*s0;return work<=d?t0+work/s0:w->change+(work-d)/s1;}
/* what the scheduler knows: a straight line for log time per kind of job (Bayes), and a factor per machine */
typedef struct{double A[NK][3],B[NK][2],ss[NK],n[NK],mf[NM],mn[NM];}Know;
static void know0(Know*q){memset(q,0,sizeof*q);for(int k=0;k<NK;k++){q->A[k][0]=.5;q->A[k][2]=2;q->B[k][0]=.5*1.;q->B[k][1]=2*.7;q->ss[k]=2*.3;q->n[k]=2;}}
static void guess(const Know*q,const Job*j,int m,int fac,double*mu,double*sd){const double*A=q->A[j->k],*B=q->B[j->k];double D=A[0]*A[2]-A[1]*A[1],b0=(A[2]*B[0]-A[1]*B[1])/D,b1=(A[0]*B[1]-A[1]*B[0])/D;
  double h=(A[2]-2*A[1]*j->x+A[0]*j->x*j->x)/D,v=q->ss[j->k]/q->n[j->k];*mu=b0+b1*j->x+(fac?q->mf[m]:0);*sd=sqrt(v*(1+h));}
static void learn(Know*q,const Job*j,int m,double took,double keep){double mu,sd;guess(q,j,m,1,&mu,&sd);double y=log(took),e=y-mu;
  q->mn[m]=q->mn[m]*keep+1;q->mf[m]+=e/(q->mn[m]+4);y-=q->mf[m];double*A=q->A[j->k];q->ss[j->k]+=e*e*(sd>0?1/(1+.0):1)*.8;q->n[j->k]++;A[0]++;A[1]+=j->x;A[2]+=j->x*j->x;q->B[j->k][0]+=y;q->B[j->k][1]+=y*j->x;}
/* a job cut off after s units took MORE than s: the unknown log time is replaced by its mean above log s, the scatter gets the matching share */
static void learn_cut(Know*q,const Job*j,int m,double s,double keep){double mu,sd;guess(q,j,m,1,&mu,&sd);if(s<=0||sd<=0)return;double z=(log(s)-mu)/sd;if(z<-2.5)return;   /* stopped long before it could end: tells nothing */
  double t=fmax(1-Phi(z),1e-6),h=exp(-z*z/2)/2.5066282746310002/t,e=sd*h,v=sd*sd*(1+z*h-h*h),y=mu+e;q->mn[m]=q->mn[m]*keep+1;q->mf[m]+=e/(q->mn[m]+4);y-=q->mf[m];double*A=q->A[j->k];q->ss[j->k]+=(e*e+fmax(v,0))*.8;q->n[j->k]++;A[0]++;A[1]+=j->x;A[2]+=j->x*j->x;q->B[j->k][0]+=y;q->B[j->k][1]+=y*j->x;}
/* rules. src: 0 what the sender says, 1 learned, 2 told the truth. stop: 0 never, 1 at the deadline, 2 when hopeless compared with what waits */
enum{RANDOM,FIFO,EDF,SHORT,WSHORT,ATC,CHANCE,PLAN};
typedef struct{int rule,src,fac,stop,reserve;double K,keep,cut,res,q;int blind;}Rule;   /* blind: learns only from finished jobs */   /* q: plans with this many errors above the expected log time */
typedef struct{double value,all,late,flow,waste,busy,done,stops,crash,cpu,ll,cover,nf;}Res;
static double prio(const World*w,const Rule*R,const Know*q,int i,int m,double t,double since,const double*keys){const Job*j=&w->j[i];double mu=0,sd=0,left=j->due-t,p;
  if(R->rule==RANDOM){return(double)(mix(w->seed^(u64)(i*7919+(int)(t*1000)))>>40);}if(R->rule==FIFO)return-j->at;if(R->rule==EDF)return-j->due;if(R->rule==PLAN){double all=wall(w,m,t-since,j->work)-(t-since);return t-since+all<=j->due?keys[i]*all/fmax(all-since,.05):-1;}
  if(R->src==0){mu=log(j->said);sd=0;}else if(R->src==1)guess(q,j,m,R->fac,&mu,&sd);else{mu=log(wall(w,m,t-since,j->work)-(t-since));sd=0;}
  if(R->rule==CHANCE&&sd>0){double z=(log(fmax(left+since,1e-6))-mu)/sd,done=since>0?Phi((log(since)-mu)/sd):0,P=(Phi(z)-done)/fmax(1-done,1e-9);if(left<=0||P<=0)return-1;
    double L=left+since,ex=exp(mu+sd*sd/2),up=(log(fmax(L,1e-6))-mu)/sd-sd,lo=since>0?Phi((log(since)-mu)/sd-sd):0;      /* mean of min(time, deadline), exact for a log-normal time that already runs for `since` */
    double e=(ex*(Phi(up)-lo)+L*(1-Phi(up+sd)))/fmax(1-done,1e-9)-since;
    return j->w*P/fmax(e,.05)*exp(-fmax(0,left-e)/(R->K*4));}
  p=fmax(exp(mu+(R->src==1?(R->q!=0?R->q*sd:sd*sd/2):0))-since,.05);
  if(R->rule==SHORT)return 1/p;if(R->rule==WSHORT)return j->w/p;
  if(left<=0||(R->stop&&left<p&&R->src==2))return-1;return j->w/p*exp(-fmax(0,left-p)/(R->K*4))*(left<p?.3:1);}
static Res sim(const World*w,const Rule*R,const double*keys){Res o;memset(&o,0,sizeof o);Know q;know0(&q);clock_t c0=clock();int state[NJ]={0},on[NM];double beg[NM],end[NM],freeat[NM]={0};int cr[NM]={0};for(int m=0;m<NM;m++)on[m]=-1;
  double t=0;int next=0,left=w->n;double tick=0;
  while(left>0){                                                             /* next event: arrival, end, crash, deadline of a running job, or a look every unit of time */
    double T=1e18;if(next<w->n)T=w->j[next].at;for(int m=0;m<NM;m++){if(on[m]>=0){if(end[m]<T)T=end[m];if(R->stop){double d=w->j[on[m]].due;if(d>=t&&d<T)T=d+1e-9;}}while(cr[m]<3&&w->crash[m][cr[m]]<t)cr[m]++;if(cr[m]<3&&on[m]>=0&&w->crash[m][cr[m]]<T)T=w->crash[m][cr[m]];if(freeat[m]>t&&freeat[m]<T)T=freeat[m];}
    if(R->stop>=2){tick=floor(t)+1;if(tick<T)T=tick;}if(T>1e17){break;}t=T;
    while(next<w->n&&w->j[next].at<=t){o.all+=w->j[next].w;state[next++]=1;}
    for(int m=0;m<NM;m++)if(on[m]>=0){int i=on[m];const Job*j=&w->j[i];
      if(end[m]<=t){o.busy+=end[m]-beg[m];if(end[m]<=j->due+1e-9)o.value+=j->w;else{o.late++;o.waste+=end[m]-beg[m];}o.flow+=end[m]-j->at;o.done++;
        learn(&q,j,m,end[m]-beg[m],R->keep);state[i]=2;on[m]=-1;left--;}
      else if(cr[m]<3&&w->crash[m][cr[m]]<=t){o.crash++;o.busy+=t-beg[m];o.waste+=t-beg[m];state[i]=1;on[m]=-1;cr[m]++;freeat[m]=t+2;}
      else if(R->stop&&t>j->due){if(!R->blind)learn_cut(&q,j,m,t-beg[m],R->keep);o.stops++;o.busy+=t-beg[m];o.waste+=t-beg[m];state[i]=3;on[m]=-1;left--;}}
    for(int i=0;i<next;i++)if(state[i]==1&&R->stop&&w->j[i].due<=t){state[i]=3;left--;}
    int again=0;fill:again=0;
    for(int g=0;g<NM;g++){double best=0;int bi=-1,bm=-1;                        /* best pair of waiting job and free machine */
      for(int m=0;m<NM;m++){if(on[m]>=0||freeat[m]>t)continue;for(int i=0;i<next;i++)if(state[i]==1&&w->j[i].mem<=w->mem[m]){double p=prio(w,R,&q,i,m,t,0,keys);if((R->rule>=ATC)&&p<=0)continue;
          if(R->reserve){int more=0;for(int k=0;k<NM;k++)more+=w->mem[k]<w->mem[m]&&w->mem[k]>=w->j[i].mem;if(more)p*=R->res;}
          if(bi<0||p>best){best=p;bi=i;bm=m;}}}
      if(bi<0)break;on[bm]=bi;state[bi]=4;beg[bm]=t;end[bm]=wall(w,bm,t,w->j[bi].work);double mu,sd;guess(&q,&w->j[bi],bm,1,&mu,&sd);double z=(log(end[bm]-t)-mu)/sd;o.ll+=.5*z*z+log(sd);o.cover+=fabs(z)<1.2816;o.nf++;}   /* judged on every job that is started, finished or not */
    if(R->stop==3)for(int m=0;m<NM;m++)if(on[m]>=0){double mu,sd;guess(&q,&w->j[on[m]],m,R->fac,&mu,&sd);if(t-beg[m]>R->cut*8*exp(mu)){int wait=0;for(int i=0;i<next;i++)wait+=state[i]==1&&w->j[i].mem<=w->mem[m];
          if(wait){if(!R->blind)learn_cut(&q,&w->j[on[m]],m,t-beg[m],R->keep);o.stops++;o.busy+=t-beg[m];o.waste+=t-beg[m];state[on[m]]=3;left--;on[m]=-1;again=1;}}}     /* usual rule: gives up a job that takes much longer than expected */
    if(again)goto fill;
    if(R->stop==2)for(int m=0;m<NM;m++)if(on[m]>=0&&t-beg[m]>.5){double now=prio(w,R,&q,on[m],m,t,t-beg[m],keys),best=0;int bi=-1;for(int i=0;i<next;i++)if(state[i]==1&&w->j[i].mem<=w->mem[m]){double p=prio(w,R,&q,i,m,t,0,keys);if(p>best){best=p;bi=i;}}
        if(bi>=0&&best*R->cut>fmax(now,0)){if(!R->blind)learn_cut(&q,&w->j[on[m]],m,t-beg[m],R->keep);o.stops++;o.busy+=t-beg[m];o.waste+=t-beg[m];state[on[m]]=1;on[m]=bi;state[bi]=4;beg[m]=t;end[m]=wall(w,m,t,w->j[bi].work);}}
    if(next>=w->n){int any=0;for(int m=0;m<NM;m++)any|=on[m]>=0||freeat[m]>t;if(!any){int wait=0;for(int i=0;i<w->n;i++)wait+=state[i]==1;if(!wait)break;if(R->rule>=ATC){double d=1e18;for(int i=0;i<w->n;i++)if(state[i]==1&&w->j[i].due>t&&w->j[i].due<d)d=w->j[i].due;if(d>1e17||R->stop<2){break;}}}}
  }
  o.value/=o.all;o.cpu=(double)(clock()-c0)/CLOCKS_PER_SEC;return o;}
/* yardstick: knows every time, crash and arrival, and improves its order by trying; a good plan, not proven to be the best */
static Res full(const World*w,int tries){double k[NJ],c[NJ];Rng r={w->seed^77};Rule R={PLAN,2,0,2,0,1,1,.8,1};for(int i=0;i<w->n;i++)k[i]=w->j[i].w/w->j[i].work*10;Res b=sim(w,&R,k);
  for(int n=0;n<tries;n++){memcpy(c,k,sizeof c);int m=1+(int)(4*ru(&r));for(int i=0;i<m;i++){int j=(int)(w->n*ru(&r));c[j]*=exp(1.5*rn(&r));}Res x=sim(w,&R,c);if(x.value>=b.value){b=x;memcpy(k,c,sizeof k);}}return b;}
static struct{const char*n;Rule r;}L[]={
 {"chance",{RANDOM,0,0,0,0,1,1,0,1}},{"first come",{FIFO,0,0,0,0,1,1,0,1}},{"earliest deadline",{EDF,0,0,0,0,1,1,0,1}},{"shortest as said",{SHORT,0,0,0,0,1,1,0,1}},
 {"first come, stops late",{FIFO,0,0,1,0,1,1,0,1}},{"earliest deadline, stops late",{EDF,0,0,1,0,1,1,0,1}},{"value per time as said",{WSHORT,0,0,1,0,1,1,0,1}},
 {"value per time learned",{WSHORT,1,0,1,0,1,1,0,1}},{"textbook ATC as said",{ATC,0,0,1,0,2,1,0,1}},{"textbook ATC learned",{ATC,1,0,1,0,2,1,0,1}},
 {"S2 learns machines too",{ATC,1,1,1,0,2,.9,0,1}},{"S3 weighs the chance",{CHANCE,1,1,1,0,2,.9,0,1}},{"S4 keeps big machine free",{CHANCE,1,1,1,1,2,.9,0,.5}},{"S5 stops the hopeless",{CHANCE,1,1,2,1,2,.9,.5,.5}},
 {"ATC, cautious times",{ATC,1,1,1,0,2,.9,0,1,1}},{"ATC, gives up slow jobs",{ATC,1,1,3,0,2,.9,.4,1,0}},{"ATC, keeps big free, gives up",{ATC,1,1,3,1,2,.9,.4,.5,.3}},
 {"ATC, switches jobs",{ATC,1,1,2,0,2,.9,.5,1,0}},{"ATC, all of it",{ATC,1,1,2,1,2,.9,.5,.5,.5}},
 {"ATC, finished only",{ATC,1,0,1,0,2,1,0,1,0,1}},{"all of it, finished only",{ATC,1,1,2,1,2,.9,.5,.5,.5,1}},
 {"told the times",{ATC,2,0,1,1,2,1,0,.5,0}},{"told the times, swaps",{ATC,2,0,2,1,2,1,.5,.5,0}}};
#define NL (int)(sizeof L/sizeof*L)
int main(int c,char**v){if(c<5){fprintf(stderr,"rows SEED FROM TO [tries of the full plan] | rule SEED FROM TO FAM rule src fac stop reserve K keep cut res\n");return 2;}u64 ex=strtoull(v[2],0,0);int a=atoi(v[3]),b=atoi(v[4]);
  if(!strcmp(v[1],"tune")){int k=atoi(v[5]),n=48;Rule P[48];double sc[48]={0};Rng r={mix(ex)};int done=0;for(int i=0;i<n;i++){P[i]=L[k].r;if(i){P[i].K=.3*pow(30,ru(&r));P[i].keep=1-.3*ru(&r);P[i].cut=.05+.95*ru(&r);P[i].res=.1+.9*ru(&r);if(P[i].q!=0)P[i].q=-1+3*ru(&r);}}
    for(int round=0;round<3;round++){int m=a+(b-a)*(1<<2*round)/2;for(int i=0;i<n;i++)for(int u=done;u<done+m;u++){World w=make(mix(ex^99)^mix((u64)u+1),0);sc[i]+=sim(&w,&P[i],0).value;}done+=m;
      for(int i=0;i<n;i++)for(int j=i+1;j<n;j++)if(sc[j]>sc[i]){double x=sc[i];sc[i]=sc[j];sc[j]=x;Rule y=P[i];P[i]=P[j];P[j]=y;}if(round<2)n/=4;}
    printf("%d %.4f %.4f %.4f %.4f %.4f %.4f %s\n",k,sc[0]/done,P[0].K,P[0].keep,P[0].cut,P[0].res,P[0].q,L[k].n);return 0;}
  if(!strcmp(v[1],"rule")){Rule R={atoi(v[6]),atoi(v[7]),atoi(v[8]),atoi(v[9]),atoi(v[10]),atof(v[11]),atof(v[12]),atof(v[13]),atof(v[14])};double s=0;for(int i=a;i<b;i++){World w=make(mix(ex)^mix((u64)i+1),atoi(v[5]));s+=sim(&w,&R,0).value;}printf("%.6f\n",s/(b-a));return 0;}
  int tries=c>5?atoi(v[5]):600;if(c>6){FILE*f=fopen(v[6],"r");int k;double q,x[5];char line[200];while(f&&fgets(line,200,f))if(sscanf(line,"%d %lf %lf %lf %lf %lf %lf",&k,&q,x,x+1,x+2,x+3,x+4)==7&&k>=0&&k<NL){L[k].r.K=x[0];L[k].r.keep=x[1];L[k].r.cut=x[2];L[k].r.res=x[3];L[k].r.q=x[4];}if(f)fclose(f);}for(int fam=0;fam<2;fam++)for(int i=a;i<b;i++){World w=make(mix(ex)^mix((u64)i+1),fam);for(int k=0;k<=NL;k++){Res o;if(k<NL)o=sim(&w,&L[k].r,0);else o=full(&w,tries);
      printf("%d|%s|%d|%.5f|%.1f|%.3f|%.3f|%.4f|%.0f|%.0f|%.0f|%.6f|%.3f|%.3f\n",fam,k<NL?L[k].n:"full plan",i,o.value,o.late,o.flow/fmax(o.done,1),o.busy,o.waste/fmax(o.busy,1e-9),o.done,o.stops,o.crash,o.cpu,o.ll/fmax(o.nf,1),o.cover/fmax(o.nf,1));}}
  return 0;}
