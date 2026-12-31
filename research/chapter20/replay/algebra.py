import sympy as S
import itertools
z=S.symbols('z')
def red(X):return X.applyfunc(lambda f:S.Poly(f,z,modulus=3).as_expr())
def matrix(w,beta=1):
 M=S.eye(2)
 for a,c in zip(w[::2],w[1::2]):
  a,c=int(a),int(c);b=(beta-a+1)%3-1
  M=red((S.eye(2)+z*S.Matrix([1,b])*S.Matrix([[a-c*b*b,c*b]]))*M)
  beta=b
 return M
words=['2'+a+'1'+c for a,c in itertools.product('12',repeat=2)]
if __name__=='__main__':
 for w in words:
  M=matrix(w);print(w,M,'det',red(S.Matrix([M.det()])), 'tr',M.trace())
 for a,b in itertools.combinations(words,2):
  print(a,b,red(matrix(a+b)-matrix(b+a)))
