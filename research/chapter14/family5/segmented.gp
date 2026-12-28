default(recover,0);
default(realprecision,80);
need(ok,msg)=if(!ok,error(msg));
block=32768;
cache=[];
traces=0;
\\ Store [trace,1] because a one-entry vector [0] tests false in GP.
coefficient(E,M,F)={
  my(a=1);
  for(h=1,matsize(F)[1],
    my(p=F[h,1],e=F[h,2],t,b=1);
    if(p<=#cache && cache[p],t=cache[p][1],
      t=ellap(E,p);traces++;
      if(p<=#cache,cache[p]=[t,1]));
    if(e==1,a*=t,
      if(M%p,
        my(c=t);
        for(k=2,e,my(d=t*c-p*b);b=c;c=d);
        a*=c,
        a*=t^e));
    if(!a,break)
  );
  a
};
generate(E,M,lo,hi,units)={
  my(V=vector(hi-lo+1));
  forfactored(k=lo,hi,if(!units || k[1]%3,V[k[1]-lo+1]=coefficient(E,M,k[2])));
  V
};
accumulate(V,lo,hi,Q,W,P,R,units)={
  forstep(k=hi,lo,-1,
    if(!units || k%3,
      my(i=(k-1)%Q+1);
      R[i]=(W*R[i])\P+(P*V[k-lo+1])\k));
  R
};
\\ Compare a sparse restart at a non-layer boundary with the dense prefix.
restart(V,q,W,P)={
  my(mid=12527,R=accumulate(V,1,#V,q,W,P,vector(q),0),S=vector(q));
  S=accumulate(V[(mid+1)..#V],mid+1,#V,q,W,P,S,1);
  S=accumulate(V[1..mid],1,mid,q,W,P,S,1);
  for(i=1,q,need(S[i]==if(i%3,R[i],0),"sparse restart"))
};
stream(M,A,B,low,J,bits,units,pilot)={
  my(E=ellinit([0,A,0,B,0]),P=2^bits,W=floor(P*exp(-2*Pi/sqrt(M))),Q=3^(low+1),K=3*Q*J);
  my(R=vector(Q),S=vector(3*Q),V,t,tg=0,ta=0);
  need(ellglobalred(E)[1]==M && ellap(E,3)==0,"model");
  cache=vector(min(1100000,max(100000,sqrtint(K))));traces=0;
  V=generate(E,M,1,block,0);
  need(V==ellan(E,block),"short ellan comparison");
  print("prefix ",M," ",block);
  if(pilot,
    need(units,"samples require the unit kernel");
    restart(V,Q,W,P);restart(V,3*Q,W,P);
    for(j=1,5,
      my(hi=K*j\5,lo=hi-block+1,before=traces);
      t=getwalltime();V=generate(E,M,lo,hi,1);tg=getwalltime()-t;
      for(k=lo,lo+63,if(k%3,need(V[k-lo+1]==ellak(E,k),"high ellak comparison")));
      t=getwalltime();
      for(rep=1,20,accumulate(V,lo,hi,3*Q,W,P,vector(3*Q),1));
      ta=getwalltime()-t;
      print("sample ",[lo,hi,traces-before,tg,ta]));
    print("parameters ",[M,J,W,K]);return());
  forstep(hi=K,1,-block,
    my(lo=max(1,hi-block+1));
    t=getwalltime();V=generate(E,M,lo,hi,units);tg+=getwalltime()-t;
    t=getwalltime();
    S=accumulate(V,lo,hi,3*Q,W,P,S,units);
    if(lo<=Q*J,R=accumulate(V,lo,min(hi,Q*J),Q,W,P,R,units));
    ta+=getwalltime()-t);
  print("control ",[M,low,J,W,R]);
  print("control ",[M,low+1,J,W,S]);
  print("timing ",[M,K,traces,tg,ta])
};
stream(8533889103720620666,-2030715,1025324429728,2,14606410497,128,1,1);
stream(602329208,66060,-92666032,2,98170,80,0,0);
stream(232530200,301500,-12569200,3,60996,80,0,0);
quit
