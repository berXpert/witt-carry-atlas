#define main oldmain
#include "fast112.cpp"
#undef main
#include <set>
#include <iostream>
set<string>pre;
void walk(const H&h,string s){
 int i=s.size()+1;
 if(i>8){
 int j=0;while(j<K && h[i][j]%Q[i+1]==0)j++;
 assert(j<K && h[i][j]%Q[i]==0);
 cout<<s.substr(7)<<" "<<j<<endl;
 }
 for(int a=0;a<3;a++){
 auto t=s+to_string(a);
 if(pre.count(t))walk(step(h,i,a),t);
 }
}
int main(int argc,char**argv){
 int a=atoi(argv[1]);K=atoi(argv[2]);string s;N=0;
 while(cin>>s){s="2201000"+s;N=max(N,1+int(s.size()));for(int j=1;j<=s.size();j++)pre.insert(s.substr(0,j));}
 Q[0]=1;for(int i=1;i<30;i++)Q[i]=3*Q[i-1];assert(N<=28);M=Q[N+1];walk(start(a),"");
}
