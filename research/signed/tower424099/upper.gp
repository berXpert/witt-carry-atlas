\\ Trace-zero 2-descent on K=Q(zeta_9)^+. Upper bounds only.
default(recover,0);
f=y^3-3*y+1;K=bnfinit(f);t=Mod(y,f);
require(ok,msg)=if(!ok,error(msg));
sig(z)=subst(lift(z),y,t^2-2);
pairz(z)=z*sig(z);
P2=idealprimedec(K,2)[1];
require(K.disc==81 && P2.f==3,"Minkowski bound and inertness");
signs(z)=apply(x->(1-sign(x))/2,nfeltembed(K,z));
require(signs(-t)==[0,1,1] && signs(2-t^2)==[1,0,1],"unit signatures");
localv(z)=[(1-nfhilbert(K,z,-t,P2))/2,(1-nfhilbert(K,z,2-t^2,P2))/2];
test2(a,b)=concat(localv(a),localv(b));
dy(d)={
  for(i=1,1023,
    my(a=(i%8+((i\8)%8)*t+((i\64)%8)*t^2)*d/2^(i\512),b=a+d);
    if(!a || a==d || a==-d,next());
    if(nfislocalpower(K,P2,a*b*(a-d),2),
      my(u=pairz(a),v=pairz(b),W=Mat([test2(u,v)~,test2(sig(u),sig(v))~]));
      if(matrank(Mod(W,2))==2,return(W))
    )
  );error("missing dyadic generators")
};
oddtest(d,a,b,p)={
  my(u=idealval(K,a,p)%2,v=idealval(K,b,p)%2);
  my(A=a*(-1)^(u+v)*d^u,B=b*d^(u+v)*(2*d)^u);
  [1-nfislocalpower(K,p,A,2),1-nfislocalpower(K,p,B,2)]
};
ev(d,R,U,i)={
  my(w=U[(i+1)\2],a=if(i%2,w,1),b=if(i%2,1,w),arr=signs(b));
  for(j=1,#R,arr=concat(arr,oddtest(d,a,b,R[j])));
  concat(arr,test2(a,b))~
};
gain(d)={
  my(U=[-t,2-t^2],R=[],D=factor(d)[,1],W=dy(d),M);
  require(issquarefree(d)&&d%3,"twist");
  for(j=1,#D,
    my(p=D[j]);if(p%9==1 || p%9==8,
      my(g=idealprimedec(K,p),z=nfbasistoalg(K,bnfisprincipal(K,g[1])[2]),u=pairz(z));
      require(abs(norm(z))==p && idealval(K,z,g[1])==1,"principal prime");
      R=concat(R,g);U=concat(U,[u,sig(u)])
    )
  );
  M=Mat(vector(2*#U,i,ev(d,R,U,i)));
  my(N=matsize(M)[1]-4,F=matconcat([M,matconcat([matrix(N,2);W])]));
  my(odd=2*#U-matrank(Mod(M[1..N,],2)),bound=2*#U+2-matrank(Mod(F,2)));
  print(d," ",2*#U," ",odd," ",bound);
  if(d==424099,require(odd==4 && bound==4,"cubic rank bound"))
};
print("d variables bound_before_2 bound");
apply(gain,[323,3145,25027,27401,34609,89281,103595,105571,111673,119323,185353,232249,240890,253465,273547,277130,293131,302209,341497,362587,386899,424099,436073,465817,484537,644683,731971,740146,750091,825659,867235,892601,899458,960907,962393]);
quit
