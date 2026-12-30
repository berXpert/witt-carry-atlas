// Compiled after the exact ghost routines of ancestry/scan.cpp.
struct Job {int index, m, beta;};
vector<Job> jobs;
bool audit;

void descend(const State& s, int k, int first, int last, const P* X) {
    if (k==n-3) X=&s[0];
    if (k<n) {
        for (int i=first; i<last; ) {
            int d=p3[n-1-k], v=jobs[i].index/d;
            int j=i+1;
            while (j<last && jobs[j].index/d==v) ++j;
            descend(child(s,v%3),k+1,i,j,X);
            i=j;
        }
        return;
    }
    assert(first+1==last);
    auto [i,m,b]=jobs[first];
    const P& S=s[0];
    assert(ord(S)==m);
    if (audit) {
        auto z=child(s,0);
        int f=ord(child(child(z,3-b),3-b)[0]);
        int g=ord(child(child(child(z,b),b),0)[0]);
        assert(f && g);
        cout<<i<<' '<<f<<' '<<g<<'\n';
        return;
    }
    auto e=child(s,b);
    const P& E=e[0];
    assert(X && m%6==0 && ord(*X)==m/6 && 2*ord(E)==5*m);
    // F_3 convolution shifted by 9m/2, stopping at the first mismatch.
    vector<int> sq;
    for (int j=0;j<m/2;++j) {
        int val=0;
        for (int a=0;a<=j;++a) val+=S[m+a]%3*(S[m+j-a]%3);
        sq.push_back(val%3);
        val=0;
        for (int a=0;a<=j;++a) val+=sq[a]*(E[5*m/2+j-a]%3);
        if (j%27==0) val+=3-(*X)[m/6+j/27]%3;
        if (val%3) {
            cout<<i<<' '<<j<<'\n';
            return;
        }
    }
    cerr<<"Unresolved at 5m: "<<n<<" "<<i<<" "<<m<<"\n";
    abort();
}

int main(int argc,char** argv) {
    assert(argc==4);
    n=stoi(argv[1]); cap=stoi(argv[2]); audit=stoi(argv[3]);
    assert(n>=3 && n<=14 && cap>0 && cap<=32768);
    for (int i=1;i<21;++i) p3[i]=3*p3[i-1];
    int w,m,b;
    while (cin>>w>>m>>b) {
        assert(w>=0 && w<p3[n] && (jobs.empty() || jobs.back().index<w));
        assert(m>0 && m*(audit?8:3)<=cap && (b==1 || b==2));
        jobs.push_back({w,m,b});
    }
    State st; P y{1,1};
    for (int i=1;i<=n+(audit?5:2);++i) {
        unsigned mod=p3[i+1];
        y=power(y,3,mod);
        P f(cap);
        for(int j=1;j<min(cap,int(p3[i]));j++) {
            assert(y[j]%3==0);
            f[j]=(mod-y[j])%mod/3;
        }
        st.push_back(std::move(f));
    }
    descend(st,0,0,jobs.size(),nullptr);
}
