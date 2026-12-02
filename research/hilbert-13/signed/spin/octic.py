"""Restrict the half-spin A7 octic to a line from a reduced septic; exact modular arithmetic."""
from collections import deque
from math import comb
import random
import sympy as sp
p=337
omega=pow(int(sp.primitive_root(p)),(p-1)//7,p)
def invert(z):return pow(int(z)%p,-1,p)
even=[0,3,5,6]
odd=[1,2,4,7]
def C(x,src,dst):
    fourier=[sum(y*pow(omega,(-k*j)%7,p) for k,y in enumerate(x))*invert(7)%p for j in range(7)]
    m=[[0]*4 for i in range(4)]
    for i,v in enumerate(src):
        for s in range(3):
            bit=1<<s; j=dst.index(v^bit)
            sign=(-1)**(bin(v&(bit-1)).count('1'))
            m[j][i]=sign*(14*fourier[6-s] if v&bit else fourier[1+s])%p
    return m
def transvec(i):
    v=[0]*7;v[i]=1;v[i+1]=-1;return v
def mul(a,b):
    return [[sum(x*y for x,y in zip(row,col))%p for col in zip(*b)] for row in a]
generators=[]
for i in range(1,6):
    g=mul(C(transvec(0),odd,even),C(transvec(i),even,odd))
    generators.append([[v*invert(2)%p for v in row] for row in g])
def normalize(v):return min(v,tuple(-i%p for i in v))
def orbit(l):
    points={normalize(l)};q=deque(points)
    while q:
        v=q.popleft()
        for g in generators:
            s=normalize(tuple(sum(x*y for x,y in zip(v,col))%p for col in zip(*g)))
            if s not in points:points.add(s);q.append(s)
    return points
points=orbit((2,3,5,9));assert len(points)==2520
def rref(mat):
    a=[list(map(lambda i:i%p,row)) for row in mat]
    piv=[];m=len(a);r=0
    for j in range(len(a[0])):
        i=next((i for i in range(r,m) if a[i][j]),None)
        if i is None:continue
        a[r],a[i]=a[i],a[r]
        a[r]=[w*invert(a[r][j])%p for w in a[r]]
        for i in range(m):
            if i!=r:
                c=a[i][j]
                a[i]=[(w-c*z)%p for w,z in zip(a[i],a[r])]
        piv.append(j);r+=1
        if r==m:break
    return a,piv
def kernel(m):
    rr,piv=rref(m)
    n=len(m[0]);free=[j for j in range(n) if j not in piv]
    v=[]
    for j in free:
        t=[0]*n;t[j]=1
        for i,k in enumerate(piv):t[k]=-rr[i][j]%p
        v.append(t)
    return v
def dot(a,b):return sum(x*y for x,y in zip(a,b))%p
def octic(v1,v2):
    f=[0]*9
    for row in points:
        c,d=dot(row,v1),dot(row,v2)
        for j in range(9):f[j]+=pow(c,8-j,p)*pow(d,j,p)
    return [comb(8,j)*v%p for j,v in enumerate(f)]
def tangent_line(x,dx,vs):
    m,dm=C(x,even,odd),C(dx,even,odd)
    _,piv=rref(m);free=[j for j in range(4) if j not in piv]
    out=[]
    for v in vs:
        aug=[m[i]+[-dot(dm[i],v)] for i in range(4)]
        aug.extend([[int(i==j) for i in range(4)]+[0] for j in free])
        rr,cols=rref(aug);assert cols==list(range(4))
        out.append([r[-1] for r in rr[:4]])
    return out
def octic_derivative(vs,dvs):
    out=[0]*9
    for row in points:
        c,d=[dot(row,v) for v in vs]
        s,t=[dot(row,v) for v in dvs]
        for j in range(9):
            if j<8:out[j]+=(8-j)*s*pow(c,7-j,p)*pow(d,j,p)
            if j:out[j]+=j*t*pow(c,8-j,p)*pow(d,j-1,p)
    return [comb(8,j)*y%p for j,y in enumerate(out)]
def get_x(rng):
    while True:
        left=rng.sample(range(1,p),4)
        S=[-sum(l**i for l in left)%p for i in (1,2,3)]
        e1=S[0];e2=(e1**2-S[1])*invert(2)%p;e3=(S[2]-e1*S[1]+e2*S[0])*invert(3)%p
        right=[j for j in range(1,p) if (j**3-e1*j*j+e2*j-e3)%p==0]
        x=left+right
        if len(set(x))==7:
            assert all(sum(j**i for j in x)%p==0 for i in (1,2,3))
            return x
def check_moduli(x):
    vs=kernel(C(x,even,odd)); assert len(vs)==2
    f=octic(*vs)
    tangents=kernel([[pow(i,j,p) for i in x] for j in (0,1,2)]+[[1]+[0]*6])
    assert len(tangents)==3 and x[0]
    der=[octic_derivative(vs,tangent_line(x,dx,vs)) for dx in tangents]
    fp=[(k+1)*f[k+1]%p for k in range(8)]+[0]
    orbitrows=[f,fp,[k*t%p for k,t in enumerate(f)],[0]+[(9-k)*f[k-1]%p for k in range(1,9)]]
    assert len(rref(orbitrows)[1])==4
    rank=len(rref(orbitrows+der)[1]);return rank,f
def factor(x):
    v=kernel(C(x,even,odd));assert len(v)==2
    f=octic(*v)
    q=sp.Poly.from_list(list(reversed(f)),sp.Symbol('t'),modulus=p)
    if q.degree()!=8 or q.gcd(q.diff()).degree()!=0:return None
    return tuple(sorted(k.degree() for k,e in q.factor_list()[1]))
if __name__=='__main__':
    rng=random.Random(117)
    x=get_x(rng)
    rank,f=check_moduli(x)
    print('moduli',p,x,'restricted octic',f,'full tangent rank',rank,flush=True)
    targets=[lambda d:d==(8,),lambda d:d==(1,7),lambda d:sum(i%2==0 for i in d)==1 and 2 in d and all(i%2 for i in d if i!=2)]
    found=set()
    for it in range(200):
        x=get_x(rng);d=factor(x)
        if d:
            for j,target in enumerate(targets):
                if j not in found and target(d):
                    print('Frobenius',p,x,d,flush=True);found.add(j)
        if len(found)==3:break
    assert rank==7 and len(found)==3
