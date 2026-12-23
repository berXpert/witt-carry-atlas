"""Second calculation of the H=5 prefix using the signed double step."""
import sys
from math import comb
from pathlib import Path
from subprocess import check_output

rows,work = sys.argv[1],Path(sys.argv[2])
files = [work/f'5-5-{key}' for key in 'XY']
s = 3**12
x,y = [p.read_bytes().strip() for p in files]
assert x[:2*s]==b'0'*(2*s) and y[:5*s]==b'0'*(5*s)
unit = x[2*s:3*s+1]
z = y[5*s:6*s+1]
assert unit[0]==50 and z[0]==48
p = {k:v-48 for k,v in enumerate(unit) if k and v!=48}
assert min(p)>=2*s//3
# Q = (-1+p)^3 + t^(2s) (1-p) through 3s. Q^5 = -1-(Q+1).
terms = {3*k:-a for k,a in p.items()}
terms[0] = -1
terms[2*s] = terms.get(2*s,0)-1
for k,a in p.items():
    terms[2*s+k] = terms.get(2*s+k,0)+a
coeff = bytearray(3*s+1)
for shift,a in terms.items():
    assert shift%3==0
    for i in range(s-shift//3+1):
        j = shift+3*i
        coeff[j] = (coeff[j]+a*(z[i]-48))%3
for i in range(s//3+1):
    coeff[9*i] = (coeff[9*i]+z[i]-48)%3
coeff[-1] = (coeff[-1]+1)%3
v = check_output([rows,'1'*29+'2','13',*files,str(3*s)]).strip()
assert v[:9*s]==b'0'*(9*s) and v[9*s:]==bytes(48+x for x in coeff)
indices = [3*s//3**i for i in range(6)]
factors = [(-1)**(i+1)*comb(5,i)%3 for i in range(6)]
values = [coeff[i] for i in indices]
net = (1+sum(x*y for x,y in zip(factors,values)))%3
print('H=5 prefix compared by two methods through',3*s)
print('degrees',indices,'P factors',factors,'T coefficients',values,'net',net)
assert net==0
