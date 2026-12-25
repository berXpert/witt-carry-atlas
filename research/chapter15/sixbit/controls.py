import subprocess,sys,os
from itertools import combinations
R=open('windows.txt').read().splitlines()[64:128]
S=[0,1,11,13,15,26,29,57,58]
other=[i for i in range(120) if i not in S]
order=other[:-5]+S+other[-5:]
M=['0'+''.join(r[i] for i in order)+'0000000' for r in R]
def valid(A):
    return all(len({tuple(r[i] for i in A if i!=j) for r in M})==64 for j in A)
expected={A for A in combinations(range(107,121),9) if valid(A)}
assert expected
out=subprocess.run([sys.argv[1],'106','112'],input='\n'.join(M)+'\n',text=True,capture_output=True,check=True,env=dict(os.environ,OMP_NUM_THREADS='1')).stdout
answers={tuple(map(int,l.split()[1:])) for l in out.splitlines() if l.startswith('WITNESS')}
assert answers==expected
print('Positive control passed',len(answers),'solutions among 2002 subsets')
