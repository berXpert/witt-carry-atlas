#include <fstream>
#include <set>
#include <map>
#define main sparse_main
#include "sparse.cpp"
#undef main
bool passes(const string &w){
    row A{3-(w[0]-48)},B{w[0]-48};
    int x=A[0],j=w.size()/2;
    for(int i=0;i<j;i++){
        int a=w[2*i+1]-48,b=w[2*i+2]-48;
        int z=B[0]=(B[0]+3-a)%3;
        for(int h=i+1;h>=2;h--){
            B[h-1]=(B[h-1]+a*x*A[h-1])%3;
            A[h]=(A[h]+a*x*A[h-1]+b*z*B[h-1])%3;
        }
        A[1]=(A[1]+a+9-b*z*z)%3;
    }
    int s=B[0];if(!s) return false;
    int after=0;
    for(int i=j;i>=0;i--){
        int f=i?(s*B[i]+x*A[i])%3:0;
        if((s*A[i]+s*x*f+after)%3)return false;
        after=f;
    }
    return true;
}
