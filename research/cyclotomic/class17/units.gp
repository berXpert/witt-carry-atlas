\\ PARI 2.19.1. Rebuild the degree-32 field of five/fields.gp.
pointfield()={
  my(E=ellinit([-34^2,0]),v=ellxn(E,4),g,w,K);
  g=gcd(elldivpol(E,17),v[1]+x*v[2]);
  w=polresultant(g,y^2-(x^3-34^2*x),x);
  if(poldegree(w)!=32 || !polisirreducible(w),error("point orbit"));
  K=nfinit(w/content(w),3)[1];
  if(nfcertify(K)!=[] || K.sign!=[0,16] || abs(K.disc)!=2^72*17^23 ||
     nfrootsof1(K)[1]!=4,error("field data"));
  K
};

\\ Search only. Approximate archimedean sizes discard expensive candidates.
small(K,w,Q,A,B)={
  if(w~*Q*w>3300000,return(0));
  my(u=round(prod(j=1,16,abs(A[j,]*w)^2)));
  u>0 && gcd(u,B^32)==u
};
candidates(K)={
  my(I0=matid(32),G=nfgaloisconj(K),A=K[5][1],B=2*17*53*73*281*313*349);
  my(T=apply(g->matconcat(vector(32,j,nfgaloisapply(K,g,I0[,j]))),G));
  my(r=select(a->a^8!=I0,T)[1],s=r^8,Q=round(20000*real(conj(A~)*A)));
  my(sm=List(),w,V,P,D,H,U);
  for(i=17,32,for(j=1,16,for(k=1,16,forstep(a=-1,1,2,forstep(b=-1,1,2,
    w=I0[,i]+a*I0[,j]+b*I0[,k];
    if(small(K,w,Q,A,B),listput(sm,w)))))));
  sm=select(w->s*w!=-w,Set(sm));
  V=concat(apply(w->vector(8,i,r^(i-1)*w),sm));
  P=concat(apply(p->idealprimedec(K,p),[53,73,281,313,349]));
  D=matrix(#P,#V,i,j,idealval(K,V[j],P[i])-idealval(K,s*V[j],P[i]));
  H=matkerint(D);
  U=vector(#H,j,
    w=I0[,1];
    for(i=1,#V,if(H[i,j],w=nfeltmul(K,w,nfeltpow(K,V[i],H[i,j]))));
    nfeltdiv(K,w,s*w));
  concat(vector(16,i,I0[,i]),U)
};

certify()={
  my(K=pointfield(),U=candidates(K),t=19381,pr,z,tab,M,idx,u,v,d);
  if(!isprime(t) || (t-1)%17,error("auxiliary prime"));
  pr=apply(a->nfmodprinit(K,a),idealprimedec(K,t));
  if(#pr!=32,error("splitting"));
  z=znprimroot(t)^((t-1)/17);
  tab=vector(17,i,lift(z^i));
  M=matrix(32,#U,i,j,
     select(k->tab[k]==lift(nfmodpr(K,U[j],pr[i])^((t-1)/17)),[1..17])[1]);
  idx=matindexrank(Mod(M,17))[2];
  if(#idx!=15 || matrank(Mod(vecextract(M,[1..32],idx),17))!=15,error("rank"));
  u=vecextract(U,idx);
  for(i=1,15,if(denominator(u[i])!=1 || nfeltnorm(K,u[i])!=1,error("unit")));
  v=apply(a->lift(nfbasistoalg(K,a)),u);
  d=denominator(concat(apply(a->Vec(a),v)));
  print([Vecrev(K.pol),d,apply(a->Vecrev(d*a),v)]);
};
iferr(certify(),ex,print(ex);quit(1));
quit(0);
