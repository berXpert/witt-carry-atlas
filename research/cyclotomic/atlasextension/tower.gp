\\ Independent cubic point and primitive-character checks.
default(recover,0);
require(ok,msg)=if(!ok,error(msg));
[M,phi]=msfromell(ellinit([-1,0]),1);
f=y^3-3*y+1;
t=Mod(y,f);
sig3(v)=subst(lift(v),y,t^2-2);
witness(d,xp,yp,A,B)={
  my(E=ellinit([-d^2,0]),P=[xp,yp],H=ellsub(E,apply(sig3,P),P),J=apply(sig3,H));
  require(xp*B==d*A && B!=0 && ellisoncurve(E,P) && H!=[0],"nonrational point");
  require(elladd(E,elladd(E,H,J),apply(sig3,J))==[0],"trace kernel");
  my(ns=apply(p->require(isprime(p) && (2*d)%p && #polrootsmod(f,p)==3,"split good");ellcard(E,p),[71,163]));
  require(ns==[72,164] && gcd(ns[1],ns[2])==4,"torsion");
  print("cubic point ",d," ",lift(P)," orders ",ns)
};
first(d)={
  my(D=quaddisc(d),u=select(a->gcd(a,D)==1,[1..D]));
  my(chi=apply(a->kronecker(D,a),u));
  my(row=vector(3,j,4*sum(i=1,#u,chi[i]*mseval(M,phi,[oo,4^(j-1)/9+u[i]/D]))));
  require(sum(i=1,3,row[i])==0,"augmentation");
  require((row==[0,0,0])==(setsearch([2774,4199,4895],d)!=0),"vanishing");
  print("primitive test ",d," ",row)
};
for(i=1,6,first([2605,2774,3502,4199,4669,4895][i]));
witness(2774,1227*t^2+423*t-532,-7579*t^2-2150*t-40897,35*t^2+15*t-7,44*t^2+18*t-40);
witness(4199,5508*t^2+5610*t-4709,-460666*t^2-775676*t+158372,-22*t^2-18*t-9,39-26*t^2);
quit
