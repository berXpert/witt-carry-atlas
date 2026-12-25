// Check the corrected transfer seed C - A^3 + A^5 on the two short pairs.
#define main old_main
#include "../horizon/path.cpp"
#undef main
using State=vector<P>;
State advanceRow(const State& s,int b){
    P y=s[0];y[0]=b;
    State h;
    for(size_t j=1;j<s.size();j++){
        U mod=p3[j+1];
        y=power(y,3,mod);
        P z(cap);
        for(int i=1;i<cap;i++){
            U v=s[j][i]+mod-y[i];
            assert(v%3==0);
            z[i]=v%mod/3;
        }
        h.push_back(move(z));
    }
    return h;
}
P mul(const P& x,const P& y){
    P t(cap);
    for(int i=0;i<cap;i++)t[i]=(x[i]+y[i])%3;
    P a=power(x,2,3),b=power(y,2,3),c=power(t,2,3);
    for(int i=0;i<cap;i++)t[i]=(a[i]+b[i]+3-c[i])%3;
    return t;
}
int main(){
    cap=31000;
    for(int i=1;i<=24;i++)p3[i]=3*p3[i-1];
    State init;
    P y{1,1};
    for(int i=1;i<=20;i++){
        U mod=p3[i+1];
        y=power(y,3,mod);
        P f(cap);
        for(int j=1;j<cap && U(j)<p3[i];j++){
            assert(y[j]%3==0);
            f[j]=(mod-y[j])%mod/3;
        }
        init.push_back(move(f));
    }
    string w;
    while(cin>>w){
        assert(w.size()==17);
        State s=init;
        for(char c:w)s=advanceRow(s,c-'0');
        State h=advanceRow(s,0);
        P a=s[0],b=h[0],v=advanceRow(h,0)[0];
        for(int i=0;i<cap;i++){
            b[i]=(b[i]+3-a[i])%3;
            v[i]=(v[i]+3-h[0][i])%3;
        }
        P abc=mul(mul(a,b),h[0]),cube=power(a,3,3),fifth=mul(cube,power(a,2,3));
        int i=0;
        while(i<cap&&(v[i]+abc[i]+3-cube[i]+fifth[i])%3==0)++i;
        cout<<w<<" "<<ord(a)<<" "<<ord(b)<<" "<<i<<endl;
    }
}
