\\ 14.7 follow-up. Check cubic traces and independence mod 3.
default(recover,0);
check(ok,s)=if(!ok,error(s));
E=ellinit([-323^2,0]);
A=[7225/16,429165/64];
B=[8993/16,697935/64];
t=Mod(y,y^3-3*y+1);
P=[38*t^2-209*t-76,3971-1444*t];
Q=[681*t^2+789*t-379,-31268*t^2-42637*t+20119];
check(ellisoncurve(E,[A,B,P,Q])==[1,1,1,1],"point identity");
conjugate(R)=apply(z->subst(lift(z),y,t^2-2),R);
tracept(R)=apply(lift,elladd(E,R,elladd(E,conjugate(R),conjugate(conjugate(R)))));
T=ellsub(E,tracept(P),ellsub(E,A,B));
U=elladd(E,tracept(Q),A);
check(ellmul(E,T,2)==[0] && ellmul(E,U,2)==[0],"trace comparison");
print("Tr(P)-(A-B),Tr(Q)+A = ",T,",",U);
check(ellcard(E,7)==8,"no rational 3-torsion");
probe(p,n,X,Y)={
  my(e=ellinit(E,p),u=ellmul(e,A,n/3),v=ellmul(e,B,n/3));
  check(ellcard(e)==n && valuation(n,3)==1 && lift(u)==X && lift(v)==Y,"reduction");
  print("q=",p," projected A,B = ",lift(u),",",lift(v))
};
probe(11,12,[0],[5,10]);
probe(23,24,[2,12],[0]);
quit(0);
