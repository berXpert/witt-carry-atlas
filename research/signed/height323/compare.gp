\\ Independent numerical comparison via a root derivative and base-point heights.
default(recover,0);
E=ellinit([-323^2,0]);
F=ellinit([-1,0]);
P=[[7225/16,429165/64],[8993/16,697935/64]];
D=quaddisc(323);
check(ok,s)=if(!ok,error(s));
res(x,k)={
  check(padicprec(x,3)>=k && valuation(x,3)>=0,"precision");
  lift(x)%3^k
};
run(n,k)={
  my(l=log(4+O(3^n)),A,R,delta,U);
  A=([3,0;0,-3*kronecker(D,3)]*ellpadicL(F,3,n,0,2,D)/(4*l^2))~;
  R=([2,6;2,-2]*ellpadicregulator(E,3,n,P)~/l^2)~;
  check(apply(t->valuation(t,3),A)==[2,1],"A order");
  check(apply(t->valuation(t,3),R)==[2,1],"R order");
  delta=A[1]*R[2]-A[2]*R[1];
  U=[res(A[1]/R[1],k-2),res(A[2]/R[2],k-1)];
  [apply(t->res(t,k),A),apply(t->res(t,k),R),res(delta,k+1),U]
};
main()={
  my(k=27,v);
  check(D==1292 && kronecker(D,3)==-1 && ellap(E,3)==0,"twist");
  check(ellisoncurve(E,P)==[1,1] && ellglobalred(E)[2]==[1,0,0,0],"model");
  v=run(38,k);
  check(v==run(43,k),"unstable comparison");
  print("mod 3^",k," A ",v[1]," R ",v[2]);
  print("delta mod 3^",k+1," = ",v[3]);
  print("ratios mod 3^",k-2,", 3^",k-1," = ",v[4])
};
main();
quit(0);
