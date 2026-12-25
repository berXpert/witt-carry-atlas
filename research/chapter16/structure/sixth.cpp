#define main ignored_main
#include "../ancestry/scan.cpp"
#undef main
using Row=array<int,9>;
int main(){
    constexpr int K=233, start=137, stop=start+243+4;
    cap=2*stop+1+717;
    for(int i=1;i<=15;i++)p3[i]=p3[i-1]*3;
    vector<P> cons(16,P(cap));
    for(int m=1;m<=15;m++){
        mpz_class c=1;
        for(int j=1;j<min(cap,p3[m]);j++){
            mpz_class scaled=c*729;
            assert(scaled%j==0);
            mpz_class t=(scaled/j)%2187;
            cons[m][j]=2187-t.get_ui();
            c=c*(p3[m]-j)/j;
        }
    }
    static int cols[stop+1][9][717]={};
    vector<P> zero(stop+1);
    for(int w=0;w<27;w++){
        State prev;
        vector<P> seen(5);
        for(int m=1;m<=stop;m++){
            P a=cons[min(m,15)];
            State next(1);
            for(int k=1;k<=min(6,m-1);k++){
                P y=power(prev[k-1],3,p3[k+1]);
                for(int j=0;j<cap;j++)a[j]+=2187-y[j]*p3[6-k];
                next.push_back(move(y));
            }
            if(m<=6)a[p3[m]]=0;
            for(auto& x:a){assert(x%729==0);x=x/729%3;}
            if(m<=2)a[p3[m]]=w/p3[3-m]%3; if(m==5)a[p3[m]]=w%3;
            if(m>=start)for(int j=0;j<717;j++)cols[m][w/3][j]+=a[2*m+1+j];
            next[0]=move(a);
            prev=move(next);
        }
    }
    for(int m=start;m<=stop;m++)for(int r=1;r<9;r++)for(int j=0;j<717;j++){
        int x=cols[m][r][j]-cols[m][0][j];
        if(j<484)assert(x%3==0);
        if(m>=start+243)assert((x+cols[m-243][r][j]-cols[m-243][0][j])%3==0);
    }
    Row c;
    for(int i=0;i<9;i++)c[i]=cols[359][i][716]%3;
    for(int i=0;i<9;i++){
        string row;cin>>row;assert(row.size()==9);
        if(!c[i])continue;
        if(row[i]=='0'){cout<<"rank 9"<<endl;return 0;}
        int a=c[i]*(row[i]-'0')%3;
        for(int j=i;j<9;j++)c[j]=(c[j]+6-a*(row[j]-'0'))%3;
    }
    assert(false);
}
