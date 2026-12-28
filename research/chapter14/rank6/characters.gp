read("research/chapter14/rank5/signs.gp");
witness(k,C)={
 my(h=C[1],Q=C[3],f=x^3+h.a4*x+h.a6,L=sqrtnint(poldisc(f)/4,3));
 need(ellisoncurve(h,Q) && Q[2]!=0 && Q[1]>0 && subst(deriv(f),x,Q[1])>0,"total positivity");
 need(L%2 && 4*L^3==poldisc(f) && gcd(L,h.c4)==1,"odd reduction");
 my(V=2*(Q[1]-Mod(x,f)));
 need(norm(V)==2*(2*Q[2])^2,"norm");
 my(T=vecsort(Vec(polrootspadic(f,2,96)),(a,b)->(lift(a)%4)-(lift(b)%4)));
 need(apply(t->lift(t)%4,T)==[0,1,3],"root order");
 my(bits=apply(t->dy(subst(lift(V),x,t))[1],T));
 need(bits==[1,0,0],"dyadic parity");
 print(k," witness valuation parities ",bits)
};
characters(s,rows)={
 my(h=section(s)[1],f=x^3+h.a4*x+h.a6,K=bnfinit(f,1),G=K.gen);
 my(V=concat([Mod(-1,f)],K.fu));
 for(j=1,#V,need(abs(norm(V[j]))==1 && denominator(nfalgtobasis(K,V[j]))==1,"unit"));
 for(j=1,#G,
   my(J=idealpow(K,G[j],K.cyc[j]),v=bnfisprincipal(K,J,3)[2]);
   need(K.cyc[j]%2==0 && J==idealhnf(K,v),"square ideal");
   V=concat(V,[nfbasistoalg(K,v)])
 );
 my(T=vecsort(Vec(polrootspadic(f,2,96)),(a,b)->(lift(a)%4)-(lift(b)%4)));
 my(A=matrix(4,#V),B=matrix(3,#V));
 for(j=1,#V,
   A[1,j]=(norm(V[j])<0)!=splitunit(K,V[j]);
   for(k=1,3,
     my(w=dy(subst(lift(V[j]),x,T[k])));
     need(w[1]==0,"unit at two up to squares");
     A[k+1,j]=(w[2]%4==3);
     B[k,j]=(w[2]==3 || w[2]==5)
   )
 );
 my(C=matker(Mod(A,2)),H=matrix(#rows,#V));
 for(i=1,#rows,
   my(p=rows[i][1],r=rows[i][2]);
   need(isprime(p) && poldisc(f)%p && subst(f,x,r)%p==0,"test root");
   for(j=1,#V,
     my(t=kronecker(lift(Mod(subst(lift(V[j]),x,r),p)),p));
     need(t!=0,"test unit");H[i,j]=t==-1
   )
 );
 need(matsize(C)[2]==#rows && matrank(H*C)==#rows,"independent characters");
 my(D=lift(B*C*(H*C)^-1));
 need(D[1,]==vector(#rows) && D[2,]==D[3,],"dyadic Frobenius");
 print("s=",s," test primes ",rows," dyadic character rows ",D)
};
witness(2,section(2));
witness(6,section(6));
witness(12334,left);
witness(17306,right);
characters(2,[[7,0],[11,0]]);
characters(6,[[3,1],[7,0],[13,1]]);
