\\ Arithmetic only, with inline point inputs from points.py.
default(recover,0);
require(ok,msg)=if(!ok,error(msg));
model(d,P)={
  my(E=ellinit([-d^2,0]),red=ellglobalred(E),r=#P,n=16,g=log(4+O(3^n)),R);
  my(bad=vector(matsize(red[4])[1],j,my(p=red[4][j,1]);[p,elllocalred(E,p)[4]]));
  require(red[1]==if(d%2,32,16)*d^2 && red[2]==[1,0,0,0],"conductor or minimality");
  require(ellrootno(E)==(-1)^r && ellap(E,3)==0 && elltors(E)[1]==4,"sign or torsion");
  require(ellisoncurve(E,P)==vector(r,j,1),"point");
  require(ellrank(E,0,P)[1..2]==[r,r],"rank");
  require(prod(j=1,#bad,bad[j][2])==red[3],"Tamagawa product");
  R=if(r,([2,6;2,-2]*ellpadicregulator(E,3,n,P)~/g^r)~,[2,2]);
  require(valuation(R,3)>=0 && padicprec(R,3)>=10,"regulator precision");
  print([d,r,red[1],bad,apply(x->lift(x)%59049,R)])
};
