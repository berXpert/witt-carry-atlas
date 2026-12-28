"""Screen possible first losses at Y[3417] strictly before K."""
from pathlib import Path
import sys
program = Path('../cost33/scan.py').read_text()
body = r"""
    void test(const Row& X,const Row& Y,std::string tail,int,int prefix,std::string original){
        int a=original[3]-48;
        assert(((1+a*Y[0])*(tail[1]-48)+(tail[20]-48))%3!=0);
        auto hit=[&](int t){
            int sum=0;
            for(int j=0;j<20;j++){
                sum+=(tail[j]-48)*X[2187+t]+(tail[20+j]-48)*Y[2187+t];
                if(t%3)break;
                t/=3;
            }
            return sum%3!=0;
        };
        if(hit(0)||hit(243)||hit(486))return;
        for(int t=1;t<729;t++)if(hit(t))return;
        counts[{prefix,std::stoi(original.substr(0,4)),0}]++;
    }
};
"""
program = program.replace("Path('middle.inc').read_text()", 'body')
program = program[:program.index('    jobs=[]')]+'''
    jobs=set()
    with open(sys.argv[2]) as f:
        for line in f:
            w,s,g,d,k,x,y,end=line.split()
            h=next(i for i,c in enumerate(y) if c!='0')
            if 1230*3**h>=int(end):continue
            assert x[:h+1]=='0'*(h+1) and int(k)==729*3**h
            tail=x[h:].ljust(20,'0')+y[h:].ljust(20,'0')
            for u in (w,w.translate(str.maketrans("12","21"))):
                index=int(u[:11].translate(str.maketrans("12","01")),2)
                jobs.add(f'{index} {u[11:15]+tail} 0 0 0')
'''+program[program.index("    print('sparse'"):]
exec(program)
