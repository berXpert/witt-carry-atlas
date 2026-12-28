read("research/signed/retention/retention.gp");
ell=4518872583697;q=313;F9=[11,23,ell,q];
base=634454265637743456;step=6*vecprod(F9);
need(vecmin(apply(isprime,F9)) && valuation(ell-1,3)==24,"marks");
need(base%6==0 && base%11==4 && base%23==5 && base%ell==36014100959 && base%q==57,"roots");
U9=Mod(obmat(F9,base),3);
need(matdet(U9)!=0 && U9[4,1]==0 && U9[4,2]==0 && U9[4,3]!=0,"pivot");
print("marked block ",lift(U9));
witness(j,r,t)={
 my(s=base+step*j,a=A(s)/(11*ell*q),b=B(s)/23);
 need(denominator([a,b])==1 && gcd(a*b,vecprod(F9))==1,"exact valuations");
 my(f=factor(a,3000),g=factor(b,3000),R=Vec(f[,1]),S=Vec(g[,1]),P=concat(F9,concat(R,S)));
 need(#P==r+4 && #Set(P)==#P && vecprod(R)==a && vecprod(S)==b,"support");
 need(vecmin(apply(isprime,P)),"primality");
 my(N=Mod(obmat(P,s),3),D=N[5..#P,5..#P]-N[5..#P,1..4]*U9^-1*N[1..4,5..#P]);
 need(N[1..4,1..4]==U9 && matrank(N)==4+t && matrank(D)==t,"Schur rank");
 for(i=1,#R,for(h=1,#S,
   my(J=select(z->z!=4+i && z!=4+#R+h,[1..#P]));
   need(matrank(vecextract(N,J,J))==4+t,"omitted rank")));
 print([j,#R,#S,t,r-t,sum(i=1,#P,3^(valuation(P[i]^2-1,3)-1))])
};
print("j, residual A, residual B, Schur rank, Sel3, weight");
witness(1201,2,0);
witness(380,3,0);
witness(1045,4,2);
witness(2327,4,0);
witness(834,6,4);
quit
