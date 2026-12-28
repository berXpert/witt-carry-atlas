"""Extend the audited depth-two pullback to all tied errors and both signs."""
from pathlib import Path
src=Path('../cost35/routes.cpp').read_text()
src=src[:src.index('    while(std::cin')] + r'''
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);
    bool plus=argc>1;
    int p=0;
    while(std::cin>>w && w!="delay"){
        if(plus){
            int k=std::stoi(w),a,b;
            std::cin>>w>>p>>a>>b;
            for(int i=0;i<11;i++)w=char('1'+((k>>i)&1))+w;
            s=1;g=d=0;
        }else std::cin>>s>>g>>d;
        int n=plus?19:20;
        assert(w.size()==2*n+1 && d>=0 && d<=2 && (g==1 || !d));
        int digit[41],z[21]{};
        for(int i=0;i<=2*n;i++)digit[i]=s*(w[i]-48)%3;
        int v=digit[0],l=3-v;
        for(int i=1;i<=n;i++)z[i]=v=mod(v-digit[2*i-1]);
''' + src[src.index('        bool wide='):]
src=src.replace('int main()', 'int main(int argc,char**)').replace('cap=power(19-d)','cap=plus?power(15):power(19-d)')
src=src.replace('for(int j=0;j<d;j++){','''if(plus){x=Poly{mod(p*l)};y=Poly{1};}
        long long ex[21]{},ey[21]{};
        auto record=[&](int i,int h,const Poly &a){
            int k=first(a);
            if(k<20 && 729*power(i-8+h+k)<=cap)
                (h?ey:ex)[i]=a[k]*(729*power(i-8+h+k));
        };
        for(int j=0;j<d;j++){''')
first=src[src.index('        auto first='):src.index('        auto restrict_cut')]
src=src.replace(first,'').replace('        auto record=',first+'        auto record=')
src=src.replace('for(int i=20;i>7;i--){','''for(int i=n;i>7;i--){
            record(i,0,x);record(i,1,y);''')
src=src[:src.index('        assert(2*cut')] + r'''
        assert(plus || 2LL*cut<cap);
        bool tied=(wide?729LL:410LL)*power(first(x))==cut;
        Poly A{l},B{digit[0]},err{};
        for(int i=1;i<=n;i++){
            int a=digit[2*i-1],b=digit[2*i],u=A[1],t=B[1]+a*l*u;
            auto weight=[&](long long m){return m==cut?1:m==2LL*cut?2:0;};
            int r=weight(ex[i]),h=weight(ey[i]);
            if(r||h){
                int v=z[i];
                err[0]+=r*(-b*(t*t+v*a*u*u))+h*(-a*u*u+b*v*v);
                for(int j=1;j<=16;j++){
                    int f=A[j+1],z1=B[j+1]+a*l*f,z0=B[j]+a*l*A[j];
                    err[j]+=r*b*(t*z1+v*a*u*f)+h*(a*u*f+b*v*z0);
                }
            }
            if(i==n)break;
            B[0]=z[i];
            for(int j=1;j<20;j++)B[j]=mod(B[j]+a*l*A[j]);
            for(int j=19;j>=1;j--)A[j]=mod(A[j]+a*l*A[j-1]+b*z[i]*(B[j-1]+(j==1?z[i]:0)));
        }
        for(int sign=1;sign<=(plus?1:2);sign++){
            int prefix=0;
            for(int i=0;i<11;i++)prefix=2*prefix+(w[i]-48)*sign%3-1;
            std::cout<<prefix<<" ";
            for(int i=11;i<15;i++)std::cout<<(w[i]-48)*sign%3;
            for(int c:x)std::cout<<c;
            for(int c:y)std::cout<<c;
            std::cout<<d<<tied;
            for(int j=0;j<=16;j++)std::cout<<mod(sign*s*err[j]);
            std::cout<<plus<<" "<<cut<<" 0 0\n";
        }
    }
}
'''
print(src)
