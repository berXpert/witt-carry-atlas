#define main ignored_main
#include "../ancestry/scan.cpp"
#undef main
using Row=array<int,9>;
int main(){
    constexpr int K=233, start=127, stop=start+243+4;
    cap=2*stop+1+K;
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
    int results[stop+1][81][5]={};
    vector<P> zero(stop+1);
    for(int w=0;w<81;w++){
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
            if(m<=4)a[p3[m]]=w/p3[4-m]%3;
            if(w==0){
                zero[m]=a;
                if(m>=start)assert(equal(a.begin(),a.begin()+K+1,zero[start].begin()));
            }
            if(m>=start){
                P delta;
                for(int j=0;j<=2*m;j++)assert(a[j]==zero[m][j]);
                for(int j=2*m+1;j<=2*m+K;j++)delta.push_back((a[j]+3-zero[m][j])%3);
                if(m<start+5)seen[m-start]=delta;
                if(m>=start+243)for(int j=0;j<K;j++)assert((delta[j]+seen[m-start-243][j])%3==0);
            }
            for(int i=1;i<=min(5,m-1);i++)results[m][w][i-1]=a[p3[i]+2*(m-i)];
            next[0]=move(a);
            prev=move(next);
        }
    }
    for(int m=4;m<=stop;m++){
        Row basis[9]={};
        int rank=0;
        for(int k=-1;k<min(5,m-1);k++)for(int s=0;s<9;s++){
            Row c;
            for(int r=0;r<9;r++)c[r]=k<0?1:results[m][9*r+s][k];
            for(int i=0;i<9;i++)if(c[i]){
                if(!basis[i][i]){basis[i]=c;rank++;break;}
                int a=c[i]*basis[i][i]%3;
                for(int j=i;j<9;j++)c[j]=(c[j]+6-a*basis[i][j])%3;
            }
        }
        assert(rank==(m==4?4:m==5?7:m==359?8:9)); if(m==359) for(auto row:basis){for(int x:row)cout<<x; cout<<endl;}
    }
    cout<<"done"<<endl;
}
