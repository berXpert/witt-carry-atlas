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
        add(Y,mul(Y,U,728),2916,j,3644);
        savedX=X;savedY=Y;
        test(X,Y,tail.substr(2),p,prefix,original);
    }
    void test(const Row& X,const Row& Y,std::string tail,int p,int prefix,std::string original){
        int l=X[0],v=Y[0],a[8],b[8],z[8];

        for(int i=0;i<8;i++){
            a[i]=tail[2*i]-48;b[i]=tail[2*i+1]-48;
            v=(v+3-a[i])%3;
            z[i]=v;

        }
        int cx[9]={p*l},cy[9]={1};
        int cut=177147,xf=0,xf1=0,yh=0,xg=0;
        auto cap=[&](int u,int v){
            long long mult=1;
            for(int j=0;j<=8;j++,mult*=3){
                if(cx[j]%3)cut=std::min<long long>(cut,u*mult);
                if(cy[j]%3)cut=std::min<long long>(cut,v*mult);
            }
        };
        int radius=1594323;
        for(int i=7;i>=0;i--){
            cap(radius,3*radius); radius/=3; if(i==0){xf=cx[0];xf1=cx[1];yh=cy[0];}if(i==1)xg=cx[0];
            for(int j=8-i;j>=0;j--){
                int x=cx[j],y=cy[j];
                cx[j]=(x*a[i]*l*(1+b[i]*z[i])+(j?cx[j-1]+a[i]*l*cy[j-1]:0))%3;
                cy[j]=(x*b[i]*z[i]+(j?cy[j-1]:0))%3;
            }
        }
        cap((1+(original[3]-48)*Y[0])%3?410:729,729);
        auto value=[&](int k){
            int c=0;
            for(int j=0;j<=8;j++){
                if(k<729)c+=cx[j]*X[2187+k]+cy[j]*Y[2187+k];
                if(k%3)break;
                k/=3;
            }
            return c%3;
        };
        if(!value(0))return;
        int k=1;
        int step=1;
        for(int j=0;j<8 && !cx[j] && !cy[j];j++)step*=3;
        for(k=step;k<cut;k+=step)if(value(k))break;
        if(k>=cut && cut==729 && !cx[0]){
            int u=X[1458],h=(Y[1458]+a[0]*l*u)%3;
            int f=-b[0]*(h*h+z[0]*a[0]*u*u);
            if((value(729)+cy[0]*Y[2916]+xf*f)%3){
                hist[729]++;
                if(trace)std::cout<<"boundary "<<prefix<<" "<<original<<" "<<p<<"\n";
                return;
            }
        }
        if(k>=cut && cut==2187 && !cx[1]){
            int u=X[1458],t=(Y[1458]+a[0]*l*u)%3;
            int f=-b[0]*(t*t+z[0]*a[0]*u*u);
            int h=-a[0]*u*u+b[0]*z[0]*z[0];
            int r=(u+a[0]+12-b[0]*z[0]*z[0])%3;
            int j=(t+a[1]*l*r)%3;
            int g=-b[1]*(j*j+z[1]*a[1]*r*r);
            if((value(2187)+cy[1]*Y[2916]+xf1*f+yh*h+xg*g)%3){
                hist[2187]++;
                if(trace)std::cout<<"boundary2 "<<prefix<<" "<<original<<" "<<p<<"\n";
                return;
            }
        }
        if(k>=cut){
            if(trace)std::cout<<"gap "<<prefix<<" "<<original<<" "<<p<<" "<<cut<<" "<<cx[1]<<" "<<cy[1]<<"\n";
            hist[0]++;
        }else hist[k]++;
    }
};
