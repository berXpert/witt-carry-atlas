"""Independent forward plus enumeration with the Cycle 38 filter."""
from pathlib import Path
s=Path('../cost38/filter.cpp').read_text()
s=s.replace('#include "../cost35/minus.cpp"',Path('../cost35/minus.cpp').read_text().replace('a[21],b[21]','a[22],b[22]').replace('#include "descent.inc"',Path('../cost35/descent.inc').read_text()))
s=s.replace('if(n==15){','if(n==16){').replace('suffix(r,j,15)','suffix(r,j,16)').replace('pass(x,p,20)','pass(x,p,21)').replace('resize(31)','resize(33)')
i=s.index('            int prefix=0')
j=s.index('            w.resize(33)',i)
body=s[i:j]
s=s[:i]+'            emit(p,x);\n'+s[j:]
s=s.replace('void scan(','''void emit(int p,const Row &x){
    auto i=w.find('*');
    if(i!=string::npos){
        for(char c:{'1','2'}){w[i]=c;emit(p,x);}
        w[i]='*';return;
    }
    int q=pass(x,p,21);
'''+body+'}\nvoid scan(')
s=s.replace("w+=char('0'+p);w+=char('0'+q);", """if(p==r.b[0] && q==2)continue;
        w+=char('0'+p);w+=p==r.b[0]?'*':char('0'+q);""")
print(s)
