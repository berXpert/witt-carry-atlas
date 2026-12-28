Row stackrow[21];
uint64_t counts[4][15]{};
uint64_t divisions[2][15]{};
int table[2187][2];
int key(const Row &row){
    int code=row.b[0];
    for(int i=1;i<=3;i++)code=9*code+3*row.a[i]+row.b[i];
    return code;
}
// Return -1 for failure, or the branch (zero = delayed initial sign).
template<int N>
int test(const Row &row,int raw,int h,int *D){
    int t=mod(row.b[0]-raw),e=t?-1:1,s=t?t:1;
    int g=mod(raw*s),l=mod(s*row.a[0]);
    int u[N+1],L[N+1],a[N],v[N],d[N],b[N],f[N],z[N],T[N],J[N];
    for(int i=0;i<=N;i++){
        u[i]=s*row.a[i]%3;
        L[i]=mod(s*row.b[i]+(i?g*l*u[i]:-g));
    }
    for(int i=0;i<N;i++){
        a[i]=u[i+1]+(i?g*l*u[i]+h*L[0]*L[i]:g-h*L[0]*L[0]);
        v[i]=L[i+1];
        d[i]=a[i]+(i?v[i-1]-e*l*a[i-1]:-(e==1));
        b[i]=v[i]+e*l*a[i];
        f[i]=d[i]+(i?b[i-1]-l*d[i-1]:0);
        z[i]=b[i]+l*(d[i]+f[i]);
    }
    if(mod(z[0]-l)||mod(z[1]-f[0]+1))return -1;
    for(int i=0;i<N-2;i++)T[i]=l*(z[i+2]-f[i+1]-l*z[i+1])-f[i];
    if(mod(T[0]+1))return -1;
    if constexpr(N==3)return t;
    assert(t);
    for(int i=0;i<N-3;i++)J[i]=-l*(T[i+1]+b[i]);
    if(mod(J[0]-1))return -1;
    for(int i=0;i<N-4;i++)D[i]=mod(-l*(J[i+1]+v[i]));
    return D[0]==2?t:-1;
}
void init(){
    for(int k=0;k<2187;k++){
        Row r{};r.a[0]=2;
        int m=k;
        for(int i=3;i>0;i--){r.b[i]=m%3;m/=3;r.a[i]=m%3;m/=3;}
        r.b[0]=m;
        for(int raw:{1,2}){
            int t=test<3>(r,raw,1,nullptr);
            if(r.b[0]==raw)assert(t==test<3>(r,raw,-1,nullptr));
            table[k][raw-1]=t;
        }
    }
}
void check(const Row &r,int raw,int s){
    assert(s>0);
    int D[15];
    int g=s*raw%3,l=s*r.a[0]%3;
    int type=g==2?0:(s*(w.back()-48)%3==1?1:2);
    if(type==1){divisions[0][0]+=2;counts[type][1]+=2;return;}
    assert(test<19>(r,raw,1,D)==s);
    int C[15]={};
    for(int i=1;i<=14;i++)C[i]=mod(g*l*(-D[i]-s*r.b[i]-(g-1)*l*s*r.a[i]));
    assert(type!=1 && C[1]==(type==2));
    int E=1;
    for(int j=0;j<14;j++){
        auto &par=stackrow[19-j];
        int p=s*(w[39-2*j]-48)%3,q=s*(w[40-2*j]-48)%3;
        int v=mod(s*par.b[0]-p),c=C[1];
        if(!v){
            divisions[1][j]+=2;
            for(int i=1;i<=14-j;i++)if(C[i]){counts[type][j+i]+=2;return;}
            counts[type][0]+=2;
            cout<<w<<" "<<s<<" "<<g<<" "<<j<<"\n";
            return;
        }
        if(mod(c*(1+q*v)+q*E*v)){
            divisions[0][j]+=2;
            counts[type][j+1]+=2;return;
        }
        assert(q*v%3==1 && c==E);
        E=3-E;
        for(int i=1;i<14-j;i++){
            int P=s*par.a[i]%3,Q=s*par.b[i]%3;
            C[i]=mod(p*l*(C[i+1]*(1+q*v)+c*(-l*P+q*(Q+p*l*P))));
        }
    }
    counts[3][0]+=2;
    cout<<w<<" "<<s<<" "<<g<<" -1\n";
}
