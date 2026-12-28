"""Optional independent comparison with four raw row-15 lines."""
import sys
from pathlib import Path
from tempfile import TemporaryDirectory
from subprocess import run

if len(sys.argv)==5:
    with TemporaryDirectory() as tmp:
        target=Path(tmp)/'rows'
        with target.open('w') as output:
            run([sys.executable,'-B',__file__,sys.argv[1],sys.argv[2],'1'],stdout=output,check=True)
        actual=[s for s in target.read_text().splitlines() if len(s)==3645]
        expected=Path(sys.argv[4]).read_text().splitlines()
        assert len(actual)==len(expected)==4
        for i,(x,y) in enumerate(zip(actual,expected)):
            n=3417 if i%2 else 2917
            assert x[:n]==y[:n]
            print(i,n)
else:
    source=Path('wide.py').read_text().replace('if(trace)std::cout<<"boundary "',
        'if(trace){for(auto &r:{X,Y}){for(auto t:r)std::cout<<t;std::cout<<std::endl;}}if(trace)std::cout<<"boundary "')
    exec(source)
