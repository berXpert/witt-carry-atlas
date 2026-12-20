#include "fast.hpp"
long long countAt[20];int mx[20];string w;
void walk(const State &a, int n){
 int d=ord(a[0]);assert(d<=K);
 countAt[n]++;mx[n]=max(mx[n],d);
 if(n==11)return;
 State z[3];children(a,z);
 for(int b=0;b<3;b++)walk(z[b],n+1);
}
int main(){init(900);walk(start(),0);
 for(int i=0;i<=11;i++)cout<<i<<" "<<countAt[i]<<" "<<mx[i]<<endl;}
