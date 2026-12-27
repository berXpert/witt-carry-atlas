#include "cuts.hpp"
int main(int argc,char**argv){
    int k=stoi(argv[1]);
    string w;
    int hits=0;
    while(cin>>w){
     string t(2*k,'1');
     for(int m=0;m<(1<<(2*k));m++){
        for(int i=0;i<2*k;i++)t[i]='1'+((m>>i)&1);
        for(int p=0;p<=int(w.size());p++){
            string u=w.substr(0,p)+t+w.substr(p);
            if(passes(u)){cout<<w<<' '<<p<<' '<<t<<' '<<u<<'\n';++hits;}
        }
     }
    }
    cerr<<"pairs "<<k<<" hits "<<hits<<"\n";
}
