default(recover,0);
require(ok,s)=if(!ok,error(s));
audit(d)={
  my(E=ellinit([-d^2,0]),N=ellglobalred(E)[1],r=ellrank(E)[1..2]);
  require(issquarefree(d) && d%3 && ellap(E,3)==0,"twist");
  require(N==if(d%2,32,16)*d^2 && ellrootno(E)==1,"conductor and sign");
  require(r==[2,2],"rank bounds");
  print(d," conductor ",N," rank ",r)
};
apply(audit,[299,154,257,1745,1858,22466,25987,9170,160906,115426]);
quit
