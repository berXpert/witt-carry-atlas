// Check the two truncated polynomial comparisons at z=vh.
P mul3(const P& a,const P& b){
    P t(cap);
    for(int i=0;i<cap;i++)t[i]=(a[i]+b[i])%3;
    P ab=power(t,2,3),aa=power(a,2,3),bb=power(b,2,3);
    for(int i=0;i<cap;i++)ab[i]=(aa[i]+bb[i]+3-ab[i])%3;
    return ab;
}
void certify(const P& u,const State& s,string z,ostringstream& out){
    int r=ord(u);
    assert(r>0&&10*r<=cap);
    const P& x=s[0];
    State h=child(s,0);
    P y=h[0],v=child(h,0)[0];
    for(int i=0;i<cap;i++){
        y[i]=(y[i]+3-x[i])%3;
        v[i]=(v[i]+3-h[0][i])%3;
    }
    P xyz=mul3(mul3(x,y),h[0]);
    int j=0,k=0;
    for(;j<4*r;j++)if(y[j]!=(j%3?0:u[j/3]))break;
    for(;k<10*r;k++)if((v[k]+xyz[k])%3!=(k%3?0:h[0][k/3]))break;
    out<<z<<" "<<r<<" "<<ord(x)<<" "<<ord(y)<<" "<<j<<" "<<k<<"\n";
}
