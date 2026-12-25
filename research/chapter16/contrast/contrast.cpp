// Normalized contact orders. Uses residual-ghost arithmetic from horizon/path.cpp.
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
P sum(const P& a,const P& b,int sign=1){
    P r(cap);
    for(int i=0;i<cap;i++)r[i]=(a[i]+9+sign*b[i])%3;
    return r;
}
int main(int argc,char**argv){
    cap=stoi(argv[1]);
    for(int i=1;i<=24;i++)p3[i]=3*p3[i-1];
    string w;
    int mode,b;
    while(cin>>w>>mode>>b){
        assert(w.size()<=14&&cap<=6000);
        State s;
        P y{1,1};
        for(int i=1;i<=(int)w.size()+2;i++){
            U mod=p3[i+1];
            y=power(y,3,mod);
            P f(cap);
            for(int j=1;j<cap && U(j)<p3[i];j++){
                assert(y[j]%3==0);
                f[j]=(mod-y[j])%mod/3;
            }
            s.push_back(move(f));
        }
        for(char c:w)s=advanceRow(s,c-'0');
        P a=s[0],h=advanceRow(s,0)[0],z=sum(h,a,-1);
        int d=ord(a),e=ord(z);
        assert(d>0 && 4*d<cap);
        cout<<w<<" "<<d<<" "<<e;
        if(mode==0)z=sum(z,power(a,3,3),-1);
        if(mode==2)z=sum(z,power(a,2,3),-b);
        int f=ord(z);
        cout<<" "<<f;
        int n=mode==0?11:mode==1?5:9;
        if(f>0 && (mode==2?5:3)*f==n*d){
            P x(cap),y(cap);
            for(int k=0;k<=d;k++){
                x[k]=a[k+d];
                y[k]=z[k+f];
            }
            auto cube=[](const P& v){return power(v,3,3);};
            auto fifth=[&](const P& v){return mul(power(v,2,3),cube(v));};
            P t;
            if(mode==0)t=sum(cube(y),mul(power(x,2,3),cube(cube(x))),-1);
            if(mode==1)t=sum(cube(y),fifth(x));
            if(mode==2)t=sum(fifth(y),cube(cube(x)));
            int j=0;
            while(j<=d&&!t[j])++j;
            cout<<" "<<j;
        }else cout<<" -1";
        cout<<endl;
    }
}
