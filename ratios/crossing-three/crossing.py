"""Exact identities for 0111, 111 and 221. Requires SymPy. Keep assertions on."""
from identities import D, F, x, j, h, v, u, V, X, J, B, red
p=j+x**2
assert red(-D(1,6)-V**2,6)==x**5-j*x**2
assert red(D(1,6).subs(x,-x)+p**2,6)==x**5-j*x**2
assert red(-D(3,18)-D(2,9).subs(x,V),18)==x**15-j**3*x**6
T2=red(D(2,12).subs(x,-x)+D(1,6).subs(x,-p)+j**3,12)
assert red(T2,8)==x**6
# The final zero change minus row 4. Combine rational terms before reduction.
res=red(D(3,24).subs(x,-x)+D(2,12).subs(x,-p)-T2**3/3,24)
print('221, zero change minus row 4 below weight 24:',res)
assert red((res-F(x,j,u)**3).subs(j,x**3+h),24)==h**3*x**9-u**3+x**21
dif=red(-D(3,19)-D(2,10).subs(x,V)+x**18/3-res,19)
assert dif==j**6 and red(dif.subs(j,x**3+h),19)==x**18
assert red(-D(5,48),48)==red((-D(3,16))**3,48)==x**36+x**45
assert red((J.subs(h,B)-X.subs(h,B)**3+X.subs(h,B)**4).subs(v,j**3).subs(j,x**3+h),10)==0
print('All three ending identities passed.')
