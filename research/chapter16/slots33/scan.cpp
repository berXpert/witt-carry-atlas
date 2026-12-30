// Odd-coordinate residuals and two prime-to-three slots. See README.
#include "work.h"
#include <array>

using Pair = array<int, 2>;
int N, lo, hi;
Pair slots;

// y=u*a(u^2), y^r=u*g(u^2), y^2=u^2*c(u^2), r=3^(j-1).
// Coefficient of y^(3r)/(3r) at h via differentiation.
int top(int h, int r, const P& g, const P& c) {
    int sum=0;
    int start=max(0, ((h-2*r-1)/2-int(g.size())+r)/r);
    for (int l=start, i=(h-2*r-1)/2-r*l; i>=0 && l<int(c.size()); ++l,i-=r) {
        assert(i<int(g.size()));
        long long v=(2LL*i+1)*int(g[i]);
        assert(v%r==0);
        sum+=int(v/r%3)*int(c[l]);
    }
    return bal((h%3)*sum,3);
}

// All arguments are polynomials in u^2. Extract a product coefficient.
int dot(const P& a, const P& b, int i, int stride=1) {
    int sum=0;
    int start=max(0,(i-int(a.size())+stride)/stride);
    int end=min(int(b.size()),1+i/stride);
    for(int j=start;j<end;++j)
        sum+=int(a[i-stride*j])*int(b[j]);
    return sum;
}

// Evaluate all three choices of X_(n-1) from the zero choice.
void triple(Work& w, const State& state, Pair old) {
    const auto& a=state[0];
    P t=w.next(a,1,false);
    t.insert(t.begin(),0);
    P b(t.size());
    for(size_t i=0;i<b.size();++i){
        int v=int(state[1][i])-int(t[i]);
        assert(v%3==0);
        b[i]=bal(v/3,3);
    }
    P c=w.square(a), f=w.square(c), g=w.square(b);
    Pair value, linear, quadratic;
    for(int l=0;l<2;l++){
        int h=slots[l];
        value[l]=old[l]-top(h,3,t,c)-top(h,1,b,g);
        int h1=h-N, h2=h-2*N;
        linear[l]=dot(g,c,(h1-4)/2)-dot(c,c,(h1-8)/2,3);
        quadratic[l]=dot(g,a,(h2-3)/2)-dot(b,f,(h2-5)/2)-dot(a,c,(h2-7)/2,3);
        if(l){
            int h3=h-3*N, h4=h-4*N, h5=h-5*N;
            linear[l]+=dot(b,a,(h3-4)/2,3)-int(f[(h5-4)/2]);
            quadratic[l]-=dot(c,a,(h4-5)/2,3)+dot(b,c,(h4-3)/2);
        }
    }
    for(int x : {0,1,-1})
        for(int l=0;l<2;++l)
            putchar('1'+bal(value[l]+x*linear[l]+x*x*quadratic[l]-1,3));
    putchar('\n');
}

void descend(Work& w, const State& st, Pair old, int k, int word) {
    if(k==n-1){triple(w,st,old);return;}
    int step=p3[n-1-k];
    for(int digit=0;digit<3;++digit){
        int idx=3*word+digit;
        if((idx+1)*step<=lo || idx*step>=hi) continue;
        int x=bal(digit,3);
        P a=st[0];
        a.back()=bal(int(a.back())+x,3);
        P c=w.square(a);
        State next;
        for(int j=1;j<int(st.size());++j){
            P g=w.next(a,j,false);
            g.insert(g.begin(),0);
            a.swap(g);
            assert(a.size()==st[j].size());
            P v(a.size());
            for(size_t i=0;i<v.size();++i){
                int diff=int(st[j][i])-int(a[i])+(i+1==v.size()?x:0);
                assert(diff%3==0);
                v[i]=bal(diff/3,p3[j]);
            }
            next.push_back(std::move(v));
        }
        Pair updated;
        for(int l=0;l<2;l++)
            updated[l]=old[l]-top(slots[l],p3[n-k],a,c);
        descend(w,next,updated,k+1,idx);
    }
}

int main(int argc,char** argv){
    assert(argc==4);
    for(int i=1;i<18;i++) p3[i]=3*p3[i-1];
    n=atoi(argv[1]); m=n+1;
    assert(5<=n && n<=13);
    N=p3[n-1];
    lo=atoi(argv[2]);hi=atoi(argv[3]);
    assert(lo%3==0 && hi%3==0 && 0<=lo && lo<hi && hi<=N);
    slots={3*N+2,6*N+1};
    Work w(exponent(p3[n]+1));
    State st;
    P a{1,1};
    for(int i=1;i<=n;i++){
        a=w.next(a,i,false);
        P v;
        for(size_t k=1;k<a.size();k+=2){
            int term=2*int(a[k])+(k+1==a.size());
            assert(term%3==0);
            v.push_back(bal(term/3,p3[i]));
        }
        st.push_back(std::move(v));
    }
    descend(w,st,{1,-1},1,0);
    fprintf(stderr,"%d %d %d checks %lld worst %.9g\n",n,lo,hi,checks,*max_element(worst,worst+8));
}
