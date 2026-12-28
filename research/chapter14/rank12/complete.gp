read("research/signed/retention/retention.gp");
taterow(c,v)={
 my(t=lift(Mod(-(1-3*v^2)^2/(12*v^2),c)));
 my(C=select(w->nfmodpr(nf,X,w)==t,idealprimedec(nf,c))[1]);
 [0,nfmodprinit(nf,C),c^C.f]
};
bounds(T,I)={
 my(k=#I,h=matsize(T)[1]-k,t=matrank(T),a=matrank(vecextract(T,I,[1..k])),b=t-a);
 [a+2*b,a+2*b+2*((h-b)\2),a]
};
choose(T,I,J,a)={
 my(k=#I);
 for(i=1,#J,
   if(matrank(vecextract(T,concat(I,J[i]),[1..k]))==a,return(J[i]))
 );
 J[1]
};
decide(L,s,U,Fcols,rows,adaptive)={
 my(m=#L,J=[1..m],I=[],T=matrix(m,0));
 while(1,
   my(i=J[1]);
   if(#I,
     my(q=bounds(T,I));
     if(q[1]==m || q[2]<m,return([I,q[1],q[2]]));
     if(adaptive,i=choose(T,I,J,q[3]))
   );
   my(z=column(L[i],s)[1],v=U^-1*Mod(vector(4,j,obstruct(Fcols[j],z))~,3));
   z/=prod(j=1,4,Fcols[j][1]^lift(v[j]));
   my(c=Mod(vector(m,j,obstruct(rows[j],z))~,3));
   T=if(#I,matconcat([T,c]),Mat(c));
   I=concat(I,i);J=select(w->w!=i,J)
 )
};
trial(n,j,L,s,F,expected)={
 my(m=#L,U=Mod(obmat(F,s),3),Z=apply(p->column(p,s),F),rows=apply(p->taterow(p,s%p),L));
 need(m==n-2 && matdet(U)!=0,"fixed block");
 my(r=decide(L,s,U,Z,rows,1),fixed=decide(L,s,U,Z,rows,0));
 my(N=Mod(obmat(concat(F,L),s),3),D=N[5..m+4,5..m+4]-N[5..m+4,1..4]*U^-1*N[1..4,5..m+4]);
 my(d=matrank(D));
 need(4+d==expected && matrank(N)==expected,"control");
 for(mask=1,2^m-1,
   my(I=select(i->bittest(mask,i-1),[1..m]),q=bounds(vecextract(D,[1..m],I),I));
   need(q[1]<=d && d<=q[2] && (q[1]-d)%2==0,"envelope")
 );
 for(k=1,2,my(v=[r,fixed][k]);need(#v[1]<m && v[2]<=d && d<=v[3] && ((v[2]==m)==(d==m)),"decision"));
 print([n,j,d,r,fixed])
};
mixed(n,j,L,answer)=trial(n,j,L,634454265637743456+2147070006182290398*j,[11,23,4518872583697,313],answer);
mixed(6,13361113988104642,[47,61,59,71],6);
mixed(6,2060468364675442,[47,61,59,71],8);
mixed(8,1019058958165737,[47,61,373,59,71,191],8);
mixed(8,63622860692574468488,[47,61,83,59,71,107],10);
more(n,j,L,s0,D,answer)=trial(n,j,L,s0+D*j,[11,23,397,347],answer);
more(10,12031,[47,59,61,71,83,107,131,167],342228616713804538361802,487954630098522642994422,10);
more(10,546,[47,59,61,71,83,107,131,431],1043480779729645462425642,1259332009415947659464646,12);
more(12,5546,[47,59,61,71,83,107,131,167,179,191],13492775705470963405977124524,16682680848438390641336293758,12);
more(12,1291,[47,59,61,71,83,107,131,167,179,191],15954154847043840713715266226,16682680848438390641336293758,14);
worst(m)={
 my(D=Mod(matrix(m,m,i,j,sign(j-i)),3),count=0);
 for(mask=1,2^m-1,
   my(I=select(i->bittest(mask,i-1),[1..m]),q=bounds(vecextract(D,[1..m],I),I));
   need(q[1]==#I+#I%2 && q[2]==m,"worst case");
   if(q[1]<m,count++)
 );
 print("size, ambiguous nonempty subsets ",[m,count])
};
forstep(m=4,10,2,worst(m));
extremes()={
 for(b=0,2,
   my(S=Mod(matrix(6,6),3),seen=Set([]));
   for(i=1,b,S[2+i,i]=Mod(1,3);S[i,2+i]=Mod(-1,3));
   my(q=bounds(S[,1..2],[1,2]));
   for(c=0,728,
     my(z=c);
     for(i=3,5,for(j=i+1,6,S[i,j]=Mod(z%3,3);S[j,i]=-S[i,j];z=z\3));
     seen=setunion(seen,[matrank(S)])
   );
   need(seen==vector((q[2]-q[1])/2+1,i,q[1]+2*(i-1)),"attainable ranks");
   print("b, attained ",[b,seen])
 )
};
extremes();
