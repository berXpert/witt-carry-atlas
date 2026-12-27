#include "rows.hpp"
int order(const P& a){
    for(int i=1;i<=K;i++)if(a[i])return i;
    return K+1;
}
Req need(const State& a,int len){
    int d=order(a[0]);
    State z;
    shadow(a,d,z);
    int e=order(z[1]);
    Req q{};
    if(len==10){
        q[0]=min(d,324);
        if(d==324){
            q[1]=min(e,486);
            if(e==486)q=Req{434,758};
        }
        return q;
    }
    assert(d<=K);
    State t[3];
    children(a,d,t);
    q[0]=d;
    for(int b:{1,2}){
        int d2=order(t[b][0]);
        Req h=need(t[b],len+1);
        h[0]=max(h[0],min(d2,K));
        require(q,h,b,d,e,d2);
    }
    return q;
}
int main(){
    static_assert(K==758 && M==2187 && L==13);
    init();
    State a=start(),t[3];
    for(int i=0;i<132;i++){children(a,1,t);a=t[0];}
    Req q=need(a,0);
    State z;
    shadow(a,1,z);
    assert(order(a[0])==1 && order(z[1])>273);
    Req h{};
    do {
        h=q;
        require(q,h,0,1,273,1);
    } while(q!=h);
    cout<<"closed request";
    for(int x:q)cout<<" "<<x;
    cout<<endl;
    assert(q[1]>=273);
    children(a,1,t);
    State v;
    shadow(t[0],1,v);
    for(int j=0;j<L;j++)for(int k=1;k<=q[j];k++)
        assert(z[j][k]==v[j][k]);
    cout<<"shadow match 132 133"<<endl;
}
