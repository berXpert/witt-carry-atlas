    void run(const Record& rec,int index) {
        Row A=extract(rec,229,271),B=extract(rec,882,271);
        Row A2=mul(A,A,270),A3=cube(A),A4=mul(A3,A,270),A5=mul(A3,A2,108);
        for(int i:{1,2}){
            Row U=B;
            add(U,A2,0,-i,270);
            Row U2=mul(U,U,270),U3=cube(U),U4=mul(U3,U,108);
            for(int j:{1,2}){
                Row X=A3,W=U3;
                add(X,A4,162,i,432);
                add(X,U2,162,-j,432);
                add(W,U4,324,j,432);
                add(X,A5,324,1,432);
                std::fill(X.begin()+433,X.end(),0);
                std::fill(W.begin()+433,W.end(),0);
                next(X,W,4*index+2*(i-1)+j-1);
            }
        }
    }
    void next(const Row& A,const Row& B,int prefix){
        Row A2=mul(A,A,432),A3=cube(A),A4=mul(A3,A,432);
        for(int i:{1,2}){
            Row U=B;
            add(U,A2,0,-i,432);
            Row U2=mul(U,U,432),U3=cube(U);
            for(int j:{1,2}){
                Row X=A3,W=U3;
                add(X,A4,486,i,918);
                add(X,U2,486,-j,918);
                test(X,W,4*prefix+2*(i-1)+j-1);
            }
        }
    }
    void test(const Row& X,const Row& Y,int code){
        Row P=mul(X,X,918),Q=mul(P,P,918);
        int l=X[0];
        for(int digit:{1,2}){
            Row L=Y;add(L,P,0,-digit,918);
            Row L2=mul(L,L,918);
            Row b{};
            for(int j=0;3*j<=918;j++)b[3*j]=L[486+j];
            for(int sign:{1,2}){
                Row a{};
                for(int j=0;3*j<=918;j++)a[3*j]=X[486+j];
                add(a,Q,0,digit,918);add(a,L2,0,-sign,918);
                for(int i:{1,2}){
                    int g=(L[0]+3-i)%3;
                    Row c=b;add(c,a,0,l*i%3,918);
                    for(int p:{1,2}){
                        int s=(p+3-g)%3;
                        if(!s)continue;
                        for(int h:{1,2}){
                            int H=(9+i-h*g*g+a[0])%3;
                            int e=(l*c[0]+p*H+s*c[0]+(s*p-1)*l*H)%3;
                            if(e==l*p%3)continue; // neither q works
                            auto coeff=[&](int k){
                                int sum=0;
                                if(k%3==0)sum+=l*c[k/3]+p*a[k/3];
                                if(k%9==0)sum+=s*c[k/9]+(s*p-1)*l*a[k/9];
                                if(k>=1458)sum+=p*(i*l*a[k-1458]+h*g*c[k-1458]);
                                return sum%3;
                            };
                            if(coeff(1458)||coeff(1944))continue;
                            int j=1945;
                            while(j<=2187&&!coeff(j))j++;
                            if(j!=2187)continue;
                            int k=2188;while(k<=2376&&!coeff(k))k++;
                            assert(k<=2376);
                            hist[k-2000]++;
                            if(trace && k==2376)std::cout<<"live "<<code<<" "<<digit<<" "<<sign<<" "<<i<<" "<<p<<" "<<s<<" "<<h<<"\n";
                        }
                    }
                }
            }
        }
    }
};
