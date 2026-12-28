"""Extend the audited form generator with worst-case input guards."""
from pathlib import Path
from subprocess import check_output
import sys
src=check_output([sys.executable,'-B','../cost36/build.py'],text=True)
if int(sys.argv[1])==21:
    for a,b in [('19:20','20:21'),
                 ('d<=2','d<=9'),
                 ('digit[41]','digit[43]'),
                 ('[21]','[22]'),
                 ('power(15):power(19-d)','power(16):power(20-d)'),
                 ('int cap','long long cap'),
                 ('39-','41-'),
                 ('40-','42-'),
                 ('20-j','21-j'),
                 ('20-i','21-i'),
                 ('j<=16','j<=18')]:
        assert a in src,a
        src=src.replace(a,b)
src=src.replace('    int p=0;', '''    std::map<std::tuple<int,long long,int,int>,long long> hist;
    int p=0;''')
emit=src[src.index('        for(int sign='):src.rindex('    }\n}')]
src=src[:src.index('        for(int sign=')]+r'''
        int order=std::min(first(x),first(y));
        assert(order<=std::max(0,n-9-d+(plus?1:0)));
        assert(cut<=729*power(order));
        long long end=tied?cut:2LL*cut;
        if(plus)end=std::min(end,1LL*cap);
        int guard=0,last=-1;
        for(int h=0;h<20 && 330*power(h)<end;h++)
            if(mod((1+digit[14]*z[7])*x[h]+(h?y[h-1]:0)))guard=1;
        for(int j=0;j<20;j++)if(mod(err[j])){
            assert(cut%power(j)==0);
            if(2LL*cut-cut/power(j)<end)last=j;
        }
        hist[{d,cut,guard,last}]+=plus?1:2;
        assert(cut<=387420489);
EMIT
    }
    for(auto [key,num]:hist){
        auto [depth,k,guard,last]=key;
        std::cout<<depth<<" "<<k<<" "<<guard<<" "<<last<<" "<<num<<"\n";
    }
}
'''
print(src.replace('EMIT',emit if len(sys.argv)>2 else '').replace('std::cout<<depth','std::cerr<<depth'))
