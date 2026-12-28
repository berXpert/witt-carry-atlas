read("research/signed/retention/retention.gp");
ell=397;q=347;s0=26522478;forced=[11,23,ell,q];
need(isprime(11) && isprime(23),"pair primes");
need(isprime(ell) && (ell-1)%9==0 && valuation(A(s0),ell)==1,"mark");
need(isprime(q) && valuation(A(15),q)==1 && subst(deriv(A(x)),x,15)%q,"simple root");
step=6*121*529*ell^2*q^2;
base=lift(chinese(Mod(s0,step/q^2),Mod(15,q^2)));
need(base%6==0 && base%121==4 && base%529==5 && base%ell==99,"CRT");
need(valuation(A(base),11)==1 && valuation(B(base),23)==1,"fixed pair");
U=Mod(obmat(forced,base),3);
need(matdet(U)!=0,"fixed block");
taterow(c,v)={
 my(t=lift(Mod(-(1-3*v^2)^2/(12*v^2),c)));
 my(C=select(w->nfmodpr(nf,X,w)==t,idealprimedec(nf,c))[1]);
 [0,nfmodprinit(nf,C),c^C.f]
};
markcols=apply(p->column(p,base),forced);
predict(R,V)={
 my(r=#R,rows=vector(r,i,taterow(R[i],V[i])));
 my(Z=vector(r-1,i,column(R[i],V[i])[1]));
 my(coeff=U^-1*Mod(matrix(4,r-1,i,j,obstruct(markcols[i],Z[j])),3));
 for(j=1,r-1,
   Z[j]/=prod(i=1,4,markcols[i][1]^lift(coeff[i,j]));
   for(i=1,4,need(!obstruct(markcols[i],Z[j]),"fixed rows"))
 );
 my(T=Mod(matrix(r,r-1,i,j,obstruct(rows[i],Z[j])),3),t=matrank(T));
 [T,t,4+t+t%2]
};
two(T)={
 my(d=matsize(T)[2],a=matrank(T[1..d,]),t=matrank(T));
 [a,t,2*t-a,2*t-a+2*(a==t)]
};
audit(n,last,root,j)={
 my(L=concat([47,59,61,71,83,107],last),P=concat(forced,L));
 my(R=vector(#L,i,if(i==3,root,lift(polrootsmod(if(i%2,A(x),B(x)),L[i])[1]))));
 if(L[#L]==431,R[#L]=205);
 for(i=1,#L,need(if(i%2,A(R[i]),B(R[i]))%L[i]==0,"retained root"));
 my(s0=lift(chinese(concat([Mod(base,6*vecprod(forced))],vector(#L,i,Mod(R[i],L[i]))))));
 my(D=6*vecprod(P),s=s0+D*j);
 my(da=11*397*347*prod(i=1,#L/2,L[2*i-1]),db=23*prod(i=1,#L/2,L[2*i]));
 my(a=A(s)/da,b=B(s)/db,Q=concat(P,[a,b]));
 need(denominator([a,b])==1 && #L==n-2 && #Set(Q)==n+4 && vecmin(apply(isprime,Q)),"squarefree");
 my(test=predict(L,R),r=#L,T=test[1],bounds=two(T[,1..r-2]));
 my(M=Mod(obmat(Q,s),3),rank=matrank(M),J=[5..n+2]);
 my(S=vecextract(M,J,J)-vecextract(M,J,[1..4])*U^-1*vecextract(M,[1..4],J));
 need(M[1..4,1..4]==U && T==S[,1..r-1] && rank==test[3] && rank==4+matrank(S),"prediction");
 my(count=vector(3));
 for(i=1,r,
   my(K=setminus([1..r],[i]),t=matrank(vecextract(S,[1..r],K)));
   need(4+t+t%2==rank,"any one");
   for(h=i+1,r,
     my(Bidx=setminus(K,[h]),Btwo=two(vecextract(S,concat(Bidx,[i,h]),Bidx)));
     need(Btwo[3]<=rank-4 && rank-4<=Btwo[4],"two bounds");
     count[1+Btwo[2]-Btwo[1]]++
   )
 );
 print("n, j, s0, D, retained, roots ",[n,j,s0,D,L,R]);
 print("rectangular ",lift(T));
 print("partial, full, Sel3, H ",[test[2],rank,n+4-rank,sum(i=1,#Q,3^(valuation(Q[i]^2-1,3)-1))]);
 print("last two [a,t,lo,hi], all pairs by t-a ",bounds," ",count);[T[,1..r-2],rank]
};
obs1=audit(10,[131,167],7,12031);
obs2=audit(10,[131,431],7,546);
need(obs1[1]==obs2[1] && obs1[2]!=obs2[2],"indistinguishable rectangle");
audit(12,[131,167,179,191],7,5546);
audit(12,[131,167,179,191],18,1291);
complete4()={
 my(count=vector(3));
 for(i=0,242,
  my(C=matrix(4,4),v=i);
  for(c=1,2,for(r=c+1,4,C[r,c]=v%3;v=v\3));
  C=Mod(C-C~,3);
  my(T=C[,1..2],p=two(T),ranks=vector(3));
  for(j=0,2,
   C[4,3]=Mod(j,3);C[3,4]=-C[4,3];
   need(C[,1..2]==T,"fixed data");
   ranks[j+1]=matrank(C)
  );
  need(vecmin(ranks)==p[3] && vecmax(ranks)==p[4],"completion bounds");
  count[1+p[2]-p[1]]++
 );
 print("4 by 2 observations by t-a ",count)
};
complete4();
