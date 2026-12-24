default(recover,0);
require(ok,s)=if(!ok,error(s));
audit(d,P)={
  my(E=ellinit([-d^2,0]),N=ellglobalred(E)[1]);
  require(issquarefree(d) && d%8==3 && d%3 && ellap(E,3)==0,"twist");
  require(N==32*d^2 && ellrootno(E)==1,"conductor and sign");
  require(ellisoncurve(E,P) && ellorder(E,P)==0,"rational point");
  my(r=ellrank(E,0,[P]));
  require(r[1..2]==[2,2],"rank bounds");
  print(d," conductor ",N," rank ",r[1..2]," discriminant ",quaddisc(d)," units ",eulerphi(quaddisc(d)))
};
audit(1208395,[10158528436787582224298396/2628994414208273281,30753729540012250472257544726042568894/4262697311361051249642948929]);
audit(1299163,[-911525,883814640]);
quit
