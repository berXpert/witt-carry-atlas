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
        Row P=mul(A,A,1058),Q=mul(P,P,1058);
        for(int digit:{1,2}){
            int s=(B[0]+3-digit)%3;
            if(!s)continue;
            int g=s*digit%3,l=s*A[0]%3;
            Row L{},Z{},Y{},F{};
            add(Y,B,0,s,1058);
            add(L,Y,0,1,1058);
            add(L,P,0,-g,1058);
            add(F,Q,0,g,1058);
            add(F,mul(L,L,1058),0,-1,1058);
            // Z = (L-X^2)^3/r+lambda F + lambda L + lambda
            for(int i=0;3*i<=1058;i++)Z[3*i]=(3+L[486+i]-P[486+i])%3;
            add(Z,F,0,l,1058);add(Z,L,0,l,1058);
            Z[0]=(Z[0]+l)%3;
            int k=0;while(k<=1058&&!Z[k])k++;
            if(k!=729)continue;
            int i=730;while(i<=1058&&!Z[i])i++;
            if(i<972){hist[3*(i-729)]++;continue;}
            Row E=mul(A,A,1362),K{},R{},y{};
            add(K,B,0,s,1362);
            add(K,E,0,-g,1362);
            add(R,mul(E,E,1362),0,g*l%3,1362);
            add(R,mul(K,K,1362),0,-l,1362);
            add(R,K,0,l,1362);
            R[0]=(R[0]+l)%3;
            for(int j=0;3*j<=1362;j++){
                R[3*j]=(3+R[3*j]+K[486+j]-E[486+j])%3;
                y[3*j]=K[486+j];
            }
            // S/r after its leading term, degrees 1458:2629
            Row zd=R;
            add(zd,K,0,-l,1171);
            zd[0]=(zd[0]+3-l)%3;
            Row last=K;
            add(last,mul(y,y,1171),0,-1,1171);
            add(last,mul(zd,zd,1171),0,-1,1171);
            for(int j=0;3*j<=1171;j++)last[3*j]=(last[3*j]+l*R[972+j])%3;
            int t=0;while(t<=1171&&!last[t])t++;
            if(t<729){hist[729+t]++;continue;}
            if(t>729){hist[1500]++;continue;}
            if(t==729){
                int q=730;while(q<=1171&&!last[q])q++;
                if(q<=1171){
                    assert(q==972 && trace && s==2 && g==1 && l==1);
                    assert(code==3116 || code==3180);
                    std::cout<<"tie "<<code<<"\n";
                    hist[1600]++;
                }else hist[1550]++;
            }
        }
    }
};
