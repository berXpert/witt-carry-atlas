// Specialize the odd Robert product in the quadratic residue field.
// Input is the rational (real) point T0, torsion generator is i*T0.
#include <cassert>
#include <cstdint>
#include <iostream>
#include <vector>
using namespace std;
using U = uint64_t;
U p, reciprocal;

// All inputs below are < 2*p^2, p < 2^31. The reciprocal estimate
// undercounts the quotient by at most one.
U reduce_mod(U n) {
    U t = n - U((__uint128_t(n) * reciprocal) >> 64) * p;
    return t >= p ? t-p : t;
}
struct F {
    U a,b;
    F(U x=0,U y=0): a(x), b(y) {}
    F bar() const { return {a, b ? p-b : 0}; }
    F operator+(F z) const { return {reduce_mod(a+z.a), reduce_mod(b+z.b)}; }
    F operator-(F z) const { return {reduce_mod(a+p-z.a),reduce_mod(b+p-z.b)}; }
    F operator*(F z) const {
        return {reduce_mod(a*z.a+(p-b)*z.b), reduce_mod(a*z.b+b*z.a)};
    }
    bool operator==(F z) const { return a==z.a && b==z.b; }
    F pow(U n) const {
        F v=1, t=*this;
        for (; n; n/=2,t=t*t) if (n%2) v=v*t;
        return v;
    }
    F operator/(F z) const {
        U d=reduce_mod(z.a*z.a+z.b*z.b);
        assert(d);
        return *this*z.bar()*F(d).pow(p-2);
    }
};
struct Point { F x,y; };
Point read_point() {
    U x,y;
    cin>>x>>y;
    F u=x,v=y;
    assert(cin && x<p && y<p && v*v==u*(u*u-F(1156%p)));
    return {u,v};
}
F eval(const vector<U>& c,F x) {
    F t;
    for (auto it=c.rbegin();it!=c.rend();++it) {
        t=t*x+F(*it);
    }
    return t;
}

int main() {
    U m;
    cin>>p>>m;
    assert(cin && 3<p && p<(1u<<31) && p%4==3 && m>=3 && (p+1)%(3*m)==0);
    reciprocal=UINT64_MAX/p;
    U n=3*m, half=n/2;
    vector<U> f(257),g(254);
    for(auto& z:f) cin>>z;
    for(auto& z:g) cin>>z;
    vector<Point> multiples(half+1);
    for (U a=1;a<=half;++a) multiples[a]=read_point();
    // Table of -ell(t)/t for t=norm(a+ib) modulo 3m.
    vector<U> weight(n,m);
    U t=1, inv=1;
    for(U j=0;j<m;++j) {
        weight[t]=(m-j)*inv%m;
        weight[n-t]=j*inv%m;
        t=t*4%n;
        inv=inv*((n+1)%4==0 ? (n+1)/4 : (3*n+1)/4)%n;
        assert(t*inv%n==1);
    }
    F num=1,den=1;
    U count=0;
    for(U a=1;a<=half;++a) {
        Point A=multiples[a];
        F x0=F(0)-A.x,y0=F(0,A.y.a);
        for(U b=0;b<=half;++b) {
            U norm=(a*a+b*b)%n;
            if (norm%3==0) continue;
            assert(weight[norm]<m);
            U w=2*a*weight[norm]%m;
            if (!w) continue;
            F x=x0,y=y0;
            if (b) {
                Point C=multiples[b];
                F s=(y0+C.y)/(x0-C.x);
                x=s*s-x0-C.x;
                y=s*(x0-x)-y0;
            }
            assert(y*y==x*(x*x-F(1156%p)));
            F v=eval(f,x), z=y*eval(g,x);
            F top=v+z, bot=v-z;
            if(b) { // Include -b using h(-conj Z)=1/conj h(Z).
                F t=top*bot.bar();
                top=t; bot=t.bar();
            }
            num=num*top.pow(w);
            den=den*bot.pow(w);
            ++count;
        }
    }
    assert(!(num==0));
    F residue=(num/den).pow((p*p-1)/m);
    cout<<residue.a<<' '<<residue.b<<' '<<count<<'\n';
}
