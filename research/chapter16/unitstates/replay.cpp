// Four-sign test. All ghost arithmetic stops at the supplied prefix.
#define main scan_main
#include "../ancestry/scan.cpp"
#undef main
P cube(const P& a){
    P x(cap);
    for(int i=0;3*i<cap;++i)x[3*i]=a[i];
    return x;
}
P prod(const P& a,const P& b){
    P s(cap);
    for(int i=0;i<cap;++i)s[i]=(a[i]+b[i])%3;
    P aa=power(a,2,3),bb=power(b,2,3),ss=power(s,2,3);
    for(int i=0;i<cap;++i)s[i]=(aa[i]+bb[i]+3-ss[i])%3;
    return s;
}
pair<P,P> step(P a,P b,int p,int q){
    a.resize(cap); b.resize(cap);
    P a2=power(a,2,3),x(cap);
    for(int i=0;i<cap;i++)x[i]=(b[i]+(3-p)*a2[i])%3;
    P a3=cube(a),a4=power(a2,2,3),a5=prod(a3,a2);
    P x2=power(x,2,3),x3=cube(x),x4=power(x2,2,3);
    for(int i=0;i<cap;i++){
        a[i]=(a3[i]+p*a4[i]+a5[i]+(3-q)*x2[i])%3;
        b[i]=(x3[i]+q*x4[i])%3;
    }
    return {a,b};
}
int main(){
    for(int j=1;j<18;j++)p3[j]=3*p3[j-1];
    string v,t;
    int d;
    while(cin>>v>>d>>t){
        assert(v.size()==13);
        cap=4*d;
        State st;
        P y{1,1};
        for(int j=1;j<=15;j++){
            int mod=p3[j+1];
            y=power(y,3,mod);
            P f(cap);
            for(int i=1;i<min(cap,p3[j]);i++)f[i]=(mod-y[i])%mod/3;
            st.push_back(move(f));
        }
        for(char c:v)st=child(st,c-'0');
        P a=st[0],b=child(st,0)[0];
        for(int i=0;i<cap;i++)b[i]=(b[i]+3-a[i])%3;
        assert(ord(a)==d&&(!ord(b)||ord(b)>=2*d));
        for(unsigned j=0;j<t.size();j+=4){
            string z=t.substr(j,4);
            cap=9*d;
            auto [u,h]=step(a,b,z[0]-'0',z[1]-'0');
            cap=24*d;
            auto [w,k]=step(u,h,z[2]-'0',z[3]-'0');
            P s=power(w,2,3);
            cout<<v+z;
            for(int c:{1,2}){
                int i=0;
                while(i<cap&&(k[i]+(3-c)*s[i])%3==0)i++;
                cout<<" "<<i;
            }
            cout<<"\n";
        }
    }
}
