read("research/signed/retention/retention.gp");
alt23(T)={
 my(k=matsize(T)[1]);
 for(t=0,2^k-1,
  my(W=matdiagonal(vector(k,i,(-1)^bittest(t,i-1)))*T);
  if(W+W~==0,return(W))
 );error("no alternating rescaling")
};
dirs23(k)={
 my(D=List());
 for(t=1,3^k-1,
  my(v=digits(t,3));if(v[1]==1,listput(D,Col(concat(vector(k-#v),v))))
 );Vec(D)
};
score23(P,s,k,d)={
 my(C=apply(p->column(p,s),P),M=Mod(matrix(#P,#P,i,j,obstruct(C[i],C[j][1])),3));
 my(I=[1..4],J=[5..4+k],B=vecextract(M,I,I),L=-B^-1*vecextract(M,I,J),T=vecextract(M,J,J)+vecextract(M,J,I)*L,W=alt23(T));
 need(matrank(M)==4+k-d && matrank(T)==k-d,"ranks");
 my(good=vector(k),D=dirs23(k),all=0);
 for(t=1,#D,
  my(v=D[t],x=lift(L*v),y=Col(concat([Vec(x),Vec(v),[0,0]])),r=M*y);
  my(h=select(i->v[i],[1..k])[1],K=setminus([1..k],[h]));
  need(r[1..4]==0 && r[5..4+k]==T*v && ((r==0)==(vecmax(apply(i->lift(r[4+i]),K))==0)),"local rows");
  if(r==0,good[hammingweight(v)]++);
  all++
 );
 need(vecsum(good)==(3^d-1)/2,"lines");
 print([k,d,good,lift(W)])
};
panel23()={
 my(data=readstr("research/chapter14/family22/panel.txt"));
 for(i=1,#data,
  my(r=eval(data[i]));
  if(#r<14 || (r[8]!=2 && r[8]!=4),next);
  my(s=r[2]/r[3],F=concat([11,23],r[4]),P=setminus(r[11],r[4]),Q=setminus(r[13],r[4]));
  need(vecmin(r[12])==1 && vecmax(r[12])==1 && vecmin(r[14])==1 && vecmax(r[14])==1,"simple");
  need(11*vecprod(r[11])==r[3]^8*A(s) && 23*vecprod(r[13])==r[3]^8*B(s),"products");
  my(V=concat([F,P[2..#P],Q[2..#Q],[P[1],Q[1]]]));
  need(#Set(V)==#V && vecmin(apply(isprime,V)),"primes");
  score23(V,s,r[8],r[9])
 )
};
panel23();
repeat23(j)={
 my(F=[11,23,4518872583697,313],s=634454265637743456+6*vecprod(F)*j);
 my(a=A(s)/(11*F[3]*313*47^3*61),b=B(s)/(23*59^2*71));
 my(P=concat(F,[47,61,59,71,a,b]));
 need(denominator(P)==1 && #Set(P)==10 && vecmin(apply(isprime,P)),"repeated control");
 my(M=Mod(obmat(P,s),3),K=matker(M),d=matsize(K)[2],D=dirs23(d));
 my(U=[1,3,4,6,9],V=[2,7,8,10],u=0,v=0);
 for(i=1,#D,
  my(w=K*D[i],I=select(t->w[t]!=0,[1..10]));
  if(I==U,u=w/w[9]); if(I==V,v=w/w[10])
 );
 need(u!=0 && v!=0,"section supports");
 my(A0=Set([]),J=[5..8],r=matrank(M),loss=matrix(3,3));
 for(i=1,3,for(l=1,3,
  my(R=setminus([1..10],Set([[5,6,9][i],[7,8,10][l]])));
  loss[i,l]=r-matrank(vecextract(M,R,R));
  if(i>1,need(!loss[i,l],"valid deletion"))
 ));
 for(i=1,#D,
  my(w=K*D[i],x=w-w[9]*u-w[10]*v);
  need(M*x==0 && x[9]==0 && x[10]==0,"section normalization");
  if(x!=0,
   my(y=x[5..8],p=select(t->y[t]!=0,[1..4])[1]);
   A0=setunion(A0,[lift(y/y[p])])
  )
 );
 need(#A0==(3^(d-2)-1)/2,"quotient lines");
 print("repeat ",[j,loss,#A0]);
 score23(P,s,4,d-2)
};
repeat23(13361113988104642);
repeat23(2060468364675442);
