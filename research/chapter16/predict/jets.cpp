// Evaluate only prefix polynomials A,B below 3d. No continuation data read.
#define main census_main
#include "../ancestry/scan.cpp"
#undef main

P mul(const P& a,const P& b){
    P t(cap);
    for(int i=0;i<cap;++i)t[i]=(a[i]+b[i])%3;
    P ab=power(t,2,3),aa=power(a,2,3),bb=power(b,2,3);
    for(int i=0;i<cap;++i)ab[i]=(aa[i]+bb[i]+3-ab[i])%3;
    return ab;
}
P frob(const P& a){
    P y(cap);
    for(int j=0;3*j<cap;j++)y[3*j]=a[j];
    return y;
}
void forecast(string w,int d,int limit){
    cap=3*d;
    State s; P y{1,1};
    for(int i=1;i<=(int)w.size()+2;i++){
        int mod=p3[i+1];
        y=power(y,3,mod);
        P f(cap);
        for(int j=1;j<min(cap,p3[i]);j++){
            assert(y[j]%3==0);
            f[j]=(mod-y[j])%mod/3;
        }
        s.push_back(move(f));
    }
    for(char x:w) s=child(s,x-'0');
    P a=s[0],b=child(s,0)[0];
    for(int j=0;j<cap;j++)b[j]=(b[j]+3-a[j])%3;
    assert(ord(a)==d && (!ord(b)||ord(b)>=2*d));
    cap=limit;
    a.resize(cap); b.resize(cap);
    P a2=power(a,2,3),a3=frob(a),a6=frob(a2),a7=mul(a6,a),b3=frob(b);
    for(int i:{1,2}){
        P x(cap);
        for(int j=0;j<cap;j++) x[j]=(b[j]+6-i*a2[j])%3;
        int sign=x[2*d];
        if(!sign)continue;
        P prod=mul(power(x,2,3),a3);
        for(int k:{1,2}){
            int j=6*d;
            while(j<cap && (int(b3[j])-(i+sign)*int(a6[j])+sign*i*int(a7[j])-sign*k*int(prod[j]))%3==0) j++;
            cout<<w<<i<<k<<" "<<sign<<" "<<j<<" "<<cap<<"\n";
        }
    }
}
int main(){
    for(int j=1;j<18;j++) p3[j]=3*p3[j-1];
    string w; int d,l;
    while(cin>>w>>d>>l){
        assert(w.size()<=13 && d>0 && 6*d<l && l<=8*d);
        forecast(w,d,l);
    }
}
