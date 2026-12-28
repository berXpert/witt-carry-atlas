\\ A five-block interval straddling the start of the shorter row.
\\ Only the two row states and the next index survive a restart.
advance(hi,stop,R,S)={
  my(M=8533889103720620666,E=ellinit([0,-2030715,0,1025324429728,0]));
  my(P=2^128,W=floor(P*exp(-2*Pi/sqrt(M))),J=14606410497,V,t,g=0,a=0);
  need(#R==27 && #S==81 && hi>=stop,"state");
  cache=vector(sqrtint(81*J));tags=vector(131071);traces=0;
  while(hi>=stop,
    my(lo=max(stop,hi-block+1));
    t=getwalltime();V=generate(E,M,lo,hi,1);g+=getwalltime()-t;
    t=getwalltime();
    S=accumulate(V,lo,hi,81,W,P,S,1);
    if(lo<=27*J,R=accumulate(V,lo,min(hi,27*J),27,W,P,R,1));
    a+=getwalltime()-t;hi=lo-1);
  print([hi,R,S]);
  print([traces,g,a])
};
