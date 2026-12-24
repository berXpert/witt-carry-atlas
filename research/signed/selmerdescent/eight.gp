\\ The degree-eight field of one nonzero 3-torsion point.
default(recover,0);
require(ok,msg)=if(!ok,error(msg));
test(d)={
  my(f=x^8-216*d^2*x^4-3888*d^4,P,a,u,T,E,B,J);
  [P,a]=polredbest(f,1);
  u=a^2/(6*d);
  T=[2*d*u/(u^2-3),d*a/3]; E=ellinit([-d^2,0]);
  require(polisirreducible(f) && ellisoncurve(E,T) && ellmul(E,T,3)==[0],"division field");
  B=bnfinit(P,1); J=idealprimedec(B,3);
  require(#J==1 && J[1].e==8,"ramification");
  require(B.sign==[2,3] && valuation(B.cyc[1],3)>0 && (#B.cyc==1 || B.cyc[2]%3),"3-class rank");
  print([d,B.disc,B.cyc]);
  if(full,require(bnfcertify(B)==1,"unconditional class group");print(d," certified"))
};
full=getenv("CERTIFY_14_DESCENT")=="yes";
test(34);
test(323);
quit
