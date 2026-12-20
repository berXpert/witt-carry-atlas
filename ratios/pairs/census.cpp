#define EX 6
#include "rows.hpp"
int ord(const P&a){int i=1;while(i<=K&&!a[i])++i;return i;}
string w;
int mx,mg,bigs,tot,units,old,cmpd,nt;
map<pair<int,int>,pair<array<int,4>,string>> fam;
map<pair<string,string>,pair<int,string>> links;
string id(int d,int e){
 if(e*e>3*d*d)tie(d,e)=make_pair(e,3*d);
 int g=gcd(d,e); return to_string(e/g)+"/"+to_string(d/g);
}
void walk(const State&a,int left,int d0=1,int e0=0,int gap=0,int t=0,int td=0,int te=0,string last="",int pos=0){
 ++tot;int d=ord(a[0]),e=ord(a[1]);
 if(w.size()&&w.back()!='0'){
    ++units;
    if(gap){
        td=te=0;
        if(d0<e0&&3*e0<4*d0){td=2*d0;te=3*e0;}
        if(gap>1)td=te=0;
    }else if(td)tie(td,te)=make_pair(te,3*td);
    if(2*d<=K){++cmpd;assert(bool(td)==(2*e>3*d&&e<2*d));}
    if(td){
       ++nt;
       assert(d==min(K+1,td)&&e==min(K+1,te));
       int i=td,j=te;bool high=j*j>3*i*i;
       if(high)tie(i,j)=make_pair(j,3*i);
       int g=gcd(i,j);auto &[stats,ex]=fam[{j/g,i/g}];stats[high]++;if(gap)stats[2]++;if(2*td<=K){++stats[3];++old;}
       if(ex.empty()||w.size()<ex.size())ex=w;
       auto now=id(td,te);
       if(last!=""&&now!=last){
         auto &[num,s]=links[{last,now}];++num;
         if(s.empty()||w.size()+1<s.size())s=w.substr(0,pos)+"+"+w.substr(pos);
       }
       last=now;pos=w.size();
    }
    gap=0;d0=d;e0=e;
    if(left>=2){
        mx=max(mx,d);
        if(3*d>2*K){++bigs;if(bigs<10)cerr<<"big: "<<w<<" "<<d<<" "<<e<<"\n";}
        assert(d<=K && (e<=K || 3*d<=2*K));
    }
    if(!left)return;
 }else{
    if(!left)return;
    if(gap==1&&d0==e0&&left>=2){mg=max(mg,d*100000/d0);assert(2*d<3*d0);}
 }
 State t3[3];children(a,d,t3);
 for(int b=0;b<3;b++){
   w+=char(48+b);
   walk(t3[b],left-1,d0,e0,gap+(b==0),t,td,te,last,pos);
   w.pop_back();
 }
}
int main(){init();walk(start(),12);
 cout<<"total "<<tot<<" ending-unit "<<units<<" trapped "<<nt<<" families "<<fam.size()<<" cutoff "<<cmpd<<" "<<old<<" max "<<mx<<" maxjump "<<mg<<" bigs "<<bigs<<"\n";
 for(auto [k,v]:fam)cout<<k.first<<"/"<<k.second<<" "<<v.first[0]<<" "<<v.first[1]<<" "<<v.first[2]<<" "<<v.first[3]<<" "<<v.second<<"\n";
 for(auto [p,v]:links)cout<<p.first<<" -> "<<p.second<<" "<<v.first<<" "<<v.second<<"\n";}
