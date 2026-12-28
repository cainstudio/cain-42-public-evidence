/* Online bin packing. table[item*(cap+1)+room] = priority of putting item into a bin with that much room; room==cap is a new bin.
   Bins with equal room are the same. Returns bins used; *early counts new bins opened although an old one had room. */
#include <math.h>
int pack(const double *t, const int *items, int n, int cap, int *early){
  int count[2048]={0}, bins=0; *early=0;
  for(int i=0;i<n;i++){ int s=items[i], best=-1; double b=-INFINITY; int fits=0;
    const double *row=t+(long)s*(cap+1);
    for(int r=s;r<=cap;r++){ if(r<cap&&!count[r])continue; if(r<cap)fits=1; double v=row[r]; if(best<0||v>b){b=v;best=r;} }
    if(best==cap){bins++; if(fits)(*early)++;} else count[best]--;
    if(best-s<cap) count[best-s]++; }
  return bins; }
