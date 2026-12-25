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
