// Full odd Witt coordinates in u, checked products from Cycles 28 and 31.
#include "work.h"
using Row = vector<int>;
// Independent translation formula for [w^h] T^b P(T+s), T^3-T=w, T(0)=0.
// Residue change gives -[u^(h-b)] P(u+s)/(1-u^6) through degree h.
// Apply transposed ternary Taylor shift, then the multiplier of Z.
Row translate_weights(int N,int h,int b,int s){
    Row v(3*N);
    for(int i=h-b;i>=0;i-=6)v[i]=2;
    for(int t=1;t<3*N;t*=3)
        for(int offset=0;offset<3*N;offset+=3*t)
            for(int i=offset;i<offset+t;++i){
                v[i+2*t]=(v[i+2*t]+s*s*v[i]+2*s*v[i+t])%3;
                v[i+t]=(v[i+t]+s*v[i])%3;
            }
    Row a(N+1);
    for(int k=0;k<=N;k++)a[k]=(12+v[k+7]+v[k+6]-v[k+1]-v[k])%3;
    return a;
}
Row negD, posE;
void weights() {
    const int N = p3[m], h = p3[n]+2;
    auto p = translate_weights(N,h,1,1), r = translate_weights(N,h,1,2);
    auto a = translate_weights(N,h,2,0), b = translate_weights(N,h,2,1);
    auto c = translate_weights(N,h,2,2);
    for (int k=1; k<=N; k+=2) {
        int e = bal(-a[k]-b[k]-c[k],3);
        posE.push_back(e);
        negD.push_back(bal(r[k]-p[k]+e,3));
    }
}
void emit(const P& z) {
    assert(z.size()==negD.size() && z.back()==0);
    int d=0, e=0;
    for (size_t i=0; i<z.size(); ++i) {
        d+=int(z[i])*negD[i];
        e+=int(z[i])*posE[i];
    }
    int hi=int(z[(p3[n]+1)/2]), lo=int(z[0]);
    assert((d+int(z[p3[n]])-1)%3==0);
    assert((d+e-hi)%3==0 && lo==-1);
    printf("%d %d %d\n",(d%3+3)%3,(e%3+3)%3,(hi+lo+3)%3);
}
int firstWord, endWord;
void descend(Work& w, const State& st, int k, int word) {
    if (k==m) { emit(st.front()); return; }
    int step = p3[max(0,n-k-1)];
    for (int digit=0; digit<(k<n ? 3 : 1); ++digit) {
        int index = k<n ? 3*word+digit : word;
        if ((index+1)*step<=firstWord || index*step>=endWord) continue;
        int x=bal(digit,3);
        P a=st[0];
        a.back()=bal(int(a.back())+x,3);
        State next;
        for (int j=1; j<int(st.size()); ++j) {
            // (u f(u^2))^3 = u (u^2) f(u^2)^3.
            P g=w.next(a,j,false);
            a.resize(g.size()+1);
            a[0]=0;
            copy(g.begin(),g.end(),a.begin()+1);
            assert(a.size()==st[j].size());
            P v(a.size());
            for (size_t i=0; i<v.size(); ++i) {
                int diff=int(st[j][i])-int(a[i])+(i+1==v.size()?x:0);
                assert(diff%3==0);
                v[i]=bal(diff/3,p3[j]);
            }
            next.push_back(std::move(v));
        }
        descend(w,next,k+1,index);
    }
}
int main(int argc,char** argv) {
    assert(argc==4);
    for (int i=1;i<18;i++) p3[i]=3*p3[i-1];
    n=atoi(argv[1]); m=n+1;
    firstWord=atoi(argv[2]); endWord=atoi(argv[3]);
    assert(3<=n && n<=11 && 0<=firstWord && firstWord<endWord && endWord<=p3[n-1]);
    weights();
    Work w(exponent(p3[m]+1));
    State st;
    P a{1,1};
    for (int i=1; i<=m; ++i) {
        a=w.next(a,i,false);
        P v;
        for (size_t k=1; k<a.size(); k+=2) {
            int term=2*int(a[k])+(k+1==a.size());
            assert(term%3==0);
            v.push_back(bal(term/3,p3[i]));
        }
        st.push_back(std::move(v));
    }
    descend(w,st,1,0);
    fprintf(stderr,"%d %d %d checks %lld worst %.9g\n",n,firstWord,endWord,
            checks,*max_element(worst,worst+8));
}
