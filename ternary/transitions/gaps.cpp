#define EX 6
#include "rows.hpp"
int ord(const P& a){int i=1;while(i<=K&&!a[i])i++;return i;}
string w;
long long all,ok,nt,t1,t2,t3,quick,repeated,powers,zeros,forced;
map<pair<int,int>,pair<long long,string>> ratios;
map<string,int> classes;
map<string,string> examples;
void note(string s){++classes[s];if(!examples.count(s)||w.size()<examples[s].size())examples[s]=w;}
int delta(const State&a,int j){int f=1;while(f<=K&&a[j+2][f]==(f%3?0:a[j][f/3]))++f;return f;}
void check(const State&a,int left){
 ++all;int d=ord(a[0]),e=ord(a[1]);
 bool valid=w.size()&&w.back()!='0'&&2*d<=K;
 bool trap=valid&&2*e>3*d&&e<2*d;
 if(valid)++ok;
 if(trap){
    ++nt;
    int g=gcd(d,e);auto &r=ratios[{d/g,e/g}];r.first++;
    if(r.second.empty()||w.size()<r.second.size())r.second=w;
    if(3*d<=K){
        ++t1;assert(ord(a[2])==3*d&&a[2][3*d]==a[0][d]);
    }
    if(3*e<=K){
        ++t2;assert(ord(a[3])==3*e&&a[3][3*e]==a[1][e]);
        assert(delta(a,0)>3*e-2*d);
    }
    if(6*d<=K)++t3;
 }
 if(!left&&!(trap&&3*d<=K))return;
 State t[3];children(a,d,t);
 if(valid&&left){
    int q=ord(t[0][0]);
    if(e<=d&&q>d)note(q*2>=3*d?"big-rise":"rise");
    if(e==d)note("equal");
 }
 if(trap&&3*d<=K){
    for(int b:{1,2}){assert(ord(t[b][0])==e&&ord(t[b][1])==3*d);++powers;}
    assert(ord(t[0][0])==d);
    int u=1;while(u<=K&&t[0][0][u]==a[0][u])++u;
    assert(u==e);
    State z[3];children(t[0],d,z);
    int i=1;while(i<=K&&z[0][0][i]==t[0][0][i])++i;
    assert(i==3*d);++zeros;
    if(6*d<=K){
      State more[3];children(z[0],d,more);
      for(int b:{1,2}){
        for(int gap:{1,2}){
         State &y=gap==1?z[b]:more[b];
         assert(ord(y[0])==2*d&&ord(y[1])==4*d&&y[1][4*d]==b*S);
         State end[3];children(y,2*d,end);
         assert(ord(end[3-b][0])==4*d);
         int out=ord(end[b][0]);
         assert(out>4*d);assert(ord(end[b][1])==6*d);
         if(gap==1){++quick;assert(out==3*e);}
         else {++repeated;assert(out==5*d);}
        }
      }
      ++forced;
      if(3*e==5*d)note(a[0][d]==a[1][e]?"resonant-match":"resonant-opposite");
      else note(3*e<5*d?"low":"high");
    }
 }
 if(!left)return;
 for(int b=0;b<3;b++){w+=char(48+b);check(t[b],left-1);w.pop_back();}
}
int main(int argc,char**argv){init();int depth=argc>1?atoi(argv[1]):12;check(start(),depth);
 cout<<"examined "<<all<<" valid "<<ok<<" trapped "<<nt<<" 3d "<<t1<<" 3e "<<t2<<" 6d "<<t3<<"\n";
 cout<<"depth <= "<<depth<<" unit checks "<<powers<<" zeros "<<zeros<<" gap bases "<<forced<<" short "<<quick<<" long "<<repeated<<"\n";
 for(auto &[s,t]:classes)cout<<s<<" "<<t<<" "<<examples[s]<<"\n";
 for(auto &[k,v]:ratios)cout<<k.second<<"/"<<k.first<<" "<<v.first<<" "<<v.second<<"\n";
}
