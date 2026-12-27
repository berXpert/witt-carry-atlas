#include <array>
#include <iostream>
#include <string>
using namespace std;
using row=array<int,32>;
unsigned long long cnt=0,ties=0,silent=0;
void walk(string &w,int j,int goal,const row&A,const row&B){
 int x=A[0];
 if(j==goal){
   cnt++;
   int s=B[0]; if(!s)return;
   ties++;
   int after=0;
   for(int i=j;i>=0;i--){
     int f=i?(s*B[i]+x*A[i])%3:0;
     if((s*A[i]+s*x*f+after)%3)return;
     after=f;
   }
   silent++;cout<<w<<'\n';return;
 }
 for(int a:{1,2}){
   row Q{};
   int z=Q[0]=(B[0]+3-a)%3;
   for(int i=1;i<=j;i++) Q[i]=(B[i]+a*x*A[i])%3;
   for(int b:{1,2}){
     row P{};
     P[0]=x; P[1]=(A[1]+a+9-b*z*z)%3;
     for(int i=2;i<=j+1;i++)P[i]=(A[i]+a*x*A[i-1]+b*z*Q[i-1])%3;
     w.push_back('0'+a);w.push_back('0'+b);
     walk(w,j+1,goal,P,Q);w.resize(w.size()-2);
   }
 }
}
int main(int argc,char**argv){
 int j=stoi(argv[1]);
 for(int c:{1,2}){
   string w=to_string(c);walk(w,0,j,row{3-c},row{c});
 }
 cerr<<j<<" words "<<cnt<<" ties "<<ties<<" silent "<<silent<<"\n";
 return 0;
}
