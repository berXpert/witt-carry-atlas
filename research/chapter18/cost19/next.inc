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
    void test(const Row&,const Row& A,const Row&B,int,int code){
        Row P=mul(A,A,1058);
        for(int digit:{1,2}){
            int s=(digit+3-B[0])%3;
            if(!s)continue;
            int e=s*digit%3,l=s*A[0]%3;
            Row X{},U{},r{},F{},d{};
            add(X,A,0,s,1058);add(U,B,0,s,1058);add(U,P,0,-e,1058);
            for(int j=0;3*j<=1058;j++){
                r[3*j]=U[486+j];
                d[3*j]=X[486+j];
            }
            add(F,mul(P,P,1058),0,e,1058);
            add(F,mul(U,U,1058),0,1,1058);
            add(d,F,0,1,1058);
            Row W=r;add(W,d,0,l,1058);
            Row C=r;add(C,d,0,-l,1058);
            Row S=C;
            add(S,mul(U,U,1058),0,-l,1058);
            int g=0;while(g<=1058&&!S[g])g++;
            int j=730;while(j<=1058&&!S[j])j++;
            if(e==1)assert(g!=729 || j<=1058);
            auto d1=[&](int k){return ((k%3?0:d[k/3])+(k>=1458?C[k-1458]:0))%3;};
            auto z=[&](int k){return ((k%3?0:W[k/3])+l*d1(k))%3;};
            if(z(0)==l && (z(1458)+3-d1(0))%3==2){
                Row R{};
                for(int j=0;j<=1058;j++){
                    int i=1458+j;
                    R[j]=(90+l*((i%9?0:z(1944+i/9))-(i%3?0:d1(1458+i/3))-(i%3?0:l*z(1458+i/3)))-d1(i))%3;
                }
                int T0=(90+l*(z(1944)-d1(1458)-l*z(1458))-d1(0))%3;
                if(T0==2){
                    if(e==1){
                        int w=0;while(w<729&&!B[w])w++;
                        assert(w==729);hist[13]++;
                        continue;
                    }
                    Row L=R;add(L,r,0,1,1058);
                    for(auto& x:L)x=(3-l)*x%3;
                    Row J=mul(L,U,1058);
                    for(auto& x:J)x=x*2%3;
                    J[0]=(J[0]+1)%3;
                    Row V=J;
                    add(V,mul(L,P,1058),0,1,1058);
                    V=mul(V,X,1058);
                    int g=0;while(g<486&&!V[g])g++;
                    if(g<486){assert(g==0);continue;}
                    int t=1214;
                    for(;t<=1786;t++)if(t%3){
                        int sum=0;
                        for(int j=728;j<=t-486;j++)sum+=e*V[t-j]*(j%3)*A[j]*s;
                        for(int j=1214;j<=t;j++)sum+=J[t-j]*(j%3)*B[j]*s;
                        if(sum%3)break;
                    }
                    for(int d=0;1625+d<=t;d++){
                        int z=(1+code%2)*B[0];
                        assert(((1+z)*e*V[486+d]+z*J[d])%3==0);
                    }
                    assert(t<=1786);hist[t]++;
                }
            }
            if(g!=729 || j<=1058 || e==1)continue;
            Row Y{};
            add(Y,B,0,s,1459);
            Y[1458]=(Y[1458]+l)%3;
            Row D=mul(X,X,1459),E=Y;
            add(E,D,0,1,1459);
            Row Z=E;
            add(Z,D,0,1,1459);
            Row G=mul(D,D,1459);
            add(G,mul(E,E,1459),0,1,1459);
            Row R=mul(cube(X),G,1459);
            for(int q=0;3*q<=1459;q++)R[3*q]=(R[3*q]+Z[486+q])%3;
            R[1458]=(R[1458]+1)%3;
            for(int q=0;q<=1058;q++)assert(R[q]==S[q]);
            int gap=1;while(gap<=486&&!R[729+gap])gap++;
            if(gap<486)continue;
            int off=1;while(off<=160&&!R[729+486+off])off++;
            if(gap==486){assert(off==161); hist[261]++;}
            else hist[17]++;
        }
    }
};
