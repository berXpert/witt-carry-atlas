// First nine probes at length thirteen. Keep coefficients through h9.
#include "core28.h"
int cutoff;
State step(Work& w,const State& s,int k,int x){
    P a=k?s.front():P{1,1};
    if(k && k<=8) a.back()=bal(x,3);
    State next;
    for(int j=1;j<=14-k;j++){
        a=w.next(a,j,false);
        a.resize(min(cutoff+1,int(a.size())));
        P r(a.size());
        for(int i=1;i<=cutoff && i<p3[k+j];i++){
            int v=(k?int(s[j][i]):0)-int(a[i]);
            assert(v%3==0);
            r[i]=bal(v/3,p3[j]);
        }
        next.push_back(std::move(r));
    }
    return next;
}
void visit_prefix(Work& w,const State& s,int k,int word,int lo,int hi){
    if(k==9){
        State end=s;
        for(int b=9;b<=13;b++) end=step(w,end,b,0);
        for(int b=1;b<=9;b++) putchar('0'+(int(end.front()[p3[b]+2*(14-b)])+3)%3);
        putchar('\n');
        return;
    }
    int width=p3[8-k];
    for(int x=0;x<3;x++){
        int id=3*word+x;
        if((id+1)*width>lo && id*width<hi)
            visit_prefix(w,step(w,s,k,x),k+1,id,lo,hi);
    }
}
int main(int argc,char**argv){
    assert(argc==3);
    for(int i=1;i<18;i++) p3[i]=3*p3[i-1];
    int lo=atoi(argv[1]),hi=atoi(argv[2]);
    assert(0<=lo && lo<hi && hi<=p3[8]);
    cutoff=p3[9]+10;
    Work w(exponent(3*cutoff+1));
    visit_prefix(w,step(w,{},0,0),1,0,lo,hi);
    int products=0;
    for(int j=1;j<=7;j++) products+=calls[j];
    assert(products==checks);
    fprintf(stderr,"checked products %lld\n",checks);
}
