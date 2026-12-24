\\ Independent rational rank witness on E1299163 via the dual 2-isogeny.
default(recover,0);
require(ok,msg)=if(!ok,error(msg));
d=1299163; E=ellinit([-d^2,0]);
P=[-911525,883814640];
u=3434534288398497723880004487941/65144926114406149993200025;
v=313759977810799962137797477472527078628192976761/525800377749863527236725734407050999875;
require(v^2==u^3+4*d^2*u,"isogenous point");
Q=[v^2/(4*u^2), v*(u^2-4*d^2)/(8*u^2)];
check(p,sgn)={
  my(H=ellinit(E,p),m=ellcard(H),A=ellmul(H,P,m/3),B=ellmul(H,Q,m/3));
  require(m%3==0 && m%9 && A!=[0] && ellmul(H,A,sgn)==B,"projections");
  print([p,m,lift(A),lift(B)])
};
require(ellisoncurve(E,P)&&ellisoncurve(E,Q),"rational points");
check(11,-1);
check(47,1);
require(ellcard(ellinit(E,7))%3,"no rational 3-torsion");
require(ellrank(E,0,[P,Q])[2]==2,"rank upper bound");
quit
