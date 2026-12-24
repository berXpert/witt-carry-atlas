\\ Independent point and isogeny checks, plus both 3-adic regulator computations.
default(recover,0);
check(ok,msg)=if(!ok,error(msg));
d=1513;
E=ellinit([-d^2,0]); H=ellinit([4*d^2,0]);
P=[-1088,34680]; S=[-1225,-31080];
U=[65025/64,52093695/512]; V=[75650/49,45783380/343];
phi(T)=[T[1]-d^2/T[1],T[2]*(1+d^2/T[1]^2)];
check(ellisoncurve(E,[P,S])==[1,1] && ellisoncurve(H,[U,V])==[1,1],"points");
check(phi(P)==U && phi(S)==ellmul(H,V,2),"isogeny");
check(phi([d,0])==[0,0] && V[1]==2*d*(5/7)^2,"cokernel");
localdata(C)={
  my(r=ellglobalred(C),cp=apply(p->elllocalred(C,p)[4],[2,17,89]),t=elltors(C)[1],c=if(C.disc>0,2,1));
  check(r[1]==32*d^2 && r[2]==[1,0,0,0],"minimal model");
  check(vecprod(cp)==r[3] && ellap(C,3)==0 && ellrootno(C)==1,"local data");
  [c,cp,t,c*r[3]/t^2]
};
check(localdata(E)==[2,[2,4,4],4,4] && localdata(H)==[1,[4,4,4],2,16],"local factors");
check(quaddisc(d)==d && kronecker(d,3)==1,"twist");
print("components, Tamagawa, torsion, k for E and E' = ",[localdata(E),localdata(H)]);
res(a,k)={
  check(padicprec(a,3)>=k && valuation(a,3)>=0,"insufficient precision");
  lift(a)%3^k
};
compare(n,k)={
  my(l=log(4+O(3^n)),A,R,Z,det,T);
  A=([3,0;0,-3]*ellpadicL(ellinit([-1,0]),3,n,0,2,d)/(2*l^2))~;
  R=([2,6;2,-2]*ellpadicregulator(E,3,n,[P,S])~/l^2)~;
  Z=([2,6;2,-2]*ellpadicregulator(H,3,n,[U,V])~/l^2)~;
  check(apply(t->res(t,k),R-Z)==[0,0],"different signed regulator");
  check(apply(t->valuation(t,3),R)==[0,1],"regulator valuations");
  det=A[1]*R[2]-A[2]*R[1];
  T=[res(A[1]/R[1],k),res(A[2]/R[2],k-1)];
  [apply(t->res(t,k),A),apply(t->res(t,k),R),res(det,k),T]
};
result=compare(32,27);
check(result==compare(35,27),"working precision change");
print("A, R, determinant mod 3^27, ratios mod 3^27 and 3^26 = ",result);
quit(0);
