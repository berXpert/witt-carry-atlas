read("research/signed/retention/retention.gp");
ell=4518872583697;q=313;F9=[11,23,ell,q];
base=634454265637743456;step=6*vecprod(F9);
need(vecmin(apply(isprime,F9)) && valuation(ell-1,3)==24,"marks");
need(base%6==0 && base%11==4 && base%23==5 && base%ell==36014100959 && base%q==57,"roots");
U9=Mod(obmat(F9,base),3);
need(matdet(U9)!=0 && U9[4,1]==0 && U9[4,2]==0 && U9[4,3]!=0,"pivot");
print("marked block ",lift(U9));
taterow(c,v)={
 my(t=lift(Mod(-(1-3*v^2)^2/(12*v^2),c)));
 my(C=select(w->nfmodpr(nf,X,w)==t,idealprimedec(nf,c))[1]);
 [0,nfmodprinit(nf,C),c^C.f]
};
markcols=apply(p->column(p,base),F9);
predict(R,V)={
 my(r=#R,rows=vector(r,i,taterow(R[i],V[i])));
 my(Z=vector(r-1,i,column(R[i],V[i])[1]));
 my(coeff=U9^-1*Mod(matrix(4,r-1,i,j,obstruct(markcols[i],Z[j])),3));
 for(j=1,r-1,
   Z[j]/=prod(i=1,4,markcols[i][1]^lift(coeff[i,j]));
   for(i=1,4,need(!obstruct(markcols[i],Z[j]),"fixed rows"))
 );
 my(T=Mod(matrix(r,r-1,i,j,obstruct(rows[i],Z[j])),3),t=matrank(T));
 [T,t,4+t+t%2]
};
witness(label,j,n)={
 my(s=base+step*j,a=A(s)/(11*ell*q),b=B(s)/23);
 need(denominator([a,b])==1 && gcd(a*b,vecprod(F9))==1,"marks separate");
 my(f=factor(a,3000),g=factor(b,3000),R=Vec(f[,1]),S=Vec(g[,1]),P=concat(F9,concat(R,S)));
 need(#P==n+4 && #Set(P)==#P && factorback(f)==a && factorback(g)==b,"products");
 need(vecmin(apply(isprime,P)),"primality");
 need(R[1]==47 && S[1]==59 && f[1,2]==3 && g[1,2]==2 && f[#R,2]==1 && g[#S,2]==1,"powers");
 my(L=concat(R[1..#R-1],S[1..#S-1]),test=predict(L,apply(p->s%p,L)));
 my(M=Mod(obmat(P,s),3),J=setminus([5..#P],[4+#R,#P]),K=J[1..#J-1]);
 my(T=vecextract(M,J,K)-vecextract(M,J,[1..4])*U9^-1*vecextract(M,[1..4],K));
 need(M[1..4,1..4]==U9 && T==test[1] && matrank(M)==test[3],"Schur and full rank");
 my(drops=matrix(#R,#S,i,h,matrank(M)-matrank(vecextract(M,setminus([1..#P],[4+i,4+#R+h]),setminus([1..#P],[4+i,4+#R+h])))));
 for(i=1,#R,for(h=1,#S,if((f[i,2]*g[h,2])%3,need(!drops[i,h],"valid omission"))));
 print(label," j=",j," A,B exponents ",Vec(f[,2])," ",Vec(g[,2]));
 print("retained, corrected ",L," ",lift(T));
 print("partial, predicted, full, Sel3, weight ",[test[2],test[3],matrank(M),#P-matrank(M),sum(i=1,#P,3^(valuation(P[i]^2-1,3)-1))]);
 print("rank losses ",drops)
};
d=1565257454653;
witness("6 low",76355186634+d*8536,6);
witness("6 high",589554352094+d*1316,6);
witness("8 low",76355186634+d*651,8);
witness("8 high",11649235531879720+13901051454773293*4576,8);
