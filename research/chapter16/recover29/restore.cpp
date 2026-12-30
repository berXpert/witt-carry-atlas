// Restore the omitted terms of the last two probes via Cartier sections.
#include <cstdint>
#include <string>
#define main ancestry_main
#include "../ancestry/scan.cpp"
#undef main

// Each coefficient is at most 4*(59049+1). Pack one slot per unsigned word.
static_assert(sizeof(unsigned)==4);
P mul(const P& a,const P& b) {
    assert(min(a.size(),b.size())<=59050);
    mpz_class x,y;
    mpz_import(x.get_mpz_t(),a.size(),-1,4,0,0,a.data());
    mpz_import(y.get_mpz_t(),b.size(),-1,4,0,0,b.data());
    x*=y;
    P z(a.size()+b.size()-1);
    size_t used=0;
    mpz_export(z.data(),&used,-1,4,0,0,x.get_mpz_t());
    assert(used<=z.size());
    for(auto &v:z) v%=3;
    return z;
}

// Coefficient of -Y^(3^j)/3^j at h, modulo 3. The derivative cancels the denominator.
int term(const P& y,int j,int h) {
    assert(h%3);
    int factor=3-h%3;
    P v(y.size()),square=mul(y,y);
    for(int i=0;i<int(y.size());i++) v[i]=i*y[i]%3;
    for(int step=0;step<j;step++) {
        P a=mul(v,square);
        v.clear();
        for(int i=h%3;i<int(a.size());i+=3) v.push_back(a[i]);
        h/=3;
    }
    return h<int(v.size()) ? v[h]*factor%3 : 0;
}

// Initial reversed ghost residuals, only as far as needed for the last omitted row.
State initial(int last) {
    State st;
    P y{1,1};
    for(int i=1;i<=last;i++){
        cap=p3[i]+1;
        int mod=p3[i+1];
        y=power(y,3,mod);
        P r(cap);
        for(int k=1;k<cap-1;k++){
            assert(y[k]%3==0);
            r[k]=(mod-y[k])/3;
        }
        st.push_back(std::move(r));
    }
    return st;
}

State descend(const State& st,P y){
    State next;
    for(int j=1;j<int(st.size());j++){
        cap=st[j].size();
        int mod=p3[j+1];
        y=power(y,3,mod);
        P r(cap);
        for(int k=1;k<cap-1;k++){
            unsigned v=st[j][k]+mod-y[k];
            assert(v%3==0);
            r[k]=v%mod/3;
        }
        next.push_back(std::move(r));
    }
    return next;
}

// Visit just the requested blocks, indexed by their first n-3 digits.
vector<int> ids;
void walk(const State& s,int k,int w,int lo,int hi,int a,int b){
    for(int x=0;x<3;x++){
        int u=3*w+x;
        int end=lower_bound(ids.begin()+lo,ids.begin()+hi,(u+1)*p3[n-3-k])-ids.begin();
        if(lo==end) continue;
        P y=s.front();
        y.back()=x;
        int f=(a+term(y,n+1-k,p3[n-1]+4))%3;
        if(k==n-3){
            assert(end==lo+1 && ids[lo]==u);
            cout<<u<<" "<<f<<" "<<b<<"\n";
        }else{
            int g=(b+term(y,n+1-k,p3[n]+2))%3;
            walk(descend(s,y),k+1,u,lo,end,f,g);
        }
        lo=end;
    }
    assert(lo==hi);
}

int main(int argc,char** argv){
    assert(argc==2);
    for(int i=1;i<18;i++) p3[i]=3*p3[i-1];
    n=stoi(argv[1]); assert(6<=n && n<=13);
    int id;
    while(cin>>id){
        assert(id>=0 && id<p3[n-3] && (ids.empty() || id>ids.back()));
        ids.push_back(id);
    }
    assert(cin.eof() && ids.size());
    walk(initial(n-3),1,0,0,ids.size(),term({1,1},n+1,p3[n-1]+4),
         term({1,1},n+1,p3[n]+2));
    return 0;
}
