"""Extend a wide incoming first array at K=531441."""
from pathlib import Path
import sys
helper=Path('../cost30/plus.inc').read_text().split('    void test')[0]
helper=helper.replace('mul(Y,U,485),972,j,1457);','mul(Y,U,486),972,j,1458);\n            Y[1458]=(Y[1458]+A[0])%3;')
helper=helper.replace('1457','1458').replace('2915','2916').replace('savedX=X;','''assert((1+j*U[0])%3==0);
        X[2916]=(X[2916]+A[0])%3;
        if(trace)std::cout<<"boundary "<<prefix<<" "<<original.substr(0,4)<<" "<<X[2916]<<" "<<Y[2916]<<" "<<B[1458]<<"\\n";
        savedX=X;''')
body=Path('middle.inc').read_text().replace("if(tail[41]=='0')","assert(tail[41]=='1' && cut==531441);if(true)").replace("int end=tail[41]=='1'?cut:2*cut;","int end=cut+1;").replace('if(t<729)','if(t<=729)')
exec(Path('scan.py').read_text().replace("Path('../cost30/plus.inc').read_text().split('    void test')[0]",'helper').replace("Path('middle.inc').read_text()",'body'))
