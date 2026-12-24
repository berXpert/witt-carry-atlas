default(recover,0);
need(ok,msg)=if(!ok,error(msg));
curve(a,b,d)=ellinit([-d^2*(b^4+18*a^2*b^2-27*a^4),4*d^3*a*b*(b^4+27*a^4)]);
A(s)=27*s^8-18*s^4+24*s^2-1;
B(s)=243*s^8-648*s^6+54*s^4-1;
weight(p)=3^(valuation(p^2-1,3)-1);
\\ Distinct relation lines in the 3-parts of two good reduction groups.
witness(a,b,d,P,Q,p,r)={
  my(E=curve(a,b,d),ratios=List());
  need(ellisoncurve(E,[P,Q])==[1,1] && ellcard(E,3)==4,"points");
  for(i=1,2,
    my(l=[p,r][i],G=ellinit(E,l),m=ellcard(G));
    need(isprime(l) && E.disc%l && valuation(m,3)==1,"test place");
    my(U=ellmul(G,P,m/3),V=ellmul(G,Q,m/3));
    need(U!=[0],"zero projection");
    my(j=if(V==[0],0,if(U==V,1,-1)));
    need(V==ellmul(G,U,j),"projection");
    listput(ratios,j)
  );
  need(#Set(Vec(ratios))==2,"independence");
  setrand(1);
  need(ellrank(E,0,[P,Q])[2]==2,"rank upper");
  print("[0,",[a,b,d,p,r,ratios[1],ratios[2]],"]")
};
witness(15,101,5,[76200,15747300],[1904130883096825/35175752704,43560471235991552746125/6597282771140608],59,167);
witness(39,115,13,[-267020,108305340],[-15594631/49,17629248351/343],23,239);
witness(18,1,14,[-530386/841,11178960288/24389],[1143557926662312445/25273815672249,1381832816897110782594027401/127059230445807103443],11,23);
witness(54,59,34,[-5788397266416/27300625,45783594839761779552/142645765625],[20251625054/11881,2936605850755152/1295029],59,71);
\\ L lists every new multiplicative prime. For large octics avoid factoring AB.
pencil(a,b,d,rank,{L=[]})={
  my(E=ellinit([-d^2,0]),H=curve(a,b,d),N=ellglobalred(E)[1],F=abs(b^4-18*a^2*b^2-27*a^4));
  need(H.disc==64*d^6*(b^4-18*a^2*b^2-27*a^4)^3,"discriminant");
  need(gcd(a,b)==1 && issquarefree(d) && gcd(F,d)==1 && ellap(H,3)==0 && H.disc%3,"pencil");
  need(denominator(H.j)>1,"non-CM");
  my(Bad=Vec(factor(N)[,1]));
  if(!#L,L=Vec(select(p->p>3,factor(F)[,1])));
  need(#Set(L)==#L && gcd(N,prod(i=1,#L,L[i]))==1,"prime list");
  my(data=List());
  for(i=1,#L,
    my(p=L[i],e=valuation(F,p),sign=ellap(H,p));
    need(isprime(p) && p>3 && e>0 && abs(sign)==1 && H.c4%p && elllocalred(H,p)[1]==1,"multiplicative");
    listput(data,[p,sign,3*e])
  );
  need(F==2^valuation(F,2)*prod(i=1,#L,L[i]^valuation(F,L[i])),"support");
  for(i=1,#Bad,
    my(p=Bad[i]);
    need(ellap(H,p)==0 && ellap(E,p)==0 && elllocalred(H,p)[1]==valuation(N,p),"old conductor")
  );
  if(rank!=2, setrand(1); need(ellrank(H)[1..2]==[rank,rank],"rank control"));
  print([1,[a,b,d],rank,Bad,Vec(data)])
};
pencil(3,23,91,2);
pencil(3,23,97,2);
pencil(129,80,1,2);
pencil(123,79,1,0);
pencil(3,14,1,1);
pencil(21,26,34,1);
pencil(270,137,1,2);
pencil(15,101,5,2);
pencil(39,115,13,2);
pencil(18,1,14,2);
pencil(54,59,34,2);
pair(s)=pencil(4*s^2,(1-3*s^2)^2,1,2,[A(s),B(s)]);
triple(l,p,q,r)={
  my(m=l^3*p,E=ellinit([0,-45*q,0,32*q*r,0]));
  need(m+16==729*q && m+25==72*r && m%8==7 && l%8==5 && kronecker(5,l)==-1,"pattern");
  need(#Set([l,p,q,r])==4 && E.disc==2^14*q^3*r^2*m && E.disc%3 && ellap(E,3)==0,"triple");
  my(P=[2,l,p,q,r],kod=[6,7,5,3,6],signs=[-1,1,kronecker(10,p),0,kronecker(5,r)]);
  for(i=1,5, my(v=P[i]);
    need(isprime(v) && (v==2 || v>5) && elllocalred(E,v)[2]==kod[i] && ellap(E,v)==signs[i],"type or sign"));
  need(ellrootno(E)==1 && signs[3]==-signs[5],"parity");
  print([2,[l,p,q,r],signs])
};
pullback(k,p,h)={
  my(D=6*p,c=D^2,s=lift(chinese([Mod(0,6),Mod(4,121),Mod(5,529),Mod(h,p)])));
  need(isprime(p) && weight(p)>=3^k && A(s)%p==0 && s%6==0,"marked");
  need(valuation(A(s),11)==1 && valuation(B(s),23)==1,"auxiliary roots");
  my(t=s+c*x^2/(1+D*x^2),f=numerator(A(t)),g=numerator(B(t)));
  need(poldegree(f)==16 && poldegree(g)==16 && polisirreducible(f) && polisirreducible(g),"two divisors");
  print([3,[k,p,h,s]])
};
need(polisirreducible(A(x)) && polisirreducible(B(x)),"irreducible octics");
need(subst(deriv(A(x)),x,4)%11 && subst(deriv(B(x)),x,5)%23,"simple");
pullback(1,397,99);
pullback(2,1297,109);
pullback(3,1297,109);
pullback(4,12637,3380);
pullback(5,64153,6613);
pullback(6,139969,21908);
K6=curve(4*6^2,(1-3*6^2)^2,1);need(polisirreducible(x^3+K6.a4*x+K6.a6),"2-division");
