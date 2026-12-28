"""Breadth-first search for both nilpotent slopes using two coefficients."""
def next_state(s,p):
    z,x,y,r,a,b,c,d,e,f,g,h=s
    k=-z%3
    z=(z-p)%3
    q=int(z!=0)
    y=(y+p*x)%3
    x=((1+p)*x+q*y)%3
    r=r*p*(1+q)%3
    g,h=(g+p*e)%3,(h+p*f)%3
    c,d=(c+p*a)%3,(d+p*b)%3
    e,f=(e+p*a+q*c)%3,(f+p*b+q*d)%3
    a,b=(a+p+q*(k+p))%3,(b+q)%3
    return z,x,y,r,a,b,c,d,e,f,g,h

def find():
    s=(0,1,0,1)+(0,)*8
    row={s:''}
    found={}
    for j in range(1,31):
        row={next_state(s,p):w+str(p) for s,w in row.items() for p in (1,2)}
        for (z,x,y,r,a,b,c,d,e,f,g,h),w in row.items():
            if (z,x,y,r)!=(0,1,0,1):continue
            if (a+d)%3==0 and (a*a+b*c)%3==0:
                t=(a*(e-h)+b*g+c*f)%3
                if t:found.setdefault((a,b,c,t),w)
        if len(found)==16:break
    for k,w in sorted(found.items()):print(*k,len(w),w)
    return found
if __name__=='__main__':find()
