"""Verify the tame root by exact arithmetic in the degree-eight point field."""

import subprocess

coeff = [
    404689591,
    (-43748143, 2),
    (3036439, 2),
    (-4968922, 51),
    (-123895, 408),
    (-4418299, 83232),
    (387439, 249696),
    (-8202955, 76406976),
]


def tame(X, Y):
    z = 3 * Y / X
    w = 0 * z
    for c in coeff[::-1]:
        w = w * z + (c if isinstance(c, int) else (z * 0 + c[0]) / c[1])
    return w


def check(gp, f, g):
    hcoeff = ",".join(str(c) if isinstance(c, int) else f"{c[0]}/{c[1]}" for c in coeff)
    src = f"""
D=1156;
K=z^8+8*D*81*z^4-16*D^2*2187;
u=Mod(z,K)/3;
X=(4*D^2-3*D*u^4)/(3*u^6);
Y=u*X;
ii=Mod(y,y^2+1);
S=(1-ii)*u/2;
A=S^2;
B=S*(X-A)-Y;
f={list(map(int, f.coeffs()))};g={list(map(int, g.coeffs()))};
h(a,b)=(subst(Polrev(f,t),t,a)+b*subst(Polrev(g,t),t,a))/(subst(Polrev(f,t),t,a)-b*subst(Polrev(g,t),t,a));
V=h(X,Y)^2/norm(h(A,B))^2;
root=Mod(Polrev([{hcoeff}],z),K);
print([polisirreducible(K),Y^2==X^3-D*X,3*X^4-6*D*X^2-D^2==0,B^2==A^3-D*A,root^3==V]);
quit
"""
    out = subprocess.run(
        [gp, "-fq"], input=src.encode(), capture_output=True, check=True
    )
    assert not out.stderr and out.stdout.strip() == b"[1, 1, 1, 1, 1]", out
