\\ GP 2.19.1. Compute the arithmetic records before opening the symbol space.
require(ok,msg)=if(!ok,error(msg));
ds=[2,19,13,14,2113,2201];
res(X)={
  require(padicprec(X,3)>=6 && valuation(X,3)>=0,"precision");
  apply(x->lift(x)%729,X)
};
basis(E,P,r)={
  if(r==0,return([2,2]));
  my(n=16,g=log(4+O(3^n)));
  res(([2,6;2,-2]*ellpadicregulator(E,3,n,P)~/g^r)~)
};
record(d,r)={
  my(E=ellinit([-d^2,0]),a=ellrank(E),red=ellglobalred(E),P,R,Q);
  require(ellap(E,3)==0 && red[2]==[1,0,0,0] && elltors(E)[1]==4,"model");
  require(a[1..2]==[r,r] && #a[4]==r,"rank or points");
  require(ellrootno(E)==(-1)^r && red[1]==if(d%2,32,16)*d^2,"sign and conductor");
  P=if(r,ellsaturation(E,a[4],7),[]);
  require(ellisoncurve(E,P)==vector(r,j,1),"point equation");
  R=basis(E,P,r);
  Q=if(r==2,[elladd(E,P[1],P[2]),P[1]],if(r==1,[ellneg(E,P[1])],[]));
  require(basis(E,Q,r)==R,"basis change");
  [d,r,red[3],R,P]
};
rows=vector(#ds,i,record(ds[i],(i-1)\2));
for(i=1,#rows,print(rows[i]));
B=ellinit([-1,0]);
analytic(d,r,n)={
  my(D=quaddisc(d),w=if(D==d,1,2),e=kronecker(D,3),g=log(4+O(3^n)));
  for(i=0,r-1,require(res(ellpadicL(B,3,n,0,i,D)~)==[0,0],"lower term"));
  res(([3,0;0,-3*e]*ellpadicL(B,3,n,0,r,D)/(w*r!*g^r))~)
};
target(d,r)={
  my(A=analytic(d,r,14));
  require(A==analytic(d,r,17),"analytic precision");
  print([d,A])
};
for(i=1,#rows,target(rows[i][1],rows[i][2]));
