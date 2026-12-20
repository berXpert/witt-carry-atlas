#include "target.hpp"
int H(int l){return l==0?1:(l%2?2:4)*p3((l-1)/2);}
using Sites=set<int>;
struct Prefix{string runs;int p,last;};
vector<Prefix> options[9][N];
void forward(Sites u,int m,string s,int p,int last){
   if(m>0)for(int x:u)options[m][x].push_back({s,p,last});
   if(m==7&&!last)return;
   Sites t;
   for(int x:u)for(int b=1;b<=2;b++)t.insert(A[x][b+1]);
   if(m<7)forward(t,m+1,s+"X",p,last+1);
   if(last){
      Sites z;
      for(int x:u)for(x=A[x][1];z.insert(x).second;x=A[x][1]){}
      forward(z,m,s+"0",p*H(last),0);
   }
}
int peak[5]; long long verified[5],overflows;
string suffixShape(){
  string t;
  for(int i=letters.size()-1;i>=0;i--){
    if(letters[i])t+='X';
    else if(t.empty()||t.back()!='0')t+='0';
  }
  return t;
}
int weight(int p,int last){
  for(int i=letters.size()-1;i>=0;i--){
    if(letters[i])last++;
    else{p*=H(last);last=0;}
  }
  return p*H(last);
}

map<string,int> candidates;
int cindex[N];
ofstream products("products.txt");
void visitword(int x,int m){
    calls++;maxdepth=max(maxdepth,int(letters.size()));
    if(calls%1000000==0){cerr<<calls<<" m "<<m<<" length "<<letters.size()<<" max "<<maxdepth<<" current ";for(auto b:letters)cerr<<b;cerr<<endl;}
    if(calls>200000000||letters.size()>600){cerr<<"stop "<<x<<" ";for(auto b:letters)cerr<<b;cerr<<endl;abort();}
    if(m>6)return;
    bool ok=false;
    for(auto &p:options[7-m][x])if(weight(p.p,p.last)<=144){ok=true;break;}
    if(!ok)return;
    if(test(x)){
        for(auto &p:options[7-m][x])if(weight(p.p,p.last)<=144){
           string suffix=suffixShape(), word=p.runs+suffix; int n=0,k=0;
           for(char c:word+'0'){
              if(c=='X')n++;
              else{if(n&&n%2==0)k++;n=0;}
           }
           if(!k)continue;
           assert(k<=4);
           int bound=low*high;
           assert(low<=243&&high<=243&&bound<=K&&bound>243);
           string tail(letters.rbegin(),letters.rend());for(auto &c:tail)c+=48;
           products<<p.runs<<" "<<x<<" "<<tail<<" "<<low<<" "<<high<<"\n";
           if(low==244||high==244){
              assert((low==244&&high==2)||(high==244&&low==2));
              bound=0;overflows++;
           }
           verified[k]++;peak[k]=max(peak[k],bound);
        }
        good[A[x][0]]++;return;
    }
    fail[A[x][0]]++;
    if(A[x][0]<=2){
        assert(A[x][0]==2);string word(letters.rbegin(),letters.rend());for(auto &c:word)c+=48;
        candidates[word]|=1<<(cindex[x]);solved++;return;}
    for(auto [y,b]:pred[x]){
        int mm=m+(b!=0);
        if(mm>=10)continue;
        st.push_back(x);letters.push_back(b);visitword(y,mm);letters.pop_back();st.pop_back();
    }
}

int main(){
    setup();forward({root,sat},0,"",1,0);int n=0;
    for(int i=0;i<N;i++)if(A[i][0]==2)cindex[i]=n++;
    assert(n==6 && A[0][1]==0 && A[0][0]==244);
    auto e=transfer(transfer(limit[0],0,244,244),0,244,244);
    for(int j=1;j<L;j++)assert(e[j]>K);
    // A zero-only tail either reaches state 0 immediately (then
    // stabilizes within 2 more steps), or never returns to overflow.
    for(int x=0;x<N;x++){
        int y=A[x][1];
        if(y!=0)assert(A[y][0]<244 && A[A[y][1]][0]<244 && A[y][1]!=0);
        int zmax=x==0?2:y==0?3:0;
        for(int z=0;z<=zmax;z++){
            int u=x;
            for(int i=0;i<z;i++){st.push_back(u);letters.push_back(0);u=A[u][1];}
            if(A[u][0]==244){
                for(auto [a,b]:pred[x])if(b){
                    st.push_back(x);letters.push_back(b);visitword(a,1);
                    letters.pop_back();st.pop_back();
                }
            }
            st.clear();letters.clear();
        }
    }
    for(int k=1;k<=4;k++)cerr<<"peak "<<k<<" "<<peak[k]<<" "<<verified[k]<<endl;
    cerr<<"overflow comparisons "<<overflows<<endl;
    for(auto &kv:candidates)cout<<kv.first<<" "<<kv.second<<"\n";
    cerr<<"calls "<<calls<<" solved "<<solved<<" unique "<<candidates.size()<<endl;
}
