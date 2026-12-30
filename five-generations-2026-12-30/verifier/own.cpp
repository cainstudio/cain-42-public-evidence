// Own search for the second count. Same published rules as indep.py; tables instead of arithmetic, std::vector + open hashing. Not derived from the maker's file.
#include <vector>
#include <array>
#include <cstdint>
#include <algorithm>
using S=std::array<uint16_t,8>; using V=std::vector<int>;
static std::vector<std::array<uint16_t,65536>> F(8),I(8);
static struct Init{Init(){for(int v=0;v<65536;v++){unsigned x=v;uint16_t r[8]={(uint16_t)(x<<1|x>>15),(uint16_t)(x<<5|x>>11),(uint16_t)(x+1),(uint16_t)(x^0x5A3C),(uint16_t)(3*x),(uint16_t)(x^x>>3),(uint16_t)(x^x<<7),(uint16_t)(x+3855)};
 for(int p=0;p<8;p++){F[p][v]=r[p];I[p][r[p]]=v;}}}} init;
struct Side{std::vector<S> st;std::vector<int> pa,op;size_t from=0;};
struct Map{std::vector<int64_t> t;uint64_t m;Map():t(1<<12,-1),m((1<<12)-1){} static uint64_t h(const S&s){uint64_t z=0;for(auto x:s)z=(z^x)*1099511628211ull;return z^z>>31;}};
extern "C" int own_search(const uint16_t*a,const uint16_t*b,int k,const int*len,const int*seq,int w,long budget,int*path,long*cost){
 Side d[2];S s,e;std::copy(a,a+8,s.begin());std::copy(b,b+8,e.begin());*cost=0;if(s==e)return 0;
 for(int i=0;i<2;i++){d[i].st.push_back(i?e:s);d[i].pa.push_back(-1);d[i].op.push_back(-1);}
 Map M;size_t n=0;auto get=[&](int64_t c)->S&{return d[c&1].st[c>>1];};
 auto grow=[&]{Map N;N.t.assign(M.t.size()*2,-1);N.m=N.t.size()-1;for(auto c:M.t)if(c>=0){uint64_t q=Map::h(get(c))&N.m;while(N.t[q]>=0)q=(q+1)&N.m;N.t[q]=c;}M=std::move(N);};
 auto put=[&](const S&x,int64_t c)->int64_t{if(n*2>M.t.size())grow();uint64_t q=Map::h(x)&M.m;while(M.t[q]>=0){if(get(M.t[q])==x)return M.t[q];q=(q+1)&M.m;}M.t[q]=c;n++;return -1;};
 put(s,0);put(e,1);
 while(true){int z=d[0].st.size()-d[0].from<=d[1].st.size()-d[1].from?0:1;if(d[z].from==d[z].st.size())z=1-z;size_t end=d[z].st.size();if(d[z].from==end)return -1;
  for(size_t i=d[z].from;i<end;i++)for(int o=0;o<k;o++){if(*cost+len[o]>budget)return -1;*cost+=len[o];S x=d[z].st[i];const int*q=seq+o*w;
    if(!z)for(int j=0;j<len[o];j++)for(auto&v:x)v=F[q[j]][v];else for(int j=len[o];j--;)for(auto&v:x)v=I[q[j]][v];
    int64_t me=(int64_t)d[z].st.size()*2+z,c=put(x,me);if(c<0){d[z].st.push_back(x);d[z].pa.push_back(i);d[z].op.push_back(o);continue;}
    if((c&1)==z)continue;
    int l=z?(int)(c>>1):(int)i,r=z?(int)i:(int)(c>>1);V p;if(!z)p.push_back(o);for(int y=l;y>0;y=d[0].pa[y])p.push_back(d[0].op[y]);std::reverse(p.begin(),p.end());
    if(z)p.push_back(o);for(int y=r;y>0;y=d[1].pa[y])p.push_back(d[1].op[y]);if(p.size()>512)return -9;std::copy(p.begin(),p.end(),path);return p.size();}
  d[z].from=end;}}
