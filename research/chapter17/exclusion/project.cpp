// Keep only the degrees visible in a prescribed projection.
#define ATLAS20_NO_MAIN
#include "../twenty/census.cpp"

int main(int argc,char **argv){
    assert(argc==2);
    D=52488; H=80568-D+1;
    const int d=1944,h=H-13*d;
    ifstream in(argv[1]);
    string w,a,b;
    set<string> seeds;
    while(in>>w>>a>>b){
        assert(w.size()==14 && (w.substr(0,3)=="120" || w.substr(0,3)=="210"));
        assert(w.find_first_not_of("12",3)==string::npos && seeds.insert(w).second);
        assert(a.size()==3*d && b.size()==4*d);
        Poly A(h),B(h);
        for(int i=0;i<h;i++){A[i]=a[d+i]-'0';B[i]=b[2*d+i]-'0';}
        step(w,d,A,B);
    }
    assert(words.size()==262144);
    for(int stride:{27,9,1}){
        vector<string> rows;
        vector<int> positions;
        vector<int> used(H);
        for(auto &x:words)for(int t:x.row)if((t/2)%stride==0)used[t/2]=1;
        vector<int> index(H,-1);
        for(int i=0;i<H;i++)if(used[i]){
            index[i]=positions.size();
            positions.push_back(D+i);
        }
        for(auto &x:words){
            string r(positions.size(),0);
            for(int t:x.row)if(index[t/2]>=0)r[index[t/2]]=1+t%2;
            rows.push_back(move(r));
        }
        for(int cutoff:{80136,80315,80316,80567,80568}){
            int n=upper_bound(positions.begin(),positions.end(),cutoff)-positions.begin();
            map<int,int> count;
            ofstream out("proj-"+to_string(stride)+"-"+to_string(cutoff));
            for(int p=0;p<4;p++){
                unordered_multimap<Hash,int> groups;
                for(int i=0;i<int(rows.size());i++){
                    auto &x=rows[i];
                    Hash key=0;
                    for(int t=p;t<n;t+=4)key=key*1000003+x[t];
                    auto [it,end]=groups.equal_range(key);
                    for(;it!=end;it++){
                        int j=it->second;
                        if((words[i].b==0)==(words[j].b==0))continue;
                        int m=0,mask=0;
                        for(int t=0;t<n;t++)if(x[t]!=rows[j][t]){
                            mask|=1<<(t%4);
                            if(++m>3)break;
                        }
                        if(m>3||__builtin_ctz(15^mask)!=p)continue;
                        auto &u=words[j].w,&v=words[i].w;
                        count[mismatch(u.begin(),u.end(),v.begin()).first-u.begin()]++;
                        out<<u<<" "<<v<<"\n";
                    }
                    groups.emplace(key,i);
                }
            }
            cout<<stride<<" "<<cutoff<<" "<<n;
            for(auto [l,num]:count)cout<<" "<<l<<"="<<num;
            cout<<endl;
        }
    }
}
