#include "smallrows.hpp"
int val(const State&a){for(int j=1;j<=K;j++)if(a[0][j])return j;return K+1;}
void check(const State&a,int i){
 if(i==10)cout<<val(a)<<"\n";
 if(i==11){cout<<val(a)<<"\n";return;}
 State t[3];children(a,val(a),t);
 if(i==5||i==7||i==10)check(t[0],i+1);
 else for(int b=1;b<=2;b++)check(t[b],i+1);
}
int main(){
 init(); State a=start();
 for(int i=0;i<=135;i++){
   check(a,0);
   State t[3];children(a,1,t);a=t[0];
 }
}
