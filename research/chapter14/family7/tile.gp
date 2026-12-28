width=2^21;
tile(E,M,lo,hi,units,grouped)={
  my(n=hi-lo+1,V=vector(n),pending=0,distinct=0);
  if(!units && !grouped,return([generate(E,M,lo,hi,units),0,0]));
  my(step=if(units,block,n));
  forstep(start=lo,hi,step,
    forfactored(k=start,min(hi,start+step-1),
      if(units && !(k[1]%3),next);
      my(i=k[1]-lo+1,F=k[2],h=matsize(F)[1],p=if(h,F[h,1],1));
      if(grouped && #cache<p && p<n,
        my(a=if(h==1,1,coefficient(E,M,F[1..h-1,])));
        if(a,V[i]=[a];pending++),
        V[i]=coefficient(E,M,F))));
  if(pending,
    forprime(p=#cache+1,n-1,
      my(t,seen=0);
      forstep(i=1+(-lo)%p,n,p,
        if(type(V[i])=="t_VEC",
          if(!seen,t=ellap(E,p);traces++;distinct++;seen=1);
          V[i]=V[i][1]*t))));
  [V,pending,distinct]
};
trial(M,A,B,low,J,bits,units,top,count,grouped)={
  my(E=ellinit([0,A,0,B,0]),P=2^bits,W=floor(P*exp(-2*Pi/sqrt(M))),Q=3^(low+1),K=3*Q*J);
  my(R=vector(Q),S=vector(3*Q),t=getwalltime(),pending=0,distinct=0);
  cache=vector(max(100000,sqrtint(K)));traces=0;
  need(#cache<=1100000 && top<=K && count<=top,"bounds");
  forstep(hi=top,top-count+1,-width,
    my(lo=max(top-count+1,hi-width+1),D=tile(E,M,lo,hi,units,grouped));
    pending+=D[2];distinct+=D[3];
    S=accumulate(D[1],lo,hi,3*Q,W,P,S,units);
    if(lo<=Q*J,R=accumulate(D[1],lo,min(hi,Q*J),Q,W,P,R,units)));
  print([M,top,count,traces,pending,distinct,getwalltime()-t]);
  print([M,low,J,W,R]);
  print([M,low+1,J,W,S])
};
