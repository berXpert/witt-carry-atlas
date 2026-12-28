read("research/chapter14/rank6/characters.gp");
localchecks(k,C)={
 my(h=C[1],f=x^3+h.a4*x+h.a6,L=sqrtnint(poldisc(f)/4,3));
 my(s=if(k<10,k,49906377605058492126+6450256710034331065498374*k));
 my(F=if(k<10,factor(L),matconcat([factor(A(s),30000);factor(B(s),30000)])));
 need(4*L^3==poldisc(f) && L%2 && gcd(L,h.c4)==1,"minimal odd support");
 need(factorback(F)==L && #Set(Vec(F[,1]))==matsize(F)[1] && vecmax(Vec(F[,2]))==1,"squarefree");
 for(i=1,matsize(F)[1],
   my(p=F[i,1]);
   need(isprime(p) && #polrootsmod(f,p)==2,"simple and double")
 );
 need(polsturm(f)==3 && polisirreducible(f),"totally real cubic");
 my(T=vecsort(Vec(polrootspadic(f,2,96)),(a,b)->(lift(a)%4)-(lift(b)%4)));
 need(lift(Mod(64*subst(f,x,1/4),8))==1,"dyadic point");
 need(apply(t->dy(1/4-t),T)==[[0,1],[0,5],[0,5]],"unramified point");
 print(k," odd bad primes ",matsize(F)[1],", dyadic classes [1,5,5]")
};
covers(s,d)={
 my(C=section(s),h=C[1],Z,W);
 setrand(1);Z=ell2cover(h);
 need(#Z==2+d,"cover dimension");
 for(j=1,#Z,
   my(B=Z[j][1],X=Z[j][2][1]*y^2,Y=Z[j][2][2]*y^3);
   need(poldegree(B)==4 && poldisc(B)!=0,"smooth quartic");
   need(Y^2==X^3+h.a4*X*B^2+h.a6*B^3,"cover map")
 );
 if(s==6,setrand(1);print("s=6 without supplied points ",ellrank(h,0)));
 setrand(1);W=ellrank(h,0,[C[2],C[3]]);
 need(W[3]==2 && W[2]==#Z-W[3] && #W[4]==2,"pairing and points");
 need(apply(t->t[1],W[4])==[C[2][1],C[3][1]] && ellisoncurve(h,W[4])==[1,1],"point list");
 print("s=",s," covers ",#Z,", ellrank ",W)
};
localchecks(2,section(2));
localchecks(6,section(6));
localchecks(12334,left);
localchecks(17306,right);
covers(2,2);
covers(6,3);
