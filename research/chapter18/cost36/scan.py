"""Weighted screen with normalized tails and every integral correction."""
from pathlib import Path
import sys
source=Path('../cost33/scan.py').read_text()
body=Path('../cost33/middle.inc').read_text().replace('4782969','14348907')
body=body.replace('int d=tail[40]-48;', 'int d=tail[40]-48; int mult=std::stoi(tail.substr(60));')
body=body.replace('}]++;','}]+=mult;')
source=source.replace("Path('middle.inc').read_text()",'body')
source=source.replace('jobs[prefix].push_back({tail,p,s,q});','''jobs[prefix].push_back({tail,p,s,q});
    for(auto &group:jobs)std::sort(group.begin(),group.end());''')
source=source[:source.index('    jobs=[]')]+'''
    cpp.write_text('#include <algorithm>\\n'+src)
    run(['c++','-I',str(base),'-O3','-std=c++17',str(cpp),'-o',tmp+'/scan'],check=True)
    with open(sys.argv[2]) as f:
        run([tmp+'/scan',sys.argv[1],sys.argv[3]],stdin=f,check=True)
'''
exec(source)
