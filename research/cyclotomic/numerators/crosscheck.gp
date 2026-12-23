\\ Same convention as Chapter 13.8, separate PARI calculation at two precisions.
E=ellinit([-1156,0]);
F=ellinit([-1,0]);
P=[[-2,48],[-16,120]];
trial(n)={
  my(g=log(4+O(3^n)),A,R);
  A=[3,0;0,-3]*ellpadicL(F,3,n,0,2,136)/(4*g^2);
  R=[2,6;2,-2]*ellpadicregulator(E,3,n,P)~/g^2;
  if(min(padicprec(A,3),padicprec(R,3))<54,error("absolute precision"));
  if(min(valuation(A,3),valuation(R,3))<0,error("integrality"));
  apply(x->lift(x)%3^54,concat(A~,R~))
};
run()={
  my(v=trial(68));
  if(v!=trial(73),error("precision stability"));
  print("A ",v[1]," ",v[2]);
  print("R ",v[3]," ",v[4])
};
iferr(run(),ex,print(ex);quit(1));
quit(0);
