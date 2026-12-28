    // Counters by derivative test, then first graph hit per structural path.
    int checked[3]{},hits[3]{};
    std::vector<std::string> winners;
    void hit(int j,int code,const Row& A,const Row& B){
        int m=j==0?81:j==1?243:729,cap=2*m/3;
        for(const auto& job:jobs[j][code]){
            checked[j]++;
            int v[486]{};
            auto apply=[&](const auto& r,const Row& a){
                for(auto [scale,c]:r)
                    for(int i=0;i*scale<cap;i++)v[i*scale]+=c*a[m+i];
            };
            if(j==2)for(auto [scale,c]:job.U)assert(scale>=3);
            apply(job.U,A); apply(job.V,B);
            int k=54*m;
            for(auto [i,c]:job.D){
                if(i%81)k=std::min(k,i);
                else v[i/81]+=c;
            }
            for(int i=0;i<cap;i++)if(v[i]%3){k=std::min(k,81*i);break;}
            if(k>=51*m){
                hits[j]++;
                winners.push_back(job.word);
                assert(k==51*m && v[k/81]%3==1);
                auto s=job.word.substr(job.word.size()-12);
                assert(s=="112112121222" || s=="221221212111");
            }
        }
    }
    void graph(const Row& A,const Row& B,int code){
        hit(1,code,A,B);
        for(int i=1;i<=2;i++)for(int j=1;j<=2;j++){
            int z=4*code+2*(i-1)+j-1;
            if(jobs[2][z].empty())continue;
            Row U=B;add(U,mul(A,A,728),0,-i,728);
            Row X=cube(A),Y=cube(U);
            add(X,mul(X,A,728),486,i,1214);
            add(X,mul(U,U,728),486,-j,1214);
            add(X,mul(cube(A),mul(A,A,242),242),972,1,1214);
            add(Y,mul(Y,U,242),972,j,1214);
            hit(2,z,X,Y);
        }
    }
    int counts[5]{};
    static int first(const Row& a,int n,int start=0){
        for(int i=start;i<n;i++)if(a[i])return i;
        return n;
    }
    static Row shift(const Row& a,int j,int n){
        Row r{};
        for(int i=0;i<n;i++)r[i]=a[i+j];
        return r;
    }
    void tie(Row A,Row B,int h,int delta,Row da={},Row db={}){
        const int n=h==729 ? 1024 : 5*h/3;
        if(h<729){
            assert(B[0]);
            if(B[0]==2)for(int i=0;i<N;i++){
                A[i]=2*A[i]%3; B[i]=2*B[i]%3;
            }
            int d=h+delta;
            da=deriv(A,d+n-1); db=deriv(B,d+n-1);
            assert(first(da,d+n)==d && first(db,d+n)>d);
            da=shift(da,d,n); db=shift(db,d,n);
        }
        assert(B[0]==1 && da[0] && !db[0]);
        Row F=B;
        add(F,mul(A,A,n-1),0,-1,n-1);
        assert(first(F,n)>=2*h/3);
        Row R=F;
        add(R,B,0,1,n-1);
        // Numerator of K with denominator da.
        Row K=mul(mul(A,F,n-1),da,n-1);
        add(K,mul(R,db,n-1),0,1,n-1);
        Row Z=mul(B,B,n-1);
        add(Z,mul(F,F,n-1),0,1,n-1);
        Row W{};
        for(int i=0;i<n;i+=3) W[i]=F[(i+2*h)/3];
        add(W,mul(cube(A),Z,n-1),0,-1,n-1);
        int k=first(K,n),v=first(W,n);
        if(!(k<n && k+delta>0 && k+delta<n))std::cerr<<"bad K "<<h<<" "<<k<<" "<<v<<" "<<delta<<"\n";
        assert(k<n && k+delta>0 && k+delta<n);
        if(std::min(k,v)<h){
            if(v<k){counts[0]++;return;}
            if(k<v && v>=h){counts[1]++;return;}
            assert(k<v);
            while(k<v){k+=2*h;v*=3;h*=3;}
            assert(v<k);counts[2]++;return;
        }
        Row D=mul(W,da,n-1);
        add(D,K,0,-1,n-1);
        int c=D[h]*da[0]%3;
        for(int i=h;i<n;i++)D[i]=(D[i]+(3-c)*da[i-h])%3;
        int r=first(D,n,h+1)-h,l=first(W,n,h+1)-h;
        if(!(r<n-h && 3*l>r))std::cerr<<"offset "<<h<<" "<<delta<<" "<<k<<" "<<v<<" "<<r<<" "<<l<<"\n";
        assert(r<n-h && 3*l>r);
        counts[3]++;
    }

    void entry(Row P,Row Q,int sign){
        const int n=1024,b=486,q=n-b,d=243+delta;
        assert(q+d<=815);
        for(int i=0;i<N;i++){P[i]=P[i]*sign%3; Q[i]=Q[i]*sign%3;}
        Row H=Q;add(H,mul(P,P,n-1),0,1,n-1);
        Row X=cube(P),Y=cube(H);
        Row P4=mul(X,P,q-1);
        add(X,P4,b,-1,n-1);
        add(X,mul(H,H,q-1),b,-1,n-1);
        add(X,mul(P4,P,n-1-2*b),2*b,1,n-1);
        Row dp=shift(deriv(P,d+q-1),d,q),dq=shift(deriv(Q,d+q-1),d,q);
        Row dh=dq;add(dh,mul(P,dp,q-1),0,-1,q-1);
        Row dx=mul(H,dh,q-1);
        add(dx,mul(cube(P),dp,q-1),0,-1,q-1);
        add(dx,mul(P4,dp,q-1-b),b,-1,q-1);
        Row dy{};
        add(dy,mul(Y,dh,q-1),b,1,n-1);
        add(Y,mul(Y,H,n-1-2*b),2*b,1,n-1);
        tie(X,Y,729,delta,dx,dy);
    }
    void seed(const Record& rec,int index){
        Row A=extract(rec,229,653),B=extract(rec,882,491);
        int a=first(deriv(A,200),201),b=first(deriv(B,300),301);
        assert(a>=80 && a<=115 && b>a);
        if(B[0])tie(A,B,81,a-81);
        else{
            int w=first(B,300);
            assert(b-a>w && a-81+w>0 && a-81+w<135);
        }
        hit(0,index,A,B); delta=a-81;
        run(rec,index);
    }
    int delta=0;
    void next(const Row& A,const Row& B,int code){
        int a=1+(code/2)%2,b=1+code%2;
        graph(A,B,code); int beta=(B[0]+a)%3;
        if(!beta && a!=b)tie(A,B,243,delta);
        if(!B[0]){
            int w=first(B,400);
            if(w>=243){
                { counts[4]++; for(int sign:{1,2})entry(A,B,sign); }
            }
        }
    }
};
int main(int argc,char** argv){
    load();
    for(int z=0;z<atoi(argv[2]);z++){
        Reduced t;
        std::ifstream f(std::string(argv[1])+"/"+std::to_string(z),std::ios::binary);
        for(int i=0;i<512;i++){
            Record r;f.read((char*)r.data(),r.size());assert(f.good());
            t.seed(r,i);
        }
        std::cout<<z; for(auto c:t.counts)std::cout<<" "<<c;
        for(int j=0;j<3;j++){
            assert(t.checked[j]==(j==0?224:640));
            std::cout<<" "<<t.hits[j];
        }
        std::cout<<std::endl;
        for(const auto& w:t.winners)std::cout<<w<<" ";
        std::cout<<std::endl;
    }
}
