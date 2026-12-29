from inputs import np
def image(a,base,n,U):
 out=a[:n].copy()
 for j in np.flatnonzero(out.copy()):
    m=base+int(j)
    q=1
    while m%3==0:q*=3;m//=3
    h=(n-int(j)-1)//q+1
    if h<=1:continue
    p=np.array([1]+[0]*(h-1),dtype=int)
    u=np.zeros(h,dtype=int);u[:min(h,len(U)+1)]=([1]+U)[:h]
    while m:
        if m%2:p=np.convolve(p,u)[:h]%3
        u=np.convolve(u,u)[:h]%3;m//=2
    out[j+q::q]+=a[j]*p[1:]
 return out%3
def exclude(a):
 choices=[[1],[2]]
 for d in range(1,8):
    if d>1:choices=[u+[r] for u in choices for r in range(3)]
    t=d+1
    na=min(648+81*t,720+9*t,782+t)
    choices=[u for u in choices if np.array_equal(image(a,1458,na,u),a[:na])]
 assert not choices
