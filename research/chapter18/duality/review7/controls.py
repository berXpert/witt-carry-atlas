from concurrent.futures import ThreadPoolExecutor
from child import child,parse,np,head,check_output,cube,mul,sys

def control(args):
    z,w,A,B,sign=args
    e,r,i,j=child(w,A,B,sign)
    s=3-int(w[0])
    word='0'*z+w+str(3-s)+str(sign*s%3)
    data=check_output([sys.argv[1]],input=f'{word} 13121 2\n'.encode())
    a,b=(np.frombuffer(u,dtype=np.uint8).astype(np.int32)-48 for u in data.split())
    assert len(a)==len(b)==13122
    a,b=a[4374:8748],b[8748:]
    assert a[0]==s and b[0]==3-s
    c=mul(a,a,4374)
    E=(b[0]*b-c)%3
    H=mul(cube(a,4374),mul(c,b,4374),4374)
    H[::3]=(H[::3]+E[1458:2916])%3
    assert head(H)==((1944,2) if sign<0 else (0,1))
    E[::3]=H[::3]=0
    R=(H-E)%3
    k=i-8748
    assert head(E)[0]==k and head(R)[0]==3698
    assert np.array_equal(e,E[k:k+676]) and np.array_equal(r,R[3698:])

if __name__=='__main__':
    jobs=[(*parse(line),sign) for line in open(sys.argv[2])
          if line.split()[0] in ('0','5','6','13') for sign in (-1,1)]
    assert len(jobs)==32
    with ThreadPoolExecutor(4) as pool:
        list(pool.map(control,jobs))
    print('direct ghost comparisons',len(jobs))
