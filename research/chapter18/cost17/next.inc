    void refine(const Row& X,const Row& W,int l,int sign,int code,int digit) {
        Row x{},y{};
        add(x,X,0,sign,1058);
        add(y,W,0,sign,1459);
        y[1458]=(y[1458]+l)%3; // A9^27
        Row P=mul(x,x,1459),H=y;
        add(H,P,0,1,1459);
        Row q=H;
        add(q,P,0,1,1459);
        Row F=mul(P,P,1459);
        add(F,mul(H,H,1459),0,1,1459);
        Row Z=mul(cube(x),F,1459);
        for(int a=0;3*a<=1459;a++)Z[3*a]=(Z[3*a]+q[486+a])%3;
        // At N^2, H^4+F^2-x^8 = 1
        Z[1458]=(Z[1458]+1)%3;
        int u=0;
        while(u<=1459&&!Z[u])u++;
        assert(u>1058 && u<=1459);
        hist[u-1000]++;
        if(trace)std::cout<<"delay "<<code<<" "<<digit<<" "<<sign<<" "<<u+1458<<"\n";
    }
    void special(const Row& U,const Row& X,const Row& W,int sign,int j,int l) {
        int v=0;
        while(v<=325&&!U[v])v++;
        assert(v>=234 && v<=325 && v!=324);
        if(v!=243||l!=1)return;
        Row y{};
        add(y,W,0,sign,1058);
        Row V{};
        for(int a=729;3*a-1458<=1652;a++){
            V[3*a-1458]=y[a];
        }
        for(int a=729;9*a-5832<=1652;a++)V[9*a-5832]=(V[9*a-5832]+3-y[a])%3;
        add(V,mul(V,y,1652),0,1,1652);
        add(V,mul(y,y,1652),0,-1,1652);
        int g=0;
        while(g<=1652&&!V[g])g++;
        if(g<1215)return;
        Row U3=cube(U);
        int r=1943;
        for(;r<=2380;r++)if(r%3){
            int sum=0;
            for(int a=728;a<=r-1215;a++)sum+=V[r-a]*(a%3)*X[a];
            for(int a=242;a<=r-1701;a++)sum-=j*U3[r-972-a]*(a%3)*U[a];
            if(sum%3)break;
        }
        for(int d=0;2354+d<=r;d++)
            assert((V[1215+d]+(3-j)*U3[729+d])%3==0);
        assert(r<=2380);
        hist[r-1400]++;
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
    void test(const Row& U,const Row& X,const Row& W,int j,int code) {
        Row P=mul(X,X,1058);
        for(int digit:{1,2}) {
            int sign=(digit+3-W[0])%3;
            if(!sign)continue;
            int p=sign*digit%3, l=sign*X[0]%3;
            Row H{},x{};
            add(H,W,0,sign,1058);add(H,P,0,-p,1058);
            add(x,X,0,sign,1058);
            assert(H[0]==2);
            Row q=H;
            add(q,P,0,1,1058);
            Row F=mul(P,P,1058);
            for(int a=0;a<=1058;a++)F[a]=F[a]*p%3;
            Row H2=mul(H,H,1058);
            Row s{};
            for(int a=0;3*a<=1058;a++)s[3*a]=q[486+a];
            add(s,F,0,-l,1058);
            Row delayed=s;
            add(delayed,H2,0,l,1058);
            int u=0;
            while(u<=1058&&!delayed[u])u++;
            if(u>1058){
                if(p==2)refine(X,W,l,sign,code,digit);
                else assert(false);
            }
            add(s,H2,0,-l,1058);
            if(s[0]!=l)continue;
            Row C{};
            for(int a=0;3*a<=1058;a++)C[3*a]=(3+s[486+a]-x[486+a])%3;
            add(C,F,0,-1,1058);
            add(C,H2,0,-1,1058);
            if(C[0]!=1)continue;
            if(p==1){special(U,X,W,sign,j,l);continue;}
            Row K{};
            K[0]=1;
            add(K,mul(C,H,1058),0,-1,1058);
            Row V=K;
            add(V,mul(C,P,1058),0,1,1058);
            V=mul(V,x,1058);
            for(int a=0;a<486;a++)assert(!V[a]);
            int r=1214;
            for(;r<=1786;r++)if(r%3){
                int sum=0;
                for(int a=728;a<=r-486;a++)sum+=p*V[r-a]*(a%3)*X[a];
                for(int a=1214;a<=r;a++)sum+=K[r-a]*(a%3)*W[a];
                if(sum%3)break;
            }
            hist[r]++;
            for(int d=0;1625+d<=r;d++){
                int z=j*W[0];
                assert(((1+z)*p*V[486+d]+z*K[d])%3==0);
            }
            assert(r<=1786);
        }
    }
};
