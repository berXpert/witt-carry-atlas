\\ Standalone proof check of the three nonrational point certificates.
default(recover,0);
require(ok,msg)=if(!ok,error(msg));
f=y^3-3*y+1;
t=Mod(y,f);
nf=nfinit(f);
require(polisirreducible(f) && (t^2-2)^3-3*(t^2-2)+1==0,"cubic");
elt(v)=Mod(Polrev(v,y),f);
conj3(z)=subst(lift(z),y,t^2-2);
images(P)=apply(conj3,P);
checkpoint(d,X)={
  my(E=ellinit([-d^2,0]),R=nfroots(nf,x^2-X*(X-d)*(X+d)));
  require(#R==2 && poldegree(lift(X))>0,"nonrational abscissa and two roots");
  my(P=[X,R[1]],Q=images(P),H=ellsub(E,Q,P),J=images(H));
  require(ellisoncurve(E,P) && ellisoncurve(E,Q) && P!=Q,"cubic points");
  require(images(images(Q))==P && H!=[0] && elladd(E,elladd(E,H,J),images(J))==[0],"trace zero");
  my(ns=vector(2,i,my(p=[71,163][i]);require(isprime(p) && #polrootsmod(f,p)==3 && (2*d)%p,"split good prime");ellcard(ellinit([-d^2,0],p))));
  require(ns==[72,164] && gcd(ns[1],ns[2])==4,"torsion bound");
  require(ellrank(E)[1..2]==[2,2],"rational rank");
  print("d = ",d,"  x = ",lift(X),"  y = ",lift(P[2]));
  print("nonzero trace-kernel point, reduction orders ",ns,", rank >= 4")
};
rows=readvec("research/signed/cubicgains/hits.txt");
require(apply(v->v[1],rows)==[731,1178,1073],"expected rows");
for(i=1,#rows,my(r=rows[i]);checkpoint(r[1],r[1]*elt(r[2])/elt(r[3])))
quit
