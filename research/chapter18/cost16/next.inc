    int ord(const Row& A,int top,bool diff=false){
        for(int i=0;i<=top;i++)if(A[i]&&(!diff||i%3))return i;
        return top+1;
    }
    void next(const Row& x,const Row& y,int prefix){
        int delta=ord(x,364,true);
        assert(delta<=364);
        Row x2=mul(x,x,814),x3=cube(x),x4=mul(x3,x,814);
        for(int h:{1,2}){
            Row H=y;
            add(H,x2,0,-h,814);
            if(!H[0]){
                int u=ord(H,364);
                assert(u<=delta);
                hist[u]++;
                assert(u!=324 && u<=325);
                continue;
            }
            Row H2=mul(H,H,814),H3=cube(H),H4=mul(H3,H,814);
            for(int k:{1,2}){
                Row A=x3,B=H3;
                add(A,x4,486,h,1300);
                add(A,H2,486,-k,1300);
                add(A,mul(x2,x3,328),972,1,1300);
                add(B,H4,972,k,1786);
                Row P=mul(A,A,1058);
                Row U=B;
                add(U,P,0,-B[0],1058);
                int u=ord(U,1058);
                if(u>=936){
                    hist[u]++;
                    assert(trace && (prefix==1068 || prefix==1132) && h==2 && k==1 && u==973);
                    std::cout<<"delay ";
                    for(int bit=10;bit>=0;bit--)std::cout<<1+((prefix>>bit)&1);
                    std::cout<<h<<k<<B[0]<<" "<<u<<"\n";
                }
                int s=3-H[0];
                if(k!=H[0])continue;
                if(U[486]!=x[0])continue;
                Row D{},L{},T{};
                add(D,A,0,s,1058);
                add(L,B,0,s,1058);
                add(L,P,0,-1,1058);
                int v=D[0];
                for(int q=0;3*q<=1058;q++)T[3*q]=s*U[486+q]%3;
                add(T,mul(P,P,1058),0,v,1058);
                add(T,mul(L,L,1058),0,-v,1058);
                Row K=mul(T,L,572);
                for(int l=0;l<=572;l++)K[l]=(3-v)*K[l]%3;
                K[0]=(K[0]+2)%3;
                add(L,P,0,1,1058);
                Row C=mul(T,mul(D,L,1058),1058);
                for(int l=0;l<=1058;l++)C[l]=(9-v*C[l]-D[l])%3;
                assert(ord(C,1058)>=486 && K[0]==1);
                int r=1214;
                for(;r<=1786;r++)if(r%3){
                    int sum=0;
                    for(int l=728;l<=r-486;l++)sum+=C[r-l]*(l%3)*A[l];
                    for(int l=1214;l<=r;l++)sum+=K[r-l]*(l%3)*B[l];
                    if(sum%3)break;
                }
                hist[r]++;
                for(int d=0;1625+d<=r;d++){
                    int z=k*B[0];
                    assert(((1+z)*C[486+d]+z*K[d])%3==0);
                }
                assert(r<=1786);
            }
        }
    }
};
