// Read exact short A,B rows from s10 or s12. Coefficients are relative to d,2d.
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <map>
#include <numeric>
#include <string>
#include <unordered_map>
#include <vector>
using namespace std;
using P=vector<int>;
struct Word { string w,row; bool flag,zero; };
vector<Word> W;
int target,dFinal;

P mul(const P&a,const P&b,int limit){
    P z(limit);
    vector<int> js;
    for(int j=0;j<int(b.size())&&j<limit;j++)if(b[j])js.push_back(j);
    for(int i=0;i<int(a.size())&&i<limit;i++)if(a[i])
        for(int j:js){if(i+j>=limit)break;z[i+j]+=a[i]*b[j];}
    for(int& x:z)x%=3;
    return z;
}

void walk(string w,int beta,int d,const P& a,const P& b){
    int h=a.size();
    if(int(w.size())==target){
        assert(dFinal==d);
        bool zero=true;
        for(int j=1;j<=16;j++)if(j%3 && a[d/2+j])zero=false;
        W.push_back({w,string(a.begin(),a.end()),beta!=0,zero});
        return;
    }
    int H=d+h;
    P a3(H);
    for(int i=0;3*i<H;i++)a3[3*i]=a[i];
    P a2=mul(a,a,h),a4=mul(a3,a,h),a5=mul(a3,a2,max(0,h-d));
    for(int p:{1,2}){
        P x(h),x3(H);
        for(int i=0;i<h;i++){
            x[i]=(b[i]+6-p*a2[i])%3;
            if(3*i<H)x3[3*i]=x[i];
        }
        P x2=mul(x,x,h),x4=mul(x3,x,max(0,h-d));
        for(int q:{1,2}){
            P A=a3,B=x3;
            for(int i=0;i<h;i++)A[d+i]=(A[d+i]+6+p*a4[i]-q*x2[i])%3;
            for(int i=0;i<h-d;i++){
                A[2*d+i]=(A[2*d+i]+a5[i])%3;
                B[2*d+i]=(B[2*d+i]+q*x4[i])%3;
            }
            walk(w+to_string(p)+to_string(q),(beta+3-p)%3,3*d,A,B);
        }
    }
}

#ifndef CH17_TRANSFER_ONLY
void census(int K){
    int size=K-dFinal+1;
    vector<int> used(W.size());
    int counts[4]={};
    ofstream out("pairs"+to_string(target)+"-"+to_string(K));
    for(int r=0;r<4;r++){
        unordered_multimap<uint64_t,int> groups;
        for(int i=0;i<int(W.size());i++){
            auto& x=W[i];uint64_t key=0;
            for(int k=r;k<size;k+=4)key=key*1000003+x.row[k];
            auto [it,end]=groups.equal_range(key);
            for(;it!=end;it++){
                int j=it->second;auto& y=W[j];if(x.flag==y.flag)continue;
                int m=0,mask=0,pos[4];
                for(int k=0;k<size;k++)if(x.row[k]!=y.row[k]){
                    pos[m++]=dFinal+k;mask|=1<<(k%4);if(m==4)break;
                }
                if(m==4||__builtin_ctz(~unsigned(mask))!=r)continue;
                counts[m]++;used[i]=used[j]=1;
                out<<y.w<<" "<<x.w<<" ";
                for(int k=0;k<m;k++)out<<(k?",":"")<<pos[k];
                out<<"\n";
            }
            groups.emplace(key,i);
        }
    }
    int errors=0;
    for(int i=0;i<int(W.size());i++)if(used[i]&&!W[i].zero){
        if(!errors)cout<<"first exception "<<W[i].w<<"\n";
        errors++;
    }
    cout<<"K "<<K<<" collisions "<<counts[0]<<" pairs "<<counts[1]<<" "<<counts[2]<<" "<<counts[3]
        <<" endpoints "<<accumulate(used.begin(),used.end(),0)<<" exceptions "<<errors<<endl;
}
int main(int argc,char**argv){
    assert(argc==3);target=stoi(argv[1]);assert(target==16||target==18);
    dFinal=target==16?5832:17496;
    ifstream in(argv[2]);string w,a,b;
    while(in>>w>>a>>b){
        int d=a.size()/3;
        assert((w.size()==10&&d==216)||(w.size()==12&&d==648));
        assert(int(b.size())==4*d);
        P A(2*d),B(2*d);
        for(int i=0;i<2*d;i++){A[i]=a[d+i]-'0';B[i]=b[2*d+i]-'0';}
        int beta=w[3]-'0';
        for(int i=4;i<int(w.size());i+=2)beta=(beta+3-(w[i]-'0'))%3;
        walk(w,beta,d,A,B);
    }
    assert(W.size()==size_t(1<<(target-2)));
    vector<int> order(W.size());iota(order.begin(),order.end(),0);
    sort(order.begin(),order.end(),[](int i,int j){return W[i].row<W[j].row;});
    int M=0,pass=0;
    for(auto &x:W)pass+=x.zero;
    for(int i=1;i<int(W.size());i++){
        auto& x=W[order[i-1]];auto& y=W[order[i]];
        if(x.flag==y.flag)continue;
        int k=mismatch(x.row.begin(),x.row.end(),y.row.begin()).first-x.row.begin();
        assert(k<int(x.row.size()));
        M=max(M,dFinal+k);
    }
    cout<<target<<" population "<<W.size()<<" zero "<<pass<<" first "<<M<<endl;
    int groups=1,signChanges=0;
    auto residue=[](const string& w){
        int r=w[3]-'0';
        for(size_t j=4;j<w.size();j+=2)r=(r+3-(w[j]-'0'))%3;
        return r;
    };
    for(int i=1;i<int(W.size());i++){
        auto& x=W[order[i-1]];auto& y=W[order[i]];
        if(x.row.compare(0,M-dFinal+1,y.row,0,M-dFinal+1))groups++;
        else if(residue(x.w)!=residue(y.w))signChanges++;
    }
    cout<<"transcripts at first endpoint "<<groups<<" sign ambiguous "<<(signChanges>0)<<endl;
    int bound=target==16?8910:26730;
    assert(bound<dFinal+int(W[0].row.size()));
    census(M);
    if(bound!=M)census(bound);
    if(target==18)census(26676);
}
#endif
