from invariant import *
from subprocess import check_output
def direct(rows,driver):
 for z in (0,1,8,15):
    for j in range(4):
        row=rows[z*4+j]
        w='0'*z+row.split()[1]
        a,b=raw(row)
        out=check_output([driver],input=f'{w} 4859 2\n'.encode())
        u,v=(np.frombuffer(p,dtype=np.uint8).astype(np.int32)-48 for p in out.split())
        assert np.array_equal(a,u[1458:2916])
        assert np.array_equal(b,v[2916:]),np.flatnonzero(b!=v[2916:])[:5]
 print('16 direct raw jet checks')
