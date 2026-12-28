read("research/chapter14/rank17/twenty.gp");
z20=matker(lead)[,1];
proj20=matconcat([matid(19)[,1..8],z20]);
need(matrank(proj20)==9 && z20[19]!=0,"nine independent coefficient columns");
Z20=vector(19,i,column(L[i],R[i])[1]);
corr20=U^-1*Mod(matrix(4,19,i,j,obstruct(markcols[i],Z20[j])),3);
Z20=vector(19,j,Z20[j]/prod(i=1,4,markcols[i][1]^lift(corr20[i,j])));
G20()={
 my(I2=Mod(matid(2),3),f=Mod([1,0;0,-1],3),t=Mod([1,-1;1,1],3));
 my(g=vector(16,i,t^((i-1)%8)*f^((i-1)\8)));
 need(t^4==-I2 && f*t*f==t^3 && #Set(g)==16,"normalizer");
 need(matrank(-I2-I2)==2,"translation commutators");
 need(select(i->matrank(g[i]-I2)<2,[1..16])==[1,9,11,13,15],"root cases");
 my(q=2/3^9,u=(24*(3^8-1)+8)/9^9);
 need((u+4*q)/16==(3^9-1)/9^9,"density");
 print("projection, group order, density ",[matrank(proj20),#g,(u+4*q)/16])
};
G20();
need(poldisc(A(x))==-2^44*3^21 && poldisc(B(x))==-2^44*3^35,"simple roots");
need(abs(polresultant(A(x),B(x)))==2^54*3^24,"disjoint roots");
C20=vecprod(P[1..23])/23;
need(C20%81==17,"common A divisor");
test20(p,r)={
 my(row=taterow(p,r),v=Mod(vector(19,i,obstruct(row,Z20[i])),3));
 need(isprime(p) && A(r)%p==0 && v[1..8]==0 && v*z20!=0,"qualifying pair");
 my(Q20=concat(P[1..23],[p]),d=6*vecprod(Q20),b=lift(chinese(Mod(smin,D/L[20]),Mod(r,p))));
 my(Fa=A(b+d*x)/(C20*p),Fb=B(b+d*x)/23);
 need(#Set(Q20)==24 && denominator(Fa)==1 && denominator(Fb)==1,"integral");
 need(polisirreducible(Fa) && polisirreducible(Fb) && gcd(Fa,Fb)==1,"irreducible");
 for(i=1,24,
  my(q=Q20[i],a=Mod(if(q==23,Fb,Fa),q),h=Mod(if(q==23,Fa,Fb),q));
  need(poldegree(a)==1 && poldegree(h)==0,"linear and unit")
 );
 forprime(q=2,1000,
  my(n=#polrootsmod(Fa*Fb,q),expected=if(q<5,0,if(d%q==0,1,#polrootsmod(A(x)*B(x),q))));
  need(n==expected && n<q,"product roots")
 );
 my(a3=vector(3,i,subst(Fa,x,i-1)%81));
 need(vecmin(apply(t->subst(Fb,x,t)%9==7,[0,1,2])),"B weight");
 print("prime, root, p mod 81, A quotient mod 81 for j=0,1,2 ",[p,r,p%81,a3])
};
test20(964499,389226);
test20(228049,83127);
test20(4148101,1019843);
test20(30756529,14899379);
test20(4493197,1960021);
test20(719353,332246);
test20(407509,140060);
test20(159119451701851541511255584463273601,51227838736092869335847100726128368);
