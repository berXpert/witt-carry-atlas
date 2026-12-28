read("research/signed/retention/retention.gp");
params(k)={
 my(n=1,L=3^(k+1),d=2*3^((k+1)\2),D=d*11*23);
 for(i=1,k,while((n^8+11)%3^(i+1),n+=3^i));
 while(gcd(n,2*11*23)>1,n+=L);
 my(m=lift(chinese([Mod(0,d),Mod(4*n,11),Mod(5*n,23)])));
 m+=D*ceil((6*n-m)/D);
 print([k,m,D,n]);
 [m,D,n]
};
s11=column(11,4);s23=column(23,5);
u12=obstruct(s11,s23[1]);u21=obstruct(s23,s11[1]);
need(u12*u21 && !obstruct(s11,s11[1]) && !obstruct(s23,s23[1]),"fixed pair");
taterow(c,v)={
 my(t=lift(Mod(-(1-3*v^2)^2/(12*v^2),c)));
 my(C=select(w->nfmodpr(nf,X,w)==t,idealprimedec(nf,c))[1]);
 [0,nfmodprinit(nf,C),c^C.f]
};
adjust(Yb)={
 my(d1=lift(Mod(obstruct(s23,Yb)/u21,3)),d2=lift(Mod(obstruct(s11,Yb)/u12,3)));
 my(Z=Yb/(s11[1]^d1*s23[1]^d2));
 need(!obstruct(s11,Z) && !obstruct(s23,Z),"adjustment");
 Z
};
pivot(S)={
 for(i=1,2,for(j=i+1,3,
   if(S[j,i],
     my(h=6-i-j,a=S[4,h],b=S[4,i]*S[j,h]/S[j,i],c=S[4,j]*S[i,h]/S[i,j]);
     return([4+2*(a-b-c!=0),[i,j,h],lift([a,b,c])])
   )
 ));
 [2+2*(S[4,]!=vector(3)),[],[]]
};
predict(B4,V)={
 my(rows=vector(4,i,taterow(B4[i],V[i])));
 my(Ys=vector(3,i,column(B4[i],V[i])[1]),Z=apply(adjust,Ys));
 my(W=matrix(4,3,i,j,obstruct(rows[i],Ys[j])));
 my(S=Mod(matrix(4,3,i,j,obstruct(rows[i],Z[j])),3));
 [W,S,pivot(S)]
};
audit(k,j,s,p,R)={
 my(P=concat([11,23,p],R),B4=R[1..4],V=apply(t->lift(Mod(s,t)),B4));
 need(vecmin(apply(isprime,P)) && #Set(P)==8 && R==vecsort(R),"primes");
 need(denominator(s)^8*A(s)==11*p && denominator(s)^8*B(s)==23*vecprod(R),"products");
 need((p-1)%3^(k+1)==0 && numerator(s)%6==0 && s>=6,"weight");
 need(lift(Mod(s,11))==4 && lift(Mod(s,23))==5,"roots");
 my(H=sum(l=1,#P,3^(valuation(P[l]^2-1,3)-1)));
 my(test=predict(B4,V),W=test[1],S=test[2],e=test[3]);
 my(N=Mod(obmat(P,s),3),rank=matrank(N),U=N[1..2,1..2]);
 my(T=N[4..7,4..7]-N[4..7,1..2]*U^-1*N[1..2,4..7]);
 need(W==lift(N[4..7,4..6]) && S==T[,1..3],"raw and corrected");
 need(rank==e[1] && rank==2+matrank(T),"rank");
 for(i=4,8,
   my(J=setminus([1..8],[3,i]));
   need(matrank(vecextract(N,J,J))==rank,"omission")
 );
 my(lost=0,gained=0);
 for(i=1,3,for(t=i+1,4,
   lost+=(W[t,i]!=0 && S[t,i]==0);
   gained+=(W[t,i]==0 && S[t,i]!=0)
 ));
 my(cancel=#e[2] && e[3][1] && e[1]==4);
 print("raw and reduced ",W," ",lift(S));
 print([k,j,B4,V,H,lost,gained,e[2],e[3],rank]);
 [rank==6,lost,gained,cancel,rank==2]
};
search(k,limit)={
 my(m0,D,n,count=0,coprime=0,ap=0,stats=vector(5));
 [m0,D,n]=params(k);
 for(j=0,limit,
   my(m=m0+D*j,s=m/n);
   if(gcd(m,n)>1,next);coprime++;
   my(p=n^8*A(s)/11);
   if(!ispseudoprime(p),next);ap++;
   my(f=factor(n^8*B(s)/23,30000));
   if(matsize(f)[1]!=5 || vecmax(Vec(f[,2]))!=1 || !ispseudoprime(f[5,1]),next);
   my(R=Vec(f[,1]));
   if(#Set(concat([11,23,p],R))!=8,next);
   count++;
   stats+=audit(k,j,s,p,R)
 );
 print("inputs, coprime, p probable, certified, [rank6, lost, gained, final cancellations, rank2] ",[limit+1,coprime,ap,count,stats])
};
synthetic()={
 my(scale=vector(16,i,matdiagonal(vector(4,j,if(bittest(i-1,j-1),2,1)))));
 my(count=vector(3));
 for(k=0,728,
   my(D=matrix(4,4),t=k);
   for(i=1,3,for(j=i+1,4,D[i,j]=t%3;t=t\3));
   D=Mod(D-D~,3);
   my(rank=matrank(D));
   count[1+rank\2]++;
   for(i=1,16,for(j=1,16,
     my(S=scale[i]*D*scale[j]);
     need(pivot(S[,1..3])[1]==2+rank,"scaled alternating")
   ))
 );
 print("Alternating rank 0,2,4 counts before 256 scalings ",count)
};
synthetic();
print("k,m0,D,n then raw and reduced and k,j,B4,residues,H,lost,gained,pivot,terms,rank");
search(1,30000);
search(3,60000);
search(30,100000);
search(40,100000);
