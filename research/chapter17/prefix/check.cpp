// Reuse the two-unit transfer. Check the prefix implication independently.
#define CH17_TRANSFER_ONLY
#include "../holdout/test.cpp"
#include <set>
#include <sstream>

constexpr int D=17496, K=26784;
const P four{26694,26721,26739,26766};
const P six{26712,26736,26739,26748,26766,26778};
struct Need {int n; P degrees;};
vector<Need> constraints;
int hits(const P &degrees,const P &chosen){
    int n=0;
    for(int t:chosen)n+=binary_search(degrees.begin(),degrees.end(),t);
    return n;
}
// Any extension meeting the first unsatisfied constraint must include
// some as-yet unchosen member of its support. Try them all.
bool possible(P chosen,int limit){
    for(auto &c:constraints){
        int missing=c.n-hits(c.degrees,chosen);
        if(missing<=0)continue;
        if(int(chosen.size())+missing>limit)return false;
        for(int t:c.degrees)if(find(chosen.begin(),chosen.end(),t)==chosen.end()){
            chosen.push_back(t);
            if(possible(chosen,limit))return true;
            chosen.pop_back();
        }
        return false;
    }
    return true;
}
int main(int argc,char**argv){
    assert(argc==2);
    target=18; dFinal=D;
    ifstream in(argv[1]);string w,a,b;
    set<string> words;
    while(in>>w>>a>>b){
        assert(w.size()==12 && (w.substr(0,3)=="120"||w.substr(0,3)=="210"));
        assert(w.find_first_not_of("12",3)==string::npos && words.insert(w).second);
        const int d=648;
        assert(a.size()==3*d && b.size()==4*d);
        P A(2*d),B(2*d);
        for(int i=0;i<2*d;i++){A[i]=a[d+i]-'0';B[i]=b[2*d+i]-'0';}
        int beta=w[3]-'0';
        for(int i=4;i<int(w.size());i+=2)beta=(beta+3-(w[i]-'0'))%3;
        walk(w,beta,d,A,B);
    }
    assert(W.size()==65536);
    sort(W.begin(),W.end(),[](const Word &x,const Word &y){
        int c=x.row.compare(0,26865-D+1,y.row,0,26865-D+1);
        return c?c<0:x.w<y.w;
    });
    for(int cutoff:{K,26865}){
        int first=0,distinct=1;
        for(int i=1;i<int(W.size());i++){
            auto &x=W[i-1], &y=W[i];
            int diff=mismatch(x.row.begin(),x.row.begin()+cutoff-D+1,y.row.begin()).first-x.row.begin()+D;
            if(diff>cutoff){
                if(distinct==i)cout<<"same readings "<<x.w<<" "<<y.w<<" flag "<<x.flag<<"\n";
                assert(x.flag==y.flag);
            }else distinct++;
            if(x.flag!=y.flag && diff>first){
                first=diff;
                if(first==cutoff)cout<<"first differ at "<<cutoff<<" "<<x.w<<" "<<y.w<<"\n";
            }
        }
        assert(first==K && (cutoff>K || distinct==62788));
        cout<<"through "<<cutoff<<" first flag cutoff "<<first<<" distinct "<<distinct<<"\n";
    }
    P core;
    for(int t=D;t<=K;t+=27)
        for(auto &x:W)if(x.row[t-D]!=W[0].row[t-D]){core.push_back(t);break;}
    assert(core.size()==37);
    cout<<"core";for(int t:core)cout<<" "<<t;cout<<"\n";
    vector<string> rows;
    for(auto &x:W){string s;for(int t:core)s+=x.row[t-D];rows.push_back(s);}
    int crossZero=0;
    map<int,P> counts;
    set<string> pairs;
    for(int r=0;r<4;r++){
        // Split into four disjoint strings. Use exact string equality.
        unordered_multimap<string,int> groups;
        for(int i=0;i<int(W.size());i++){
            string key;
            for(int k=r;k<int(core.size());k+=4)key+=rows[i][k];
            auto [it,end]=groups.equal_range(key);
            for(;it!=end;it++){
                int j=it->second;
                auto &x=W[i], &y=W[j];
                if(x.flag==y.flag)continue;
                int m=0,mask=0;
                for(int k=0;k<int(core.size());k++)if(rows[i][k]!=rows[j][k]){
                    mask|=1<<(k%4);
                    if(++m==4)break;
                }
                if(m==4 || (mask & ((1<<r)-1))!=((1<<r)-1))continue;
                int l=mismatch(x.w.begin(),x.w.end(),y.w.begin()).first-x.w.begin();
                P extra,full;
                int d9=m,d3=m;
                for(int t=D;t<=K;t++)if(x.row[t-D]!=y.row[t-D]){
                    full.push_back(t);
                    if(t%27){
                        extra.push_back(t);
                        d9+=t%9==0;d3+=t%3==0;
                    }
                }
                if(!counts.count(l))counts[l]=P(4);
                auto &c=counts[l];
                c[0]++;c[1]+=d9<=3;c[2]+=d3<=3;c[3]+=full.size()<=3;
                if(l<12){
                    assert(m+hits(extra,four)>=4);
                    if(!m){
                        crossZero++;
                        cout<<"core collision "<<x.w<<" "<<y.w<<"\n";
                    }
                }
                if(full.size()>3){
                    assert(m+hits(extra,six)>=4);
                    constraints.push_back({4-m,extra});
                    continue;
                }
                assert(l==13 && extra.empty());
                ostringstream line;
                line<<min(x.w,y.w)<<" "<<max(x.w,y.w);
                for(int t:full)line<<(t==full.front()?' ':',')<<t;
                pairs.insert(line.str());
            }
            groups.emplace(key,i);
        }
    }
    cout<<"common digits | multiples of 27, 9, 3, all\n";
    for(auto &[l,c]:counts){
        cout<<l;for(int n:c)cout<<" "<<n;cout<<"\n";
    }
    assert(crossZero==2 && pairs.size()==27 && constraints.size()==435);
    ofstream out("prefix-pairs.txt");
    for(auto &line:pairs)out<<line<<"\n";
    sort(constraints.begin(),constraints.end(),[](auto &x,auto &y){
        return x.degrees.size()<y.degrees.size();
    });
    assert(!possible({},5));
    cout<<"minimum extra coordinates over core: 4 for twelve-digit agreement, 6 for exact pairs\n";
}
