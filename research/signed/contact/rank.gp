\\ Second independence witness for E323. Run with gp -fq.
default(recover,0);
require(ok,msg)=if(!ok,error(msg));
P(t)=[38*t^2-209*t-76,3971-1444*t];
Q(t)=[681*t^2+789*t-379,-31268*t^2-42637*t+20119];
pts(t)=[[7225/16,429165/64],[8993/16,697935/64],P(t),P(t^2-2),Q(t),Q(t^2-2)];
f=x^3-3*x+1;
E=ellinit([-323^2,0]);
require(ellisoncurve(E,pts(Mod(x,f)))==[1,1,1,1,1,1],"point equations");
require(polisirreducible(Mod(1,7)*f),"7 must be inert");
require(ellcard(ellinit(E,ffgen(Mod(1,7)*f)))==344,"exclude 5-torsion");
project(q,n)={
  my(e=ellinit(E,q),a=polrootsmod(f,q));
  require(ellcard(e)==n && valuation(n,5)==1 && #a==3,"bad reduction data");
  my(S=apply(t->apply(p->ellmul(e,p,n/5),pts(t)),a));
  my(g=S[1][1]);
  require(g!=[0] && ellmul(e,g,5)==[0],"first column must generate");
  my(v=vector(5,i,ellmul(e,g,i-1)));
  matrix(3,6,i,j,select(k->v[k]==S[i][j],[1..5])[1]-1)
};
m=matconcat([project(37,40);project(233,260)]);
require(matdet(m)%5!=0,"dependent reductions");
print("E323 at 37 and 233, rows ordered by root: ",m);
print("determinant mod 5 = ",matdet(m)%5,", no 5-torsion by reduction at 7");
quit
