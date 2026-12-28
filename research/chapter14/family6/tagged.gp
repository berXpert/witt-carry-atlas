\\ The dense cache still holds small primes. A large prime owns one
\\ replaceable slot. Checking the full tag prevents false hits on collision.
tags=[];
coefficient(E,M,F)={
  my(a=1);
  for(h=1,matsize(F)[1],
    my(p=F[h,1],e=F[h,2],t,b=1);
    if(p<=#cache,
      if(cache[p],t=cache[p][1],
        t=ellap(E,p);traces++;cache[p]=[t,1]),
      my(slot=p%#tags+1);
      if(tags[slot] && tags[slot][1]==p,t=tags[slot][2],
        t=ellap(E,p);traces++;tags[slot]=[p,t]));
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
