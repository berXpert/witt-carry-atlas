"""Specialize the Cycle 35 gate to one more prefix pair and C slot."""
from pathlib import Path
import sys
old=Path('../cost35')
n=int(sys.argv[1])
assert n in (20,21)
src=(old/'minus.cpp').read_text().replace('#include "descent.inc"',(old/'descent.inc').read_text())
if n==21:
    for a,b in [('a[21],b[21]','a[22],b[22]'),
                 ('stackrow[21]','stackrow[22]'),
                 ('[15]','[16]'),
                 ('test<19>','test<20>'),
                 ('<=14','<=15'),
                 ('<14','<15'),
                 ('stackrow[19-j]','stackrow[20-j]'),
                 ('w[39-','w[41-'),
                 ('w[40-','w[42-'),
                 ('n==15','n==16'),
                 ('stackrow[16+i]','stackrow[17+i]'),
                 ('stackrow[15+i]','stackrow[16+i]'),
                 ('q,15+i','q,16+i'),
                 ('x=stackrow[20]','x=stackrow[21]'),
                 ('resize(31)','resize(33)'),
                 ('reserve(42)','reserve(44)'),
                 ('1ULL<<43','1ULL<<45')]:
        assert a in src,a
        src=src.replace(a,b)
src=src.replace('int main(){','''#include <unistd.h>
#include <sys/wait.h>
int main(){
    ios::sync_with_stdio(false);
    cin.tie(nullptr);''')
src=src.replace('    visit(Row{{2},{1}},0);','''    for(int k=0;k<8;k++){
        pid_t child=fork();
        assert(child>=0);
        if(child)continue;
        assert(freopen(("part"+to_string(k)).c_str(),"w",stdout));
        assert(freopen(("stats"+to_string(k)).c_str(),"w",stderr));
        Row r{{2},{1}};
        int p=1+k/4,q=1+k/2%2;
        stackrow[0]=r;
        w+=char(48+p);w+=char(48+q);
        stackrow[1]=step(r,p,q,0);
        w+=char(49+k%2);
        for(int b:{1,2}){
            w+=char(48+b);
            visit(step(stackrow[1],1+k%2,b,1),2);
            w.pop_back();
        }''').replace('<<45','<<42').replace('<<43','<<40').replace('cout<<"delay"','cerr<<"delay"')
src=src[:src.index('    cerr<<"delay"')]+src[src.index('    cerr<<"delay"'):].replace('cout','cerr').replace('    return 0;', '''        return 0;
    }
    for(int k=0;k<8;k++){
        int rc;
        assert(wait(&rc)>0 && rc==0);
    }''')
print(src)
