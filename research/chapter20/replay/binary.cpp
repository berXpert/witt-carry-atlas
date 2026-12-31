#include <bits/stdc++.h>
using namespace std;
using B=__uint128_t;
B mask[81];int sel[81]; long long cnt;
inline int sizeb(B b){return __builtin_popcountll((uint64_t)b)+__builtin_popcountll((uint64_t)(b>>64));}
bool dfs(int i,int left,B *sets,int n,int step){
 if(n==0){for(int j=0;j<step;j++)cout<<sel[j]<<" ";cout<<endl;return true;}
 if(!left)return false;
 cnt++;
 for(int a=i;a<=81-left;a++){
  int z=0; B ns[42];bool ok=true;
  for(int j=0;j<n;j++){
   B p=sets[j]&mask[a],q=sets[j]^p;
   if(sizeb(p)>(1<<(left-1))||sizeb(q)>(1<<(left-1))){ok=false;break;}
   if(p&(p-1))ns[z++]=p;
   if(q&(q-1))ns[z++]=q;
  }
  sel[step]=a;
  if(ok&&dfs(a+1,left-1,ns,z,step+1))return true;
 }
 return false;
}
int main(){
 for(int a=0;a<81;a++){string s;cin>>s;for(int j=0;j<81;j++)if(s[2*j]=='1')mask[a]|=B(1)<<j;}
 B all=(B(1)<<81)-1;
 for(int n=7;n<=10;n++){cnt=0;cout<<n<<" "<<flush; if(dfs(2,n,&all,1,0))break;cout<<"none "<<cnt<<endl;}
}
