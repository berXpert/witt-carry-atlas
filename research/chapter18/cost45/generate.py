"""Expand the checked 21-pair source, collapsing identical prefix transitions."""
import subprocess,sys
s=subprocess.check_output([sys.executable,'-B','../cost38/generate.py','21'],text=True)
for a,b in [('a[22],b[22]','a[23],b[23]'),('stackrow[22]','stackrow[23]'),
            ('[16]','[17]'),('test<20>','test<21>'),('<=15','<=16'),('<15','<16'),
            ('stackrow[20-j]','stackrow[21-j]'),('w[41-','w[43-'),('w[42-','w[44-'),
            ('n==16','n==17'),('stackrow[17+i]','stackrow[18+i]'),('stackrow[16+i]','stackrow[17+i]'),
            ('q,16+i','q,17+i'),('x=stackrow[21]','x=stackrow[22]'),
            ('resize(33)','resize(35)'),('reserve(44)','reserve(46)'),('1ULL<<42','1ULL<<44')]:
    assert a in s,a
    s=s.replace(a,b)
s=s.replace('string w;', 'string w; uint64_t weight=1;')
s=s.replace('+=2;', '+=2*weight;').replace('+=8192;', '+=8192*weight;').replace('+=delays','+=weight*delays').replace('+=early','+=weight*early')
a=s.index('    stackrow[n]=r;')
b=s.index('#include <unistd.h>',a)
s=s[:a]+"""    stackrow[n]=r;
    for(int p:{1,2}){
        bool both=r.b[0]==p;
        if(both)weight*=2;
        for(int q=1;q<=(both?1:2);q++){
            w+=char('0'+p);w+=both?'*':char('0'+q);
            visit(step(r,p,q,n),n+1);
            w.resize(w.size()-2);
        }
        if(both)weight/=2;
    }
}
"""+s[b:]
s=s.replace('if(!v){','if(!v){').replace('        if(mod(c*','        assert(w[44-2*j]!=\'*\');\n        if(mod(c*')
print(s)
