    void next(const Row& A,const Row& B,int prefix){
        if(jobs[prefix].empty())return;
        Row A2=mul(A,A,652),A3=cube(A),A4=mul(A3,A,652),A5=mul(A3,A2,166);
        for(auto [tail,p,s,q]:jobs[prefix]){
            int i=tail[0]-48,j=tail[1]-48;
            Row U=B;add(U,A2,0,-i,652);
            Row X=A3,Y=cube(U);
            add(X,A4,486,i,1138);
            add(X,mul(U,U,652),486,-j,1138);
            add(X,A5,972,1,1138);
            add(Y,mul(Y,U,166),972,j,1138);
            finish(X,Y,tail.substr(2),p);
        }
    }
    void finish(const Row& A,const Row& B,std::string tail,int p){
        int i=tail[0]-48,j=tail[1]-48;
        Row U=B;add(U,mul(A,A,1138),0,-i,1138);
        Row X=cube(A),Y=cube(U);
        add(X,mul(X,A,1138),1458,i,2596);
        add(X,mul(U,U,1138),1458,-j,2596);
        test(X,Y,tail.substr(2),p);
    }
    void test(const Row& X,const Row& Y,std::string tail,int p){
        int a=tail[0]-48,b=tail[1]-48,i=tail[2]-48,h=tail[3]-48;
        Row D=Y;add(D,mul(X,X,2596),0,-a,2596);
        Row F{},C{};
        for(int k=0;k<=865;k++){
            F[3*k]=X[1458+k];
            C[3*k]=D[1458+k];
        }
        add(F,mul(cube(X),X,2596),0,a,2596);
        add(F,mul(D,D,2596),0,-b,2596);
        int l=X[0],g=(D[0]+3-i)%3;
        add(C,F,0,i*l%3,2596);
        auto coeff=[&](int k){
            int sum=p*(i*l*F[k-4374]+h*g*C[k-4374]);
            if(k%3==0)sum+=l*C[k/3]+p*F[k/3];
            return sum%3;
        };
        if(!coeff(6561))return;
        int k=6562;
        while(k<=6970&&!coeff(k))k++;
        assert(k<=6970);
        hist[k-6561]++;
    }
};
