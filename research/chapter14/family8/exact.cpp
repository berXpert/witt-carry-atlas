// C++17. Count prime-trace calls, never extrapolate time from the count.
#include <algorithm>
#include <cmath>
#include <cstdint>
#include <iostream>
#include <string>
#include <vector>
using namespace std;
using I=int64_t;
int main(){
 const I N=1183119250257LL, B=1087712, cutoff=3000;
 if(B*B>N||(B+1)*(B+1)<=N) return 1;
 // Count primes on all integers x<=B and all quotients floor(N/i), i<=B.
 // Before p, survivors are primes <p or integers >=2 with no prime divisor <p.
 // Remove p times survivors >=p. Process x descending so reads are prior counts.
 vector<I> a(B+1),b(B+1);
 for(I j=1;j<=B;j++){a[j]=j-1;b[j]=N/j-1;}
 for(I p=2;p<=B;p++){
   if(a[p]==a[p-1])continue;
   I c=a[p-1],lim=min(B,N/(p*p));
   for(I j=1;j<=lim;j++){
     I t=j*p;
     b[j]-=(t<=B?b[t]:a[N/t])-c;
   }
   for(I j=B;j>=p*p;j--)a[j]-=a[j/p]-c;
 }
 if(a[1000000]!=78498 || a[3000]!=430) return 2;
 cout<<"K "<<N<<" sqrt "<<B<<" pi(root) "<<a[B]<<" pi(K) "<<b[1]<<"\n";
 // Every cofactor m<=B uses small primes only. For p<=3000, compute
 // traces by summing the quadratic character of the integral cubic.
 // Eliminate m whenever a prime power with EXACT exponent gives zero.
 vector<bool> zero(B+1,false);
 for(I p=2;p<=cutoff;p++){
   if(a[p]==a[p-1]||p==3) continue;
   I tr=0;
   if(p==2)tr=-1;
   else if(p==13||p==227)tr=1;
   else{
     vector<int> L(p,-1);L[0]=0;
     for(I j=1;j<p;j++)L[j*j%p]=1;
     for(I x=0;x<p;x++)tr-=L[((x*x-2030715*x+1025324429728LL)%p)*x%p];
     if(tr*tr>4*p)return 3;
   }
   I prev=1,cur=tr;
   for(I d=p;d<=B;d*=p){
      if(!cur) for(I j=d;j<=B;j+=d) if((j/d)%p)zero[j]=true;
      I next=tr*cur-((p==2||p==13||p==227)?0:p*prev);
      prev=cur;cur=next;
   }
 }
 // Independently generated nonzero unit cofactors from PARI ellan.
 string mask;
 if(!(cin>>mask) || mask.size()!=B || mask.find_first_not_of("01")!=string::npos) return 4;
 I lower=a[B],upper=a[B],exact=a[B],live=0;
 for(I m=1;m<=B;m++){
   bool active=mask[m-1]=='1';
   if((active && (!(m%3)||zero[m])) || (m<=cutoff && active!=bool(m%3&&!zero[m]))) return 5;
   if(active){live++;exact+=b[m]-a[B];}
   if(m%3&&!zero[m]){
     upper+=b[m]-a[B];
     if(m<=cutoff)lower+=b[m]-a[B];
   }
   if(m==2||m==8||m==32||m==128||m==256||m==1024||m==2048){
     I cap=b[m],cnt=cap;
     for(I i=1;i<m;i++) if(mask[i-1]=='1')cnt+=b[i]-cap;
     cout<<"cache through K/"<<m<<" trace values="<<cap<<" payload bytes="<<cap*4<<" calls="<<cnt<<"\n";
   }
 }
 cout<<"active "<<live<<" exact baseline "<<exact<<"\n";
 cout<<"baseline lower "<<lower<<" upper "<<upper<<"\n";
}
