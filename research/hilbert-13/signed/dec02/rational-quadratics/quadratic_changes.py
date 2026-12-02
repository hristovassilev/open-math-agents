"""The rational quadratic Tschirnhaus locus: exact arithmetic on split mod-p fibers."""
import itertools, math, os, sys
from collections import defaultdict
import numpy as np
from numba import njit
from sympy import Poly, symbols, factor_list
P = int(os.environ.get("H13_P","251"))
parameters=tuple(map(int,os.environ.get("H13_PARAMS","1,7,10").split(",")))
a,b,c=parameters
x=[r for r in range(P) if (r**7+a*r**3+b*r**2+c*r+1)%P==0]
assert len(x)==7
invweight=[pow((7*r**6+3*a*r*r+2*b*r+c)%P,-1,P) for r in x]
N=5
zero=(0,)*N
one={zero:1}
def unit(k):return tuple(int(i==k) for i in range(N))
def mons(d,n=N):
 if n==1: yield (d,);return
 for j in range(d,-1,-1):
  for tail in mons(d-j,n-1):yield (j,)+tail
def add(f,g,coeff=1):
 h=dict(f)
 for m,v in g.items():h[m]=(h.get(m,0)+coeff*v)%P
 return {m:v for m,v in h.items() if v}
def mul(f,g):
 h={}
 for m,u in f.items():
  for n,v in g.items():
   ij=tuple(i+j for i,j in zip(m,n));h[ij]=(h.get(ij,0)+u*v)%P
 return {m:v for m,v in h.items() if v}
def power(f,k):
 h=one
 for _ in range(k):h=mul(h,f)
 return h
def determinant(H):
 h={}
 for perm in itertools.permutations(range(len(H))):
  term=one
  for i,j in enumerate(perm):term=mul(term,H[i][j])
  h=add(h,term,(-1)**sum(i>j for i,j in itertools.combinations(perm,2)))
 return h
def shape(chart_value):
 yy=[{unit(i):1} for i in range(5)]
 # h(y)= y6+3y1+5y2+9y3+16y4+26y5, in the convention sum y_i=0
 y6={zero:chart_value}
 for i,n in enumerate([3,5,9,16,26]): y6=add(y6,yy[i],-n)
 yy.append(y6)
 y7={}
 for y in yy:y7=add(y7,y,-1)
 yy.append(y7)
 ms=[]
 for k in range(6):
  m={}
  for i,y in enumerate(yy):m=add(m,y,pow(x[i],k,P)*invweight[i])
  ms.append(m)
 H=[[ms[i+j] for j in range(3)] for i in range(4)]
 eq=[]
 for d in [2,3,4]:
  f={}
  for y in yy:f=add(f,power(y,d))
  eq.append((d,f))
 eq.extend((3,determinant([H[i] for i in I])) for I in itertools.combinations(range(4),3))
 return eq,H
@njit
def echelon(A,p):
 n=A.shape[1]; B=np.zeros((n,n),np.int16);used=np.zeros(n,np.bool_);invs=np.zeros(p,np.int16)
 for i in range(1,p):
  for j in range(1,p):
   if i*j%p==1:invs[i]=j;break
 for r in A:
  for j in range(n):
   v=r[j]
   if not v:continue
   if used[j]:
    for k in range(j+1,n):r[k]=(int(r[k])-int(v)*int(B[j,k]))%p
    r[j]=0
   else:
    for k in range(j,n):B[j,k]=int(r[k])*int(invs[v])%p
    used[j]=True;break
 return B,used
def macaulay(chart,d):
 eq,H=shape(chart)
 basis=[m for t in range(d,-1 if chart else d-1,-1) for m in mons(t)]
 lookup={m:i for i,m in enumerate(basis)}
 pieces=[]
 for degree,f in eq:
  powers=[m for t in range(d-degree,-1 if chart else d-degree-1,-1) for m in mons(t)]
  rows=np.zeros((len(powers),len(basis)),np.int16)
  for j,v in enumerate(powers):
   for w,c in f.items(): rows[j,lookup[tuple(i+k for i,k in zip(v,w))]]=c
  pieces.append(rows)
 A=np.concatenate(pieces)
 B,used=echelon(A,P)
 print('chart',chart,'degree',d,'matrix',A.shape,'rank',sum(used),'cokernel',sum(~used),flush=True)
 return B,used,basis,lookup
@njit
def reduce_rows(A,B,used,p):
 for r in A:
  for j in range(B.shape[0]):
   v=r[j]
   if not v or not used[j]:continue
   for k in range(j+1,B.shape[0]):r[k]=(int(r[k])-int(v)*int(B[j,k]))%p
   r[j]=0
 return A
def mults():
 B,used,basis,lookup=macaulay(1,9)
 U=[basis[j] for j in range(len(basis)) if not used[j]]
 assert len(U)==144 and max(map(sum,U))<=8
 L=[]
 for i in range(N):
  A=np.zeros((len(U),len(basis)),np.int16)
  for j,m in enumerate(U):A[j,lookup[tuple(e+int(k==i) for k,e in enumerate(m))]]=1
  A=reduce_rows(A,B,used,P)
  L.append(A[:,~used].astype(np.int64))
 return L
def BM(s):
 C=[1];B=[1];L=0;m=1;b=1
 for n,v in enumerate(s):
  d=(v+sum(C[i]*s[n-i] for i in range(1,L+1)))%P
  if not d:m+=1;continue
  T=C[:];q=d*pow(b,-1,P)%P
  C.extend([0]*max(0,len(B)+m-len(C)))
  for i,w in enumerate(B):C[i+m]=(C[i+m]-q*w)%P
  if 2*L<=n: L=n+1-L;B=T;b=d;m=1
  else:m+=1
 return C[:L+1]
def check_etale(L):
 # a degree-144 squarefree scalar Wiedemann recurrence certifies that
 # the whole 144-dimensional algebra is etale and monogenic.
 rng=np.random.default_rng(73);t=symbols('t')
 for trial in range(35):
  coeff=rng.integers(0,P,5);T=sum(c*M for c,M in zip(coeff,L))%P
  u=rng.integers(0,P,144);v=rng.integers(0,P,144);s=[]
  for _ in range(290):s.append(int(u@v)%P);v=(T@v)%P
  C=BM(s)
  if len(C)!=145:continue
  f=Poly.from_list(C,t,modulus=P)
  if f.gcd(f.diff()).degree():continue
  factors=f.factor_list()[1]
  print('separating linear form',coeff.tolist(),'squarefree degree',f.degree(),'cycle type',sorted(g.degree() for g,e in factors),flush=True)
  return
 raise AssertionError('No separating squarefree coordinate found')
def check_boundary():
 # A point on the boundary for a pole equal to x_i lies on a line from
 # the i-th point of the rational normal curve to some other point of it,
 # or on its tangent there. Check the entire join incl limiting tangent using
 # polynomial coordinates of a conic pencil as detailed in NOTES.
 from sympy import gcd
 s,t=symbols('s t')
 for k,r in enumerate(x):
  # direction at x_j (j!=k) is proportional to D/(x_j-s), D=prod_{j!=k}(x_j-s).
  # For s=x_j the construction still gives a nonzero centered vector; at s=inf
  # use the independent projected limit, subtract a common constant first.
  # choose j0 != k for the affine baseline; differences have denominator via D.
  js=[j for j in range(7) if j!=k];j0=js[0]
  def coordinates(z):
   raw=[]
   for i in range(7):
    if i==k or i==j0:raw.append(0);continue
    if z is None:raw.append((x[j0]-x[i])%P);continue
    raw.append((x[j0]-x[i])*math.prod((x[j]-z) for j in js if j not in (j0,i))%P)
   mean=sum(raw)*pow(7,-1,P)%P
   return [(u-mean)%P for u in raw]
  # Q_j(t,s)=sum_i(A_i t + base_i(s))^j with leading coeff constant nonzero;
  # as polynomials in s the two pairwise resultants have degrees <= 4*2j.
  import sympy as sp
  def res(z):
   base=coordinates(z);vec=[7*int(i==k)-1 for i in range(7)]
   forms=[]
   for d in (2,3,4):
    forms.append(Poly.from_list([sum(math.comb(d,j)*u**j*v**(d-j) for u,v in zip(vec,base))%P for j in range(d,-1,-1)],t,modulus=P))
   return tuple(int(forms[0].resultant(f))%P for f in forms[1:])
  n=33
  values=[res(z) for z in range(n)]
  def interpolate(values):
   out=Poly(0,s,modulus=P);basis=Poly(1,s,modulus=P)
   for i in range(n):
    out+=basis*values[0];values=[(v-u)%P for u,v in zip(values,values[1:])]
    basis=basis*Poly(s-i,s,modulus=P)*pow(i+1,-1,P)
   return out
  g=gcd(interpolate([v[0] for v in values]),interpolate([v[1] for v in values]))
  assert g.degree()==0 and res(None)!=(0,0),(k,g,res(None))
 print('seven boundary joins empty, including tangent and polynomial boundary at infinity',flush=True)
if __name__=='__main__':
 print('signed ordered-root fiber',P,parameters,x,flush=True)
 B,u,_,_=macaulay(0,9);assert all(u)
 if '--fast' not in sys.argv: check_etale(mults())
 if '--group' not in sys.argv and '--fast' not in sys.argv: check_boundary()
