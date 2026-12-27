#include "cuts.hpp"
string flip(string t){for(auto &c:t)c='1'+'2'-c;return t;}
int main(int argc,char**argv){
    int k=stoi(argv[1]); string w;
    while(cin>>w){
        bool invert=w.back()=='1';
        string p=(invert?flip(w):w).substr(0,w.size()-12);
        string t(2*k,'1');
        for(int m=0;m<(1<<(2*k));m++){
            for(int i=0;i<2*k;i++)t[i]='1'+((m>>i)&1);
            for(string ij:{"11","12","21","22"}){
                string out=p+t+"1"+ij[0]+"211"+ij[1]+"121222";
                if(invert)out=flip(out);
                if(passes(out))cout<<w<<' '<<t<<' '<<ij<<' '<<out<<'\n';
            }
        }
    }
}
