// Reuse K6 sparse arithmetic for the raw depth.
// The next three functions are from contact-class/k6/stops.cpp.
#include <cassert>
#include <string>
#include <vector>
#include <iostream>
using namespace std;
using Row=vector<int>;
Row product(const Row& a,const Row& b,int n) {
    Row c(n);
    vector<int> nonzero;
    for(int i=0;i<n && i<b.size();++i) if(b[i]) nonzero.push_back(i);
    for(int i=0;i<n && i<a.size();++i) if(a[i])
        for(int j:nonzero){
            if(i+j>=n) break;
            c[i+j]+=a[i]*b[j];
        }
    for(auto& v:c)v%=3;
    return c;
}
Row cube(const Row& a,int n){
    Row c(n);
    for(int i=0;i<a.size() && 3*i<n;++i)c[3*i]=a[i];
    return c;
}
void step(Row& a,Row& b,int m,int p,int q,int extra){
    int n=3*m+extra, h=m+extra;
    assert(n<=6*m);
    a.resize(h); b.resize(h);
    Row y=product(a,a,h);
    for(int i=0;i<h;++i)y[i]=(b[i]+(3-p)*y[i])%3;
    Row x=cube(a,n),w=cube(y,n);
    Row a4=product(x,a,h), y2=product(y,y,h);
    for(int i=0;i<h;++i)x[2*m+i]=(x[2*m+i]+p*a4[i]+(3-q)*y2[i])%3;
    if(n>4*m){
        Row a5=product(a4,a,n-4*m),y4=product(w,y,n-4*m);
        for(int i=0;i<n-4*m;++i){
            x[4*m+i]=(x[4*m+i]+a5[i])%3;
            w[4*m+i]=(w[4*m+i]+q*y4[i])%3;
        }
    }
    a.swap(x); b.swap(w);
}
#include <map>
#include <fstream>
#include <algorithm>

int mod(int a){return (a%3+3)%3;}
Row sum(Row a,int c,const Row& b){
    assert(a.size()==b.size());
    for(int i=0;i<a.size();++i)a[i]=mod(a[i]+c*b[i]);
    return a;
}
void project(Row& a){for(int i=0;i<a.size();i+=3)a[i]=0;}
int first(const Row& a){for(int i=0;i<a.size();i++)if(a[i])return i;return a.size();}
int depth(Row a,Row b,string w){
    step(a,b,729,w[13]-48,w[14]-48,460);
    step(a,b,2187,w[15]-48,w[16]-48,460);
    int x=a[0],s=b[0],m=6561;
    assert(x*s);
    for(int r=0;r<460;r++){
        int v=2*x*a[m+r]+s*b[m+r];
        if(r%3==0)v+=s*a[m+r/3]+x*b[m+r/3];
        if(v%3)return r;
    }
    abort();
}
const int n=1944;
// Normalize the aligned difference by the D5 residue recursion.
Row power(Row a,int exponent){
    int n=a.size();
    Row r(n); r[0]=1;
    while(exponent){
        for(int k=0;k<exponent%3;k++)r=product(r,a,n);
        a=cube(a,n);
        exponent/=3;
    }
    return r;
}
void diagonal(Row a,const Row& u,Row& result,int offset,int step){
    int n=a.size();
    if(n==1){result[offset]=a[0];return;}
    for(int r=0;r<3 && r<n;r++){
        if(r)a=product(a,u,n);
        Row b;
        for(int j=r;j<n;j+=3)b.push_back(a[j]);
        diagonal(b,u,result,offset+step*r,step*3);
    }
}
string normalized(Row unit,Row diff,int i,int shift,int gap,int ratio){
    int width=unit.size(),j=i+shift+65610+gap;
    assert(width==diff.size() && width<=729);
    int lead=unit[0],inv=1;
    assert(i%3);
    while((i*inv)%729!=1)inv++;
    for(int k=0;k<width;k++){
        unit[k]=unit[k]*lead%3;
        diff[k]=diff[k]*((j+k)%3)%3;
    }
    Row u=power(unit,729-inv);
    Row a=product(diff,power(unit,729-(j*inv)%729),width);
    Row v(width);
    diagonal(a,u,v,0,1);
    for(int k=0;k<width;k++)v[k]=v[k]*((j+k)%3)%3;
    if(shift==2916 && width+gap>729)
        v[729-gap]=mod(v[729-gap]-ratio*lead*unit[1]*inv);
    string out;
    for(int k=0;k<width;k++)if(v[k])
        out+=" "+to_string(k+gap)+":"+to_string(v[k]);
    return out;
}

string packet(Row a,Row b,string w){
    int p0=w[11]-48,q0=w[12]-48,P=w[13]-48,Q=w[14]-48,p=w[15]-48,q=w[16]-48;
    Row z=sum(b,-p0,product(a,a,b.size()));
    step(a,b,243,p0,q0,729);
    int r=depth(a,b,w);
    a.resize(n); b.resize(n);
    Row z4=product(cube(z,972),z,972);
    for(int i=1458;i<n;++i) if(i%3)b[i]=q0*z4[i-972]%3;
    int x=a[0];
    Row L=sum(b,-P,product(a,a,n));
    int c=L[0],s=mod(c-p);
    assert(s*x);
    Row d=product(cube(a,n),a,n);
    for(auto& h:d)h=h*P%3;
    d=sum(d,-Q,product(L,L,n));
    Row f=product(cube(L,n),L,n),v(n);
    for(int i=0;i<n;i++){
        f[i]=f[i]*Q%3;
        if(i%3==0){
            d[i]=(d[i]+a[486+i/3])%3;
            v[i]=L[486+i/3];
        }
    }
    Row E(n),R(n);
    int base,shift;
    if(q*s%3==1){
        base=5832; shift=4374;
        for(int k=0;k<n;k++)E[k]=mod(-p*d[k]);
        project(E);
        Row u(n);
        for(int k=0;k<n;k+=3)u[k]=mod(v[k/3]+p*x*d[k/3]);
        R=sum(E,-x,product(u,E,n));
        for(int k=1458;k<n;++k) R[k]=mod(R[k]+x*f[k-1458]);

    }else{
        base=7290; shift=2916;
        Row a2=product(d,d,n),ab=product(d,v,n);
        for(int k=0;k<n;k++){
            E[k]=mod(x*(-f[k]+(p-q)*a2[k]+q*p*x*ab[k]));
            R[k]=p*d[k]%3;
        }
        project(E);
    }
    project(R);
    int k=first(E),i=base+k;
    assert(k<n);
    string key=to_string(r)+" "+to_string(i)+" "+to_string(E[k])+" "+to_string(x*s%3);
    int len=i==7046?1387:i==7054?1379:i==8036?757:i==8074?1159:0;
    if(!len)return key;
    assert(first(R)==k);
    int gap=shift==4374?972:486;
    if(shift==4374)assert(Q*c%3==2);
    else assert(Q*c%3!=2);
    int ratio=R[k]*E[k]%3;
    if(shift==2916){
        int da=mod(P*x*(1+Q*c)),fa=mod(Q*c*P*x);
        int ea=mod(x*(-fa+2*(p-q)*d[0]*da+q*p*x*v[0]*da));
        assert(mod(p*da-ratio*ea)==0);
        assert(k+len-gap<=1458 && k+len<=n);
    }else{
        for(int h=3;h<gap;h+=3)assert(mod(v[h/3]+p*x*d[h/3])==0);
        assert(k+len-gap<=n && k+len-1458<=1458);
    }
    key+=" "+to_string(R[k]);
    Row unit,delta;
    for(int j=0;j<len-gap;j++) unit.push_back(E[k+j]);

    for(int j=0;j<len;j++){
        int diff;
        if(shift==4374){
            // Compute R-ratio*E without the high terms of E.

            int idx=k+j;
            int u=0;
            for(int h=gap;h<=j;h+=3)
                u+=E[idx-h]*(v[h/3]+p*x*d[h/3]);
            diff=mod(-x*u+(idx>=1458?x*f[idx-1458]:0));
            if(idx%3==0)diff=0;
            if(idx<n)assert(diff==mod(R[idx]-ratio*E[idx]));
        }else diff=mod(R[k+j]-ratio*E[k+j]);
        if(j<gap)assert(!diff);
        else delta.push_back(diff);
    }
    return key+normalized(unit,delta,26244+i,shift,gap,ratio);
}
int main(int argc,char**argv){
    map<string,vector<string>> groups;
    string w;
    assert(argc==2);
    ifstream words(argv[1]);
    while(words>>w)groups[w.substr(0,11)].push_back(w);
    assert(groups.size()==132);
    string a,b;
    int count=0;
    while(cin>>w>>a>>b){
        assert(a.size()==972 && b.size()==972);
        Row A(972),B(972);
        for(int i=0;i<972;i++){A[i]=a[i]-48;B[i]=b[i]-48;}
        for(auto& word:groups.at(w))cout<<word<<" "<<packet(A,B,word)<<"\n";
        count++;
    }
    assert(cin.eof() && count%132==0);
}
