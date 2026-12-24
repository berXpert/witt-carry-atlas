\\ 14.7. Exact point and square-class certificate over Q and Q(zeta_9)^+.
\\ gp -fq research/signed/cubic/rank.gp
default(recover,0);
check(c, msg) = if(!c, error(msg));
D = 323;
E = ellinit([0,0,0,-D^2,0]);
A = [7225/16,429165/64];
B = [8993/16,697935/64];
f = y^3 - 3*y + 1;
t = Mod(y,f);
P = [38*t^2-209*t-76,3971-1444*t];
Q = [681*t^2+789*t-379,-31268*t^2-42637*t+20119];
sg(u) = subst(lift(u),y,t^2-2);
conjpt(U) = apply(sg,U);
diffpoint(U) = ellsub(E,conjpt(U),U);
check(polisirreducible(f) && sg(t)!=t && sg(sg(sg(t)))==t, "field");
check(ellcard(E,7)==8 && ellcard(E,11)==12 && ellcard(E,3)==4,"reductions");
check(A[1]==(85/4)^2 && A[1]+D==17*(27/4)^2, "A classes");
check(B[1]==17*(23/4)^2 && B[1]+D==(119/4)^2, "B classes");
U = apply(diffpoint,[P,conjpt(P),Q,conjpt(Q)]);
check(vecmin(apply(V->ellisoncurve(E,V),concat([A,B,P,Q],U))),"point");
check(vecmin(apply(V->elladd(E,V,elladd(E,conjpt(V),conjpt(conjpt(V))))==[0],U)),"trace");
p = 179;
r = polrootsmod(f,p);
check(isprime(p) && lift(r)==[80,133,145]~, "split prime");
bit(u) = {
  my(c=kronecker(lift(u),p));
  check(c!=0,"zero residue");
  (1-c)/2
};
kummer(V) = concat(vector(3,i,vector(2,j,bit(subst(lift(V[1]),y,r[i])+(j-1)*D))))~;
H = Mat(apply(kummer,U));
check(matrank(Mod(H,2))==4,"dependent Kummer classes");
print("Q classes (1,17) (17,1)");
print("K trace-zero classes at 179");
print(H);
print("rank >= 2 + 4");
quit(0)
