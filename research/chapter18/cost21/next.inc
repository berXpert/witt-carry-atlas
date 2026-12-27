    void run(const Record& rec,int /* index */) {
        Row A=extract(rec,229,298),B=extract(rec,882,298);
        Row A2=mul(A,A,297),A3=cube(A),A4=mul(A3,A,297),A5=mul(A3,A2,135);
        for(int i:{1,2}){
            Row U=B;
            add(U,A2,0,-i,297);
            Row U2=mul(U,U,297),U3=cube(U),U4=mul(U3,U,135);
            for(int j:{1,2}){
                Row X=A3,W=U3;
                add(X,A4,162,i,459);
                add(X,U2,162,-j,459);
                add(W,U4,324,j,459);
                add(X,A5,324,1,459);
                std::fill(X.begin()+460,X.end(),0);
                std::fill(W.begin()+460,W.end(),0);
                next(X,W);
            }
        }
    }
    void next(const Row& A,const Row& B){
        Row A2=mul(A,A,459),A3=cube(A),A4=mul(A3,A,459);
        for(int i:{1,2}){
            Row U=B;
            add(U,A2,0,-i,459);
            Row U2=mul(U,U,459),U3=cube(U);
            for(int j:{1,2}){
                Row X=A3,W=U3;
                add(X,A4,486,i,945);
                add(X,U2,486,-j,945);
                test(X,W);
            }
        }
    }
    int find(const Row& A,int start,int end){
        while(start<=end&&!A[start])start++;
        return start;
    }
    void test(const Row& A,const Row&B){
        Row P=mul(A,A,945);
        if(B[0]){
            Row L=B;
            add(L,P,0,-B[0],945);
            if(find(L,0,729)==729){
                int k=find(L,730,945);
                assert(k<=945);
                hist[k]++;
            }
        }
        for(int digit:{1,2}){
            int s=(digit+3-B[0])%3;
            if(!s)continue;
            int p=s*digit%3,l=s*A[0]%3;
            Row L{},E{};
            add(L,B,0,s,774);add(L,P,0,-p,774);
            for(int i=0;i<=288;i++){
                int k=486+i/3;
                E[i]=(l*L[486+i]+(i%3?0:L[k]+P[k]))%3;
            }
            for(int h:{1,2}){
                E[0]=(l*L[486]+L[486]+P[486]+l*(3+h-p))%3;
                if(find(E,0,243)!=243)continue;
                int k=find(E,244,288);
                assert(k<=288);
                hist[k]++;
            }
        }
    }
};
