from pathlib import Path
exec(Path('signed38.py').read_text().split('paths=')[0])
for i in range(12):
    print(len(rows[4*i]),*(j//4 for j in rows[4*i]))
for l in units:
    for ((X,Y),v,(i,j)),word in low['initial'](seeds,l,2):
        if any(v) and i==j!=0:
            assert X[2]==Y[2]==0
            print(4*(Y[0]*l%3)+lines.index(split(v)[0]),X[1]*l%3+3*(Y[1]*l%3))
