    void next(const Row& A,const Row& B,int prefix){
        if(jobs[prefix].empty())return;
        Row A2=mul(A,A,652),A3=cube(A),A4=mul(A3,A,652),A5=mul(A3,A2,166);
        std::string prev;
        Row savedX,savedY;
        for(auto [tail,p,s,q]:jobs[prefix]){
            if(tail.substr(0,4)==prev){
                test(savedX,savedY,tail.substr(4),p,prefix,tail);
                continue;
            }
            prev=tail.substr(0,4);
            int i=tail[0]-48,j=tail[1]-48;
            Row U=B;add(U,A2,0,-i,652);
            Row X=A3,Y=cube(U);
            add(X,A4,486,i,1138);
            add(X,mul(U,U,652),486,-j,1138);
            add(X,A5,972,1,1138);
            add(Y,mul(Y,U,485),972,j,1457);
            finish(X,Y,tail.substr(2),p,prefix,tail,savedX,savedY);
        }
    }
    void finish(const Row& A,const Row& B,std::string tail,int p,int prefix,std::string original,Row &savedX,Row &savedY){
        int i=tail[0]-48,j=tail[1]-48;
        Row U=B;add(U,mul(A,A,1457),0,-i,1457);
        Row X=cube(A),Y=cube(U);
        add(X,mul(X,A,1457),1458,i,2915);
        add(X,mul(U,U,1457),1458,-j,2915);
        savedX=X;savedY=Y;
        test(X,Y,tail.substr(2),p,prefix,original);
    }
    void test(const Row& X,const Row& Y,std::string tail,int p,int prefix,std::string original){
        int l=X[0],v=Y[0],a[5],b[5],z[5];
        bool lost=false;
        for(int i=0;i<5;i++){
            a[i]=tail[2*i]-48;b[i]=tail[2*i+1]-48;
            v=(v+3-a[i])%3;
            z[i]=v;
            if(i)lost|=(1+b[i]*v)%3==0;
        }
        int cx[6]={p*l},cy[6]={1};
        for(int i=4;i>=0;i--){
            for(int j=5-i;j>=0;j--){
                int x=cx[j],y=cy[j];
                cx[j]=(x*a[i]*l*(1+b[i]*z[i])+(j?cx[j-1]+a[i]*l*cy[j-1]:0))%3;
                cy[j]=(x*b[i]*z[i]+(j?cy[j-1]:0))%3;
            }
        }
        auto value=[&](int k){
            int c=0;
            for(int j=0;j<=5;j++){
                if(k<729)c+=cx[j]*X[2187+k]+cy[j]*Y[2187+k];
                if(k%3)break;
                k/=3;
            }
            return c%3;
        };
        if(!value(0))return;
        int k=1;
        while(k<=2186&&!value(k))k++;
        assert(k<=409 || lost);
        assert(k<=1229 || !cx[1] || (1+(original[3]-48)*Y[0])%3==0);
        if(k==2187){
            assert(!cx[1]&&!cy[1]);
            int u=X[1458],t=(Y[1458]+a[0]*l*u)%3;
            int f=-b[0]*(t*t+z[0]*a[0]*u*u);
            int h=-a[0]*u*u+b[0]*z[0]*z[0];
            int r=(u+a[0]+12-b[0]*z[0]*z[0])%3;
            int j=(t+a[1]*l*r)%3;
            int x=f+b[1]*z[1]*h-b[1]*(j*j+z[1]*a[1]*r*r);
            int y=a[1]*l*f;
            f=(a[1]*l*(1+b[1]*z[1])*f)%3;
            for(int i=2;i<5;i++){
                x=(a[i]*l*(1+b[i]*z[i])*x+b[i]*z[i]*y+f)%3;
                y=a[i]*l*f;
                f=(a[i]*l*(1+b[i]*z[i])*f)%3;
            }
            if((value(k)+p*l*x+y)%3==0){
                if(trace)std::cout<<"long "<<prefix<<" "<<original<<" "<<p<<"\n";
                k=extended(X,Y,tail,p,prefix,original);
            }
        }
        assert(k<4000);hist[k]++;
    }
    using V=std::vector<int>;
    V sq(const V& A){
        V X(A.size());
        for(int i=0;i<A.size();i++)if(A[i])
          for(int j=0;j<A.size()-i;j++)if(A[j])X[i+j]+=A[i]*A[j];
        for(auto &x:X)x%=3;
        return X;
    }
    int extended(const Row& X,const Row& Y,std::string tail,int p,int prefix,std::string original){
        int l=X[0],v=Y[0],n=4374;
        int ax=(1+(original[3]-48)*v)%3?2597:2916,ay=2916;
        V A(X.begin(),X.end()),B(Y.begin(),Y.end());
        for(int i=0;i<10;i+=2){
            int a=tail[i]-48,b=tail[i+1]-48;
            v=(v+3-a)%3;
            int na=std::min({3*ax,n+ay,n+ax+((1+b*v)%3?0:n/3),3*n});
            int nb=std::min({3*ax,3*ay,2*n+std::min(ax,ay),3*n});
            if(i<4){
                A.resize(i?13122:4374);B.resize(A.size());
                auto U=sq(A);
                for(int j=0;j<A.size();j++)B[j]=(B[j]+(3-a)*U[j])%3;
                auto Z=sq(B);
                auto H=sq(U);
                V C(i?26244:13122),D(C.size());
                for(int j=0;3*j<C.size();j++){C[3*j]=A[j];D[3*j]=B[j];}
                for(int j=0;j<A.size();j++)C[n+j]=(C[n+j]+a*H[j]+(3-b)*Z[j])%3;
                if(i==0){
                    for(int j=0;j<n;j++){
                        if(H[j])for(int k=0;k+j<n;k++)if(A[k])C[2*n+j+k]=(C[2*n+j+k]+H[j]*A[k])%3;
                    }
                    auto F=sq(Z);
                    for(int j=0;j<n;j++)D[2*n+j]=(D[2*n+j]+b*F[j])%3;
                }else{
                    C.erase(C.begin(),C.begin()+19683);
                    D.erase(D.begin(),D.begin()+19683);
                    na=std::min(na,26244);nb=std::min(nb,26244);
                }
                A.swap(C);B.swap(D);
            }else{
                for(int k=6560;k>=0;k--){
                    int x=(k%3==0)? A[k/3] : 0;
                    int y=(k%3==0)? B[k/3] : 0;
                    A[k]=(x+a*l*A[k]+b*v*(B[k]+a*l*A[k]))%3;
                    B[k]=(y+a*l*x)%3;
                }
            }
            n*=3;ax=na;ay=nb;
        }
        int k=1;
        while(k<=6560&&(B[k]+p*l*A[k])%3==0)k++;
        int bound=std::min(ax,ay)-n/2;
        assert(k>2187 && k<=6560 && k<bound);
        return k;
    }
};
