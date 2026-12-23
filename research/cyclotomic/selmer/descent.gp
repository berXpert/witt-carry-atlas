\\ PARI/GP 2.19.1. Exact 3-descent inputs for y^2 = x^3 - 34^2*x.
\\ From the repository root, gp -fq research/cyclotomic/selmer/descent.gp
require_true(ok, label) = if(!ok, error(label));

descent() = {
  my(A = -34^2, E = ellinit([A, 0]), P = [-2,48], Q = [-16,120]);
  my(H = 3*x^4 + 6*A*x^2 - A^2, G = y^8 - 6*17^2*y^4 - 3*17^4);
  my(K, pr, splits, units, ratios, w, depths, lines, counts, test);
  require_true(polresultant(H, y^2*(x^2+A) - 34^2*x, x) == 16*34^8*G, "elimination");
  require_true(polisirreducible(G), "point orbit");
  K = bnfinit(G, 1);
  require_true(nfcertify(K) == [], "maximal order");
  require_true(bnfcertify(K) == 1, "class group certification");
  require_true(K.disc == -2^18*3^7*17^4 && K.sign == [2,3], "field data");
  require_true(K.cyc == [6], "class group");
  require_true(nfinit(y^4 - 6*17^2*y^2 - 3*17^4).sign == [2,1], "fixed field");
  print("Point field ", G, ", discriminant ", K.disc);
  print("Signatures (field, fixed field) = [[2, 3], [2, 1]], certified class group ", K.cyc);
  splits = apply(p -> apply(q -> [q.e,q.f], idealprimedec(K,p)), [2,3,17]);
  require_true(splits == [[[8,1]],[[8,1]],[[2,4]]], "prime decomposition");
  print("Prime (e,f) above 2,3,17 = ", splits);
  pr = idealprimedec(K,3)[1];
  units = apply(v -> Mod(Polrev(v,y)/19652, G), [
    [496213,280041,59245,2601,-935,-51,-47,1],
    [12759061,-1606551,132651,-2601,91035,-14025,2193,-343]
  ]);
  for(i=1,2,
    require_true(denominator(nfalgtobasis(K,units[i])) == 1 && norm(units[i]) == 1, "unit"));
  ratios = apply(a -> a/nfgaloisapply(K,-y,a), units);
  w = ratios[1]*ratios[2]/(1+y^3)^3;
  depths = apply(a -> idealval(K,a-1,pr), [ratios[1],ratios[2],ratios[1]*ratios[2],w]);
  require_true(depths == [7,7,9,11], "local depths");
  print("Depths (u, v, uv, uv/(1+z^3)^3) = ", depths);
  test = apply(a -> nfislocalpower(K,pr,a,3), [ratios[1],w,ratios[1]*w,ratios[1]/w]);
  require_true(test == [0,0,0,0], "local independence");
  print("Local cube flags (u, w, uw, u/w) = ", test);
  require_true(ellisoncurve(E,P) && ellisoncurve(E,Q), "points");
  lines = [P,Q,elladd(E,P,Q),ellsub(E,P,Q)];
  counts = apply(p -> ellcard(ellinit([A,0],p)), [3,11,23]);
  require_true(counts == [4,12,24], "reduction orders");
  print("Group orders at 3,11,23 = ", counts);
  for(i=1,2,
    my(p = [11,23][i], Ep = ellinit([A,0],p));
    test = apply(B -> ellmul(Ep,B,counts[i+1]/3) == [0], lines);
    require_true(test == [[0,0,1,0],[1,0,0,0]][i], "rational lower bound");
    print("Annihilation flags at ", p, " (P, Q, P+Q, P-Q) = ", test));
  print("All descent inputs verified.");
};
iferr(descent(), err, print(err); quit(1));
quit(0);
