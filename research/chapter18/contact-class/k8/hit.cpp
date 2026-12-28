// Input is a stripped pair at nine or eleven units, optional independent
// 13-unit A, and the remaining suffix. Use K6 below the sparse range.
#include "pair.hpp"
#include <algorithm>
int main(){
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    string row,t;
    while(cin>>row>>t){
        bool direct=row.size()==2972, high=row.size()==3430,deep=row.size()!=648;
        int h=direct?1486:deep?972:324,m=direct?729:h/4,cap=(high||direct)?2271:deep?2187:729;
        assert(row.size()==2*h+(high?1486:0) && t.size()==(direct?8:deep?10:12));
        Row a(h),b(h);
        for(int i=0;i<h;i++){a[i]=row[i]-48;b[i]=row[h+i]-48;}
        int e=direct?757:0,f=e,x=a[0],s=b[0];
        for(int j=0;j<t.size();j+=2){
            int p=t[j]-48,q=t[j+1]-48,z=(s+3-p)%3;
            s=z;
            if(!j && !direct) {
                step(a,b,m,p,q,3*m);
                e=f=3*m;
                m*=3;
                if(high){
                    a.resize(1486);
                    for(int i=0;i<1486;i++){
                        if(i<1458)assert(a[i]==row[1944+i]-48);
                        a[i]=row[1944+i]-48;
                    }
                    e=757;
                }
                continue;
            }
            int E=e;
            if(high && m==729)assert(z==0);
            else if(q*z%3==2)E=min({3*e,f,e+2*m/3,m+2*e});
            int F=min(3*min(e,f),2*m+min(e,f));
            e=min({cap,E,3*m});
            f=min({cap,F,3*m});
            if(3*cap>m){
                step(a,b,m,p,q,min(cap,3*m));
            }else{
                // Only the centered terms can enter the next step.
                if(a.size()>cap){
                    a=Row(a.begin()+m,a.begin()+m+cap);
                    b=Row(b.begin()+m,b.begin()+m+cap);
                }
                for(int r=cap-1;r>=0;--r){
                    int X=p*x*(1+q*z)*a[r]+q*z*b[r], W=0;
                    if(r%3==0){
                        X+=a[r/3];
                        W=b[r/3]+p*x*a[r/3];
                    }
                    a[r]=X%3;b[r]=W%3;
                }
            }
            m*=3;
        }
        assert(m==59049 && x*s && a.size()==cap);
        int n=min(e,f);
        int r=0;
        for(;r<n;++r){
            int v=2*x*a[r]+s*b[r];
            if(r%3==0)v+=s*a[r/3]+x*b[r/3];
            if(v%3){cout<<r<<' '<<v%3<<'\n';break;}
        }
        if(r==n)cout<<n<<" 0\n";
    }
}
