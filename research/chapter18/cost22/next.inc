    void run(const Record& rec,int index) {
        Row A=extract(rec,229,217),B=extract(rec,882,217);
        Row A2=mul(A,A,216),A3=cube(A),A4=mul(A3,A,216),A5=mul(A3,A2,54);
        for(int i:{1,2}){
            Row U=B;
            add(U,A2,0,-i,216);
            Row U2=mul(U,U,216),U3=cube(U),U4=mul(U3,U,54);
            for(int j:{1,2}){
                Row X=A3,W=U3;
                add(X,A4,162,i,378);
                add(X,U2,162,-j,378);
                add(W,U4,324,j,378);
                add(X,A5,324,1,378);
                std::fill(X.begin()+379,X.end(),0);
                std::fill(W.begin()+379,W.end(),0);
                next(X,W,4*index+2*(i-1)+j-1);
            }
        }
    }
    void next(const Row& A,const Row& B,int prefix){
        Row A2=mul(A,A,378),A3=cube(A),A4=mul(A3,A,378);
        for(int i:{1,2}){
            Row U=B;
            add(U,A2,0,-i,378);
            Row U2=mul(U,U,378),U3=cube(U);
            for(int j:{1,2}){
                Row X=A3,W=U3;
                add(X,A4,486,i,864);
                add(X,U2,486,-j,864);
                test(X,W,4*prefix+2*(i-1)+j-1);
            }
        }
    }
    void test(const Row& A,const Row&B,int code){
        Row P=mul(A,A,864),Q=mul(P,P,864);
        for(int i:{1,2}){
            Row L=B;add(L,P,0,-i,864);
            Row L2=mul(L,L,864);
            for(int h:{1,2}){
                Row G{};
                add(G,Q,0,i,864);add(G,L2,0,-h,864);
                for(int p:{1,2}){
                    int s=(p+3-L[0])%3;
                    int l=s*A[0]%3;
                    if(!s)continue;
                    Row R{};
                    for(int k=0;3*k<=864;k++)R[3*k]=s*(L[486+k]+(3-p)*P[486+k])%3;
                    add(R,G,0,l*p%3,864);
                    Row E{};
                    for(int k=0;k<=864;k++){
                        int off=486+k/9;
                        E[k]=(l*R[k]+(k%3?0:R[k/3]+(k%9?0:P[off])-(A[0]*G[k/3])%3+3))%3;
                    }
                    for(int q:{1,2}){
                        int first=(E[0]+l*(3+q-p*s%3))%3;
                        if(first)continue;
                        int k=1;while(k<=864&&!E[k])k++;
                        if(k!=729)continue;
                        int j=730;while(j<=864&&!E[j])j++;
                        assert(j<=864);
                        if(j==864&&trace)std::cout<<"long "<<code<<" "<<i<<" "<<h<<" "<<p<<" "<<s<<" "<<q<<"\n";
                        hist[j]++;
                    }
                }
            }
        }
    }
};
