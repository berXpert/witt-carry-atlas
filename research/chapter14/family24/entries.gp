read("research/signed/retention/retention.gp");
entries24(row,id)={
 if(#row!=14 || row[8]!=4,return());
 my(v=row[4],l=2+#v,P=concat([11,23],v),s=row[2]/row[3]);
 forstep(i=11,13,2,
   my(omit=0);
   for(j=1,#row[i],
     my(p=row[i][j]);
     if(setsearch(v,p),next);
     if(!omit && row[i+1][j]%3,omit=p,P=concat(P,[p])));
   need(omit,"section"));
 need(#P==l+4,"size");
 my(N=Mod(obmat(P,s),3),B=N[1..l,l+1..l+4],Y0=-N[1..l,1..l]^-1*B);
 my(S=N[l+1..l+4,l+1..l+4]+N[l+1..l+4,1..l]*Y0);
 need(matrank(S)==4-row[9],"nullity");
 for(mask=0,15,
   my(Z=matdiagonal(vector(4,i,1+bittest(mask,i-1)))*S);
   if(Z==-Z~,
     print([id,row[1],row[2],row[3],mask,lift([Z[1,2],Z[1,3],Z[1,4],Z[2,3],Z[2,4],Z[3,4]])]);
     return()));
 error("skew scaling")
};
{for(id=23,24,
  my(rows=readvec(Str("research/chapter14/family",id,"/panel.txt")));
  for(i=1,#rows,entries24(rows[i],id)))}
quit
