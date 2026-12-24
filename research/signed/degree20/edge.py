from audit import solve,path
table=solve()
def raw(x,y):
    return sum(table[i] for i in path(x%y,y))
def sh(x,y):
    return raw(4*x+y,4*y)-raw(4*x+3*y,4*y) if y else 0
for c in range(32):
    for d in range(32):
        if c%2: v=sh(0,1)-sh(-1,d*pow(c,-1,32)%32)
        elif d%2: v=sh(1,c*pow(d,-1,32)%32)-sh(0,1)
        else:v=0
        print(v)
