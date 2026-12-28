    void deep(const Row& X,const Row&W,int s,int code){
        // B=t^729 Z, A_0=1. Compute (S/N) / t^2187 through 1863.
        Row Z{},A{};
        for(int j=0;j<=621;j++)Z[j]=s*W[729+j]%3;
        add(A,X,0,s,1058);
        Row Z3=cube(Z),S=cube(Z3);
        Row A3=cube(A),A6=mul(A3,A3,1863),A12=mul(A6,A6,1863);
        add(S,mul(mul(A12,A3,1863),Z3,1863),0,-1,1863);
        add(S,Z3,1458,1,1863);
        add(S,Z,1458,-1,1863);
        int t=0;while(t<=1863&&!S[t])t++;
        if(t>=1863 && trace)std::cout<<"long "<<code<<" "<<s<<"\n";
        assert(t<1863);assert(t%3==0);hist[1+t/3]++;
    }
    void next(const Row& A,const Row& B,int prefix){
        Row A2=mul(A,A,814),A3=cube(A),A4=mul(A3,A,814),A5=mul(A3,A2,328);
        for(int i:{1,2}){
            Row U=B;
            add(U,A2,0,-i,814);
            Row U2=mul(U,U,814),U3=cube(U),U4=mul(U3,U,814);
            for(int j:{1,2}){
                Row X=A3,W=U3;
                add(X,A4,486,i,1300);
                add(X,U2,486,-j,1300);
                add(W,U4,972,j,1786);
                add(X,A5,972,1,1300);
                test(U,X,W,j,4*prefix+2*(i-1)+j-1);
            }
        }
    }
    void test(const Row&,const Row& X,const Row& W,int,int code){
        Row P=mul(X,X,1058);
        for(int digit:{1,2}){
            int s=(W[0]+3-digit)%3;
            if(!s){
                Row U=W;
                add(U,P,0,-digit,1058);
                int v=0;while(v<=973&&!U[v])v++;assert(v<=973);
                if(v==729)plus(U,X,W,digit,code);
                continue;
            }
            Row A{},U{},r{};
            int a=s*digit%3,l=s*X[0]%3;
            add(A,X,0,s,1058);
            add(U,W,0,s,1058);
            add(U,P,0,-a,1058);
            for(int j=0;3*j<=1058;++j)r[3*j]=U[486+j];
            Row U2=mul(U,U,1058),P2=mul(P,P,1058);
            {
                constexpr int b=1;
                Row G{},d{},z{};
                add(G,P2,0,a,1058);add(G,U2,0,-b,1058);
                for(int j=0;3*j<=1058;++j)d[3*j]=A[486+j];
                add(d,G,0,1,1058);
                z=r;
                add(z,d,0,l,1058);
                if(z[0]!=l)continue;
                if(a==2){
                    int w=0;
                    while(w<=975&&!W[w])w++;
                    assert(w<=975);
                    if(w==729 && l==1)deep(X,W,s,code);
                    continue;
                }
                if((z[486]+3-d[0])%3!=2)continue;
                Row T{};
                for(int j=0;3*j<=1058;++j){
                    int t=j%3?0:z[648+j/3];
                    T[3*j]=l*(9+t-d[486+j]-l*z[486+j])%3;
                }
                add(T,d,0,-1,1058);
                if(T[0]!=2)continue;
                Row J=mul(T,U,1058);
                J[0]=(J[0]+2)%3;
                Row V=J;
                add(V,mul(T,P,1058),0,1,1058);
                V=mul(V,A,1058);
                check(X,W,V,J,a,0,1+code%2);
            }
        }
    }
    void check(const Row& X,const Row&W,const Row&V,const Row&J,int a,int mode,int j){
        int g=0;
        while(g<486&&!V[g])g++;
        if(g<486){
            int h=728,k=1214;
            while(h<=1084 && (h%3==0 || !X[h]))h++;
            while(k<=1786 && (k%3==0 || !W[k]))k++;
            assert(h<=1084);
            assert(!g || (J[0] && h+g!=k && h+g<1625));
            return;
        }
        int r=1214;
        for(;r<=1786;r++)if(r%3){
            int sum=0;
            for(int k=728;k<=r-486;k++)sum+=a*V[r-k]*(k%3)*X[k];
            for(int k=1214;k<=r;k++)sum+=J[r-k]*(k%3)*W[k];
            if(sum%3)break;
        }
        for(int d=0;1625+d<=r;d++){
            int z=j*W[0];
            assert(((1+z)*a*V[486+d]+z*J[d])%3==0);
        }
        assert(r<=1786);hist[r-580*mode]++;

    }
    void plus(const Row&U,const Row&X,const Row&W,int digit,int code){
        Row A{},Z{};
        int s=X[0],a=digit*s%3;
        add(A,X,0,s,1058);
        for(int i=0;i<330;++i)Z[i]=s*U[729+i]%3;
        Row Z3=cube(Z);
        int g=1;while(g<=162&&!Z[g])g++;
        if(g<162)return;
        Row T{};
        for(int j=0;9*j<=1058;j++)T[9*j]=(3+Z[162+j]-(j%3?0:Z[54+j/3]))%3;
        add(T,mul(Z3,Z3,329),729,-1,1058);
        for(int b:{1,2}){
            Row J{};
            add(J,Z3,0,-b,1058);
            Row L{};
            add(L,U,0,s,1058);
            add(J,mul(T,L,1058),0,b,1058);
            Row V=J;
            add(V,mul(T,mul(A,A,1058),1058),0,1,1058);
            V=mul(V,A,1058);
            check(X,W,V,J,a,1,1+code%2);
        }
    }
};
