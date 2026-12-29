// Padded pair recurrence. precision is certified separately by pullback.
#include "pair.hpp"
#include <algorithm>
int main(){
    string row,t;
    int n;
    while(cin>>row>>t>>n){
        bool shallow=n<0; if(shallow)n=-n;
        assert((row.size()==648 || row.size()==1944) && t.size()==(row.size()==648?16:14) && n<=39366);
        int h=row.size()/2; Row a(h),b(h);
        for(int i=0;i<h;i++){a[i]=row[i]-48;b[i]=row[h+i]-48;}
        int x=a[0],s=b[0],m=h/4;
        for(int j=0;j<t.size();j+=2){
            int p=t[j]-48,q=t[j+1]-48;
            s=(s+3-p)%3;
            if(shallow?m<=243:m<3*n){
                step(a,b,m,p,q,m==81?243:min(n,3*m));
            }else{
                if((shallow && m==729) || a.size()>n){
                    a.resize(m+n);b.resize(m+n);
                    a=Row(a.begin()+m,a.begin()+m+n);
                    b=Row(b.begin()+m,b.begin()+m+n);
                }
                for(int i=n-1;i>=0;--i){
                    int v=p*x*(1+q*s)*a[i]+q*s*b[i],u=0;
                    if(i%3==0){
                        v+=a[i/3];
                        u=b[i/3]+p*x*a[i/3];
                    }
                    a[i]=v%3;b[i]=u%3;
                }
            }
            m*=3;
        }
        assert(m==531441 && s && a.size()==n);
        int i=0;
        for(;i<n;i++){
            int v=2*x*a[i]+s*b[i];
            if(i%3==0)v+=s*a[i/3]+x*b[i/3];
            if(v%3){cout<<i<<" "<<v%3<<endl;break;}
        }
        if(i==n)cout<<n<<" 0"<<endl;
    }
}
