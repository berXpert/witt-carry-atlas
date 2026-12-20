#define EX 6
#include "rows.hpp"
long long words,eligible,hits,other,fail;
int order(const P& a){int i=1;while(i<=K&&!a[i])i++;return i;}
void scan(const State&a,int left){
 int d=order(a[0]), y=order(a[1]), z=order(a[2]);
 ++words;
 if(3*d<=K){
    ++eligible;
    if(y==2*d){
        ++hits;
        if(z!=3*d) ++other;
        if(4*d<=K && z==4*d && (a[2][z]+a[1][y])%M==0) ++fail;
    }
 }
 if(left){
    State t[3];children(a,d,t);
    for(auto& child:t)scan(child,left-1);
 }
}
int main(){init();scan(start(),12);
 cout<<words<<" words, "<<eligible<<" with d<=243, "<<hits<<" ties, "<<other<<" without 3d reset, "<<fail<<" potential double cancellations\n";
}
