"""011 and 0111. Bound j below by 8/3 so mixed terms stay explicit."""
from identities import x,j,V,D,Poly,prod,mod3
def truncate(a,n):
    return sum(mod3(c)*x**i*j**l for (i,l),c in Poly(a,x,j).terms() if 3*i+8*l<3*n)
assert truncate(-D(1,6)-V**2,6)==x**5-x**2*j-j**2
assert truncate(-D(3,18)-D(2,9).subs(x,V),18)==x**15-x**6*j**3-j**6
print('011 and 0111 endpoint expansions passed.')
