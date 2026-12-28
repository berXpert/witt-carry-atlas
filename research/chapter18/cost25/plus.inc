    // First pair killing the direct dependence on the row-11 tail.
    int loss;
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
            add(Y,mul(Y,U,485),972,j,1457);
            int v=Y[0];
            loss=99;
            for(int r=2;r<tail.size();r+=2){
                v=(v+3-(tail[r]-48))%3;
                if((1+(tail[r+1]-48)*v)%3==0){loss=13+r;break;}
            }
            finish(X,Y,tail.substr(2),p,prefix,tail);
        }
    }
    void finish(const Row& A,const Row& B,std::string tail,int p,int prefix,std::string original){
        int i=tail[0]-48,j=tail[1]-48;
        Row U=B;add(U,mul(A,A,1457),0,-i,1457);
        Row X=cube(A),Y=cube(U);
        add(X,mul(X,A,1457),1458,i,2915);
        add(X,mul(U,U,1457),1458,-j,2915);
        test(X,Y,tail.substr(2),p,prefix,original);
    }
    void test(const Row& X,const Row& Y,std::string tail,int p,int prefix,std::string original){
        int l=X[0],v=Y[0];
        std::array<int,2187> A,B;
        for(int k=0;k<=2186;k++){
            A[k]=k<=728 ? X[2187+k] : 0;
            B[k]=k<=728 ? Y[2187+k] : 0;
        }
        bool lost=false;
        for(int i=0;i<6;i+=2){
            int a=tail[i]-48,b=tail[i+1]-48;
            v=(v+3-a)%3;
            if(i==2)lost=(1+b*v)%3==0;
            for(int k=2186;k>=0;k--){
                int x=(k%3==0)? A[k/3] : 0;
                int y=(k%3==0)? B[k/3] : 0;
                A[k]=(x+a*l*A[k]+b*v*(B[k]+a*l*A[k]))%3;
                B[k]=(y+a*l*x)%3;
            }
        }
        if(!( (B[0]+p*l*A[0])%3 ))return;
        int k=1;
        while(k<=2186&&(B[k]+p*l*A[k])%3==0)k++;
        assert(k<=409 || lost);
        assert(k<=1229 || (1+(original[3]-48)*Y[0])%3==0);
        assert(k<330 || loss<=21);
        assert(k<990 || loss<=15);
        hist[k]++;
        assert(k<2187);
        if(trace && k>1229)std::cout<<"late "<<prefix<<" "<<original<<" "<<p<<"\n";
    }
};
