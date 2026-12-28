#define main minus_main
#include "../cost35/minus.cpp"
#undef main
int pass(const Row &r,int p,int n){
    int l=r.a[0],s=mod(p-r.b[0]);
    if(!s)return 0;
    int v=mod(s*(r.b[1]+p*l*r.a[1]));
    int q=mod(-s*l*(s*l*(v-s*p)+v-l*r.a[1]));
    if(!q)return 0;
    for(int j=2;j<=n;j++)if(mod(r.b[j]+p*l*r.a[j]))return 0;
    return q;
}
void scan(const Row &r,int n){
    if(n==14){
        for(int b:masks[9*code(r)+slot(r)]){
            int j=b/2,p=1+b%2;
            Row x=suffix(r,j,14);
            int q=pass(x,p,19);
            if(!q)continue;
            for(int i=9;i>=0;i--)w+=char('1'+(j>>i&1));
            int prefix=0,s=mod(p-x.b[0]);
            for(int i=0;i<11;i++)prefix=2*prefix+w[i]-'1';
            string tail=w.substr(11);
            cout<<prefix<<" "<<tail<<" "<<p<<" "<<s<<" "<<q<<"\n";
            for(auto &c:tail)c='1'+'2'-c;
            cout<<2047-prefix<<" "<<tail<<" "<<3-p<<" "<<3-s<<" "<<q<<"\n";
            w.resize(29);
        }
        return;
    }
    for(int p:{1,2})for(int q:{1,2}){
        w+=char('0'+p);w+=char('0'+q);
        scan(step(r,p,q,n),n+1);
        w.resize(w.size()-2);
    }
}
int main(){
    for(int k=0;k<N;k++){
        Row r{};r.a[0]=2;
        int m=k;
        for(int i=5;i>0;i--){r.b[i]=m%3;m/=3;r.a[i]=m%3;m/=3;}
        r.b[0]=m;
        for(int j=0;j<1024;j++){
            Row x=r;
            for(int i=0;i<5;i++)x=step(x,1+((j>>(9-2*i))&1),1+((j>>(8-2*i))&1),5);
            for(int p:{1,2})if(pass(x,p,5)){
                for(int a6=0;a6<9;a6++){
                    Row y=r;y.a[6]=a6/3;y.b[6]=a6%3;
                    if(pass(suffix(y,j,6),p,6))masks[9*k+a6].push_back(2*j+p-1);
                }
            }
        }
    }
    w.reserve(40);w="1";scan(Row{{2},{1}},0);
}
