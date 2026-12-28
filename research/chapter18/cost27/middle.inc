    void test(const Row& X,const Row& Y,std::string tail,int s,int prefix,std::string original){
        int l=s*X[0]%3,v=s*Y[0]%3;
        const int N0=1230;
        using Jet=std::array<int,N0>;
        Jet A,B,P,Q,a,b,d,R,h,z;
        for(int k=0;k<N0;k++){
            A[k]=k>728?0:s*X[2187+k]%3;
            B[k]=k>728?0:s*Y[2187+k]%3;
        }
        bool lost=false;
        for(int i=0;i<12;i+=2){
            int x=(tail[i]-48)*s%3,y=(tail[i+1]-48)*s%3;
            v=(v+3-x)%3;
            if(i>=2 && i<=8)lost|=(1+y*v)%3==0;
            if(i==10){P=A;Q=B;}
            for(int k=N0-1;k>=0;k--){
                int r=(k%3==0)? A[k/3] : 0;
                int t=(k%3==0)? B[k/3] : 0;
                A[k]=(r+x*l*A[k]+y*v*(B[k]+x*l*A[k]))%3;
                B[k]=(t+x*l*r)%3;
            }
        }
        int g=v-1;
        assert(g==1 || g==-1);
        for(int k=0;k<N0;k++){
            auto F=[&](const Jet& j){return k%3?0:j[k/3];};
            a[k]=F(A)+2*g*l*A[k]+B[k];
            b[k]=F(B)+g*l*F(A);
            d[k]=F(a)+b[k]+l*a[k];
            R[k]=F(b)-l*F(a);
            h[k]=F(d)+R[k]-l*d[k];
            z[k]=F(R)+l*F(d)+l*h[k];
            int T=l*((k%9?0:z[k/9])-F(h)-l*F(z))-h[k];
            int D=-l*(-l*(T+R[k])+b[k]);
            int C=g*l*(-D-B[k]-(g-1)*l*A[k]);
            if(g==1)C=-C+l*P[k]-Q[k];
            if(C%3){assert(k<=409 || lost);assert(k<=1229 || (1+(original[3]-48)*Y[0])%3==0);hist[k+(g==1?1500:0)]++;return;}
        }
        assert(false);
    }
};
