// Enumerate exact supports, then nonzero column images up to GL(4,3).
#include <algorithm>
#include <array>
#include <iostream>
#include <vector>
using namespace std;
using Row=array<int,23>;
int add3[81][81],neg[81],image[23];
long long visits;
struct Rule { int n=0,j[23],c[23]; };
vector<Rule> rules[23];

bool extend(int k,int span,int n) {
    ++visits;
    if(k==n) return true;
    bool used[81]={};
    int end=span+(span<81), left=end-1;
    for(auto &r:rules[k]) {
        int a=0;
        for(int i=0;i<r.n;i++) {
            int v=image[r.j[i]];
            a=add3[a][r.c[i]==1?v:neg[v]];
        }
        if(a && !used[a]) {
            used[a]=true;
            if(!--left) return false;
        }
    }
    for(int a=1;a<end;a++) if(!used[a]) {
        image[k]=a;
        if(extend(k+1,a==span?3*span:span,n)) return true;
    }
    return false;
}

int main(int argc,char**argv) {
    if(argc!=3)return 2;
    int rows=stoi(argv[1]),limit=stoi(argv[2]);
    for(int i=0;i<81;i++) for(int j=0;j<81;j++)
        for(int t=1;t<81;t*=3) add3[i][j]+=((i/t+j/t)%3)*t;
    for(int i=0;i<81;i++) neg[i]=add3[i][i];
    vector<Row>D(rows);
    vector<int> support;
    int forced=0;
    for(auto &d:D) {
        int mask=0;
        for(int j=0;j<23;j++){
            if(!(cin>>d[j])||d[j]<0||d[j]>2)return 2;
            if(d[j])mask|=1<<j;
        }
        support.push_back(mask);
        if(__builtin_popcount(mask)==1)forced|=mask;
    }
    cout<<"forced "<<__builtin_popcount(forced)<<endl;
    for(int n=__builtin_popcount(forced);n<=limit;n++){
        int valid=0;
        visits=0;
        for(int S=0;S<(1<<23);S++) {
            if((S&forced)!=forced||__builtin_popcount(S)!=n)continue;
            if(any_of(support.begin(),support.end(),[S](int a){return !(a&S);}))continue;
            valid++;
            // Remove last columns greedily to retain many early constraints.
            vector<int> B(n);
            int mask=S;
            for(int k=n-1;k>=0;k--){
                int best=-1;
                for(int j=0;j<23;j++) if(mask>>j&1) {
                    int c=0;
                    for(int a:support)if(!(a&((S^mask)|(1<<j))))c++;
                    if(c>best)best=c,B[k]=j;
                }
                mask^=1<<B[k];
                rules[k].clear();
            }
            for(auto &d:D) {
                int k=n-1;
                while(!d[B[k]])k--;
                Rule r;
                for(int j=0;j<k;j++) if(d[B[j]]) {
                    r.j[r.n]=j;
                    r.c[r.n++]=3-d[B[j]]*d[B[k]]%3;
                }
                rules[k].push_back(r);
            }
            if(extend(0,1,n)){
                for(int i=0;i<n;i++)cout<<B[i]<<"="<<image[i]<<(i+1<n?" ":"");
                cout<<endl;
                return 1;
            }
        }
        cout<<"size "<<n<<" covers "<<valid<<" nodes "<<visits<<endl;
    }
}
