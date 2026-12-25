// Reuse the pair recurrence at three consecutive horizons.
#define main scan_main
#include "../ancestry/scan.cpp"
#undef main
#include "pair.inc"
void descend(const string& v, const P& a, const P& b, int d, int i){
    if(i==3)return;
    for(int p:{1,2})for(int q:{1,2}){
        cap=array<int,3>{9,24,69}[i]*d;
        auto [x,y]=step(a,b,p,q);
        string w=v+to_string(p)+to_string(q);
        P s=power(x,2,3);
        cout<<w<<" "<<cap;
        for(int c:{1,2}){
            int j=0;
            while(j<cap&&(y[j]+(3-c)*s[j])%3==0)++j;
            cout<<" "<<j;
        }
        cout<<"\n";
        descend(w,x,y,d,i+1);
    }
}
int main(){
    for(int j=1;j<18;j++)p3[j]=3*p3[j-1];
    string v; int d;
    while(cin>>v>>d){
        assert(v.size()==13);
        cap=4*d;
        State st;
        P y{1,1};
        for(int j=1;j<=15;j++){
            int mod=p3[j+1];
            y=power(y,3,mod);
            P f(cap);
            for(int i=1;i<min(cap,p3[j]);i++)f[i]=(mod-y[i])%mod/3;
            st.push_back(move(f));
        }
        for(char c:v)st=child(st,c-'0');
        P a=st[0],b=child(st,0)[0];
        for(int i=0;i<cap;i++)b[i]=(b[i]+3-a[i])%3;
        assert(ord(a)==d&&(!ord(b)||ord(b)>=2*d));
        descend(v,a,b,d,0);
    }
}
