"""Modular upper bounds for sections in the 720 class using functors of seven letters."""
from itertools import combinations, combinations_with_replacement, product, permutations
from math import comb
import numpy as np
import sympy as sp

p = 1009
x,t = sp.symbols("x t")
models = [
 (485, [424,741,198,652,451,8,0,1],[179,57,667,490,405],[467,921,857],[255,300,814],778),
 (488, [856,368,171,113,936,348,0,1],[466,986,337,665,900],[787,699,173],[404,785,989],244)
]
weights = [0,3,4,5,6,8,9]
def tx(f): return sp.Poly(f,t,modulus=p)
def px(f): return sp.Poly(f,x,modulus=p)
def poly(c,z): return sum(a*z**i for i,a in enumerate(c))
def echelon(matrix):
    a=np.array(matrix,dtype=np.int64)%p
    n,m=a.shape; row=0; piv=[]
    for j in range(m):
        idx=np.flatnonzero(a[row:,j])
        if not len(idx): continue
        k=idx[0]+row; a[[row,k]]=a[[k,row]]
        v=a[row]*pow(int(a[row,j]),-1,p)%p
        a=(a-a[:,j,None]*v)%p; a[row]=v
        piv.append(j); row+=1
        if row==n: break
    return a[:row],piv
def kernel(a):
    r,piv=echelon(a); free=[i for i in range(a.shape[1]) if i not in piv]
    out=np.zeros((len(free),a.shape[1]),dtype=np.int64)
    for i,f in enumerate(free):
        out[i,f]=1;out[i,piv]=-r[:,f]%p
    return out

def frames(c0,c1,c2,b2,b6,return_functions=False):
    F=poly(c0,x)+t*poly(c1,x)+t**2*poly(c2,x)-t**3
    disc=tx(sp.discriminant(F,x)).monic()
    for z in b2: disc=disc.exquo(tx((t-z)**2))
    disc=disc.exquo(tx((t-b6)**4)); N=disc.sqf_part().monic()
    assert N.degree()==4 and N*N==disc
    sub=sp.Poly(sp.subresultants(F,sp.diff(F,x),x)[-2],x)
    r=(-tx(sub.nth(0))*sp.invert(tx(sub.nth(1)),N))%N
    co=[tx(sp.Poly(F,x).nth(i))%N for i in range(8)]
    q=[tx(0)]*7; q[6]=co[7]
    for i in reversed(range(1,7)):q[i-1]=(co[i]+r*q[i])%N
    assert (co[0]+q[0]*r)%N==tx(0)
    hs=[]
    for w in weights:
        mons=sorted([(3*i+7*j,i,j) for i in range(7) for j in range(7) if 3*i+7*j<=28+w])
        assert mons[-1][0]==28+w
        cols=[]
        for _,i,j in mons:
            block=[]
            for k in range(6):
                rem=(tx(t**j)*(int(i==k)-int(i==6)*q[k]))%N
                block.extend(int(rem.nth(z))%p for z in range(4))
            cols.append(block)
        sols=kernel(np.array(cols).T)
        v=next(v for v in sols if v[-1]);v=v*pow(int(v[-1]),-1,p)%p
        hs.append(sum(int(a)*x**i*t**j for a,(_,i,j) in zip(v,mons)))
    result=[]
    for c,e in [(c,2) for c in b2]+[(b6,6)]:
        fac=px(F.subs(t,c)).sqf_list()[1]; den=pow(int(N.eval(c))%p,-1,p)
        hm=[px(h.subs(t,c)*den) for h in hs];basis=[];vals=[]
        for v in reversed(range(e)):
            if v:
                divisor=px(1)
                for f,m in fac:divisor*=f**((v*m+e-1)//e)
                a=np.array([[int((h%divisor).nth(k))%p for h in hm] for k in range(divisor.degree())])
                ker=kernel(a)
            else:ker=np.eye(7,dtype=np.int64)
            for b in ker:
                if len(echelon(basis+[b])[1])>len(basis):
                    basis.append(b);vals.append(v)
        assert len(basis)==7
        result.append((c,e,vals,np.array(basis,dtype=np.int64)))
    if return_functions: return result,F,N,hs
    return result

def change_matrix(indices,basis,kind):
    out=np.zeros((len(indices),len(indices)),dtype=np.int64)
    pos={v:j for j,v in enumerate(indices)}
    for ii,I in enumerate(indices):
        for perm in product(range(7),repeat=len(I)):
            tup=tuple(sorted(perm))
            if tup not in pos:continue
            coeff=1
            for a,b in zip(I,perm):coeff=coeff*int(basis[a,b])%p
            if kind=='ext':coeff*=(-1)**sum(a>b for a,b in combinations(perm,2))
            out[ii,pos[tup]]+=coeff
    return out%p

def test(frame,kind,degree,l=-2,b=2,mm=(1,1,1,3),get_kernel=False):
    f=combinations if kind=='ext' else combinations_with_replacement
    indices=list(f(range(7),degree));cols=[]
    for i,I in enumerate(indices):
        for k in range(1+(sum(weights[h] for h in I)+7*l+b)//7): cols.append((i,k))
    rows=[]
    for (c,e,v,base),m in zip(frame,mm):
        mat=change_matrix(indices,base,kind)
        for j,I in enumerate(indices):
            for d in range(max(0,(sum(v[h] for h in I)-m+e-1)//e)):
                rows.append([mat[j,i]*(comb(k,d)*pow(c,k-d,p)%p) if k>=d else 0 for i,k in cols])
    m=np.array(rows,dtype=np.int64).reshape((-1,len(cols)));ker=kernel(m)
    return (len(cols),len(rows),len(ker)) if not get_kernel else (indices,cols,ker)

def hodge(data):
    frame,F,N,hs=frames(*data,return_functions=True)
    inds,cols,ker=test(frame,'ext',3,get_kernel=True)
    assert len(ker)==1
    trim=list(combinations(range(1,7),3))
    components={I:[0]*3 for I in inds}
    for (i,k),v in zip(cols,ker[0]):components[inds[i]][k]=int(v)
    assert all(not any(v) for I,v in components.items() if 0 in I)
    print('tensor coefficients in ordered triples, sorted lexicographically',
          [(I,*components[I][:2]) for I in trim],flush=True)
    # Hitchin's quartic for a 3-form on a six-space: K(v)=(i_v a) wedge a,
    # using Lambda^5 ~= V tensor det(V*) and lambda=tr(K^2)/6.
    alpha={I:poly(components[I],t) for I in trim}
    def parity(seq):return (-1)**sum(h>j for h,j in combinations(seq,2))
    def hitchin(z):
        A={I:int(sp.sympify(v).subs(t,z))%p for I,v in alpha.items()};K=np.zeros((6,6),dtype=np.int64)
        for I,v in A.items():
            for i,h in enumerate(I):
                u=I[:i]+I[i+1:]
                for J,w in A.items():
                    if set(u).intersection(J):continue
                    missing=next(iter(set(range(1,7))-set(u)-set(J)))
                    K[missing-1,h-1]+=v*w*((-1)**(i+missing-1))*parity(u+J)
        K=K%p; K2=(K@K)%p; q=int(K2[0,0]); assert np.array_equal(K2,q*np.eye(6,dtype=np.int64))
        return q
    vals=[hitchin(z) for z in range(5)]
    V=sp.Matrix([[pow(z,k,p) for k in range(5)] for z in range(5)])
    qcoeff=[int(k)%p for k in V.inv_mod(p)*sp.Matrix(vals)]
    q=tx(poly(qcoeff,t)); print('Hitchin quartic in the covector-frame units',q.as_expr())
    if not q.is_zero:
        lin=q.exquo(tx((t-data[-1])**2));print('normalized quartic remaining factor',lin.monic().as_expr())
    # The other invariant is the fourth power sum of the 35 signed triple
    # coordinates. Evaluate over the degree-seven algebra, without splitting it.
    ratio=[]
    for zz in [0,1,2]:
        ff=px(F.subs(t,zz)); assert ff.gcd(ff.diff()).degree()==0
        mon=[px(x**k)%ff for k in range(13)]
        tr=np.array([sum(int((px(row.as_expr()*x**k)%ff).nth(k)) for k in range(7))%p for row in mon[:7]],dtype=np.int64)
        reduction=np.array([[int(v.nth(k))%p for k in range(7)] for v in mon],dtype=np.int64)
        pol=[px(h.subs(t,zz)*pow(int(N.eval(zz))%p,-1,p))%ff for h in hs]
        gram7=sp.Matrix([[sum(int(((a*b)%ff).nth(k))*int(tr[k]) for k in range(7))%p for b in pol] for a in pol])
        dualcoeff=np.array(gram7.inv_mod(p).tolist(),dtype=np.int64) @ np.array([[int(v.nth(i)) for i in range(7)] for v in pol],dtype=np.int64)%p
        tensor=np.zeros((7,7,7),dtype=np.int64)
        for I,v in alpha.items():
            for J in permutations(I):
                sign=(-1)**sum(h>j for h,j in combinations(J,2))
                tensor[J]=sign*int(sp.sympify(v).subs(t,zz))%p
        coeff=np.einsum('ijk,ia,jb,kc->abc',tensor,dualcoeff,dualcoeff,dualcoeff,optimize=True)%p
        def square(coeff):
            acc=np.zeros((13,13,13),dtype=np.int64)
            for i,j,k in product(range(7),repeat=3):
                acc[i:i+7,j:j+7,k:k+7]+=coeff[i,j,k]*coeff
            return np.einsum('ijk,ia,jb,kc->abc',acc%p,reduction,reduction,reduction,optimize=True)%p
        s4=int(np.einsum('ijk,i,j,k',square(square(coeff)),tr,tr,tr,optimize=True))%p*pow(6,-1,p)%p
        gdet=int(gram7.det())*pow(7,-1,p)%p
        ix=hitchin(zz)*pow(gdet,-1,p)%p
        ratio.append(s4*pow(ix,-1,p)%p)
    print('S4/Hitchin at t=0,1,2:',ratio)
    t0=0; f=px(F.subs(t,t0));assert f.gcd(f.diff()).degree()==0
    def trace(h):
        return sum(int((px(h.as_expr()*x**k)%f).nth(k)) for k in range(7))%p
    hs=[px(h.subs(t,t0)*pow(int(N.eval(t0))%p,-1,p))%f for h in hs[1:]]
    hs=[h-px(trace(h)*pow(7,-1,p)) for h in hs]
    gram=sp.Matrix([[trace(h*j) for j in hs] for h in hs])
    gi=gram.inv_mod(p); gd=int(gram.det())%p; assert gd
    inv3=sp.Matrix([[int(gi.extract([i-1 for i in I],[j-1 for j in J]).det())%p for J in trim] for I in trim])
    a=sp.Matrix([components[I][0] for I in trim]);raised=inv3*a
    dual=[]
    for I in trim:
        J=tuple(j for j in range(1,7) if j not in I)
        sg=(-1)**sum(k>l for k,l in combinations(J+I,2))
        dual.append(int(raised[trim.index(J)])*sg%p)
    eig=dual[0]*pow(int(a[0]),-1,p)%p
    assert all((q-int(v)*eig)%p==0 for q,v in zip(dual,a))
    assert gd*eig**2%p==p-1
    print('t=0, det(Gram), eigenvalue relative to the unnormalized h-volume:',gd,eig)
    # Fix sheet j by x_j ~ 105^j t^(3/7) at infinity. This fixes the orientation.
    zeta=105; powers=[(5*w)%7 for w in weights]
    fourier=sp.Matrix([[pow(zeta,j*i,p) for i in powers] for j in range(7)])
    c0,c1,c2,b2,b6=data
    detT=int(fourier.det())*pow(7,-1,p)*((t0-b6)**2)
    for c in b2: detT*=t0-c
    detT%=p;assert 7*detT**2%p==gd
    oriented=eig*detT%p;print('ordered eigenvalue',oriented,' (basis d_j=e_j-e_6, j=0,...,5)')
    # Trace of the forward 7-cycle on that eigenspace of covariant 3-forms.
    gram0=sp.eye(6)+sp.ones(6);inv0=gram0.inv_mod(p)
    keys=list(combinations(range(6),3))
    raise0=sp.Matrix([[int(inv0.extract(J,K).det())%p for K in keys] for J in keys])
    def sign(seq):return (-1)**sum(k>l for k,l in combinations(seq,2))
    rows=[]
    for I in keys:
        J=tuple(j for j in range(6) if j not in I);rows.append(raise0.row(keys.index(J))*sign(J+I))
    star=sp.Matrix.vstack(*rows)
    # g sends e_i to e_(i+1); covectors transform by (g inverse)^T.
    g=sp.Matrix([[int(i==(j+1)%7)-int(i==0) for j in range(6)] for i in range(6)])
    cova=g.inv().T
    a3=sp.Matrix([[int(cova.extract(I,J).det())%p for J in keys] for I in keys])
    char=int(((sp.eye(20)+star*pow(oriented,-1,p))*a3).trace())*pow(2,-1,p)%p
    print('trace of (0 1 2 3 4 5 6) on the value 3-forms',char,'dual',(-1-char)%p)
    return eig

if __name__=='__main__':
    for label,*data in models:
        f=frames(*data)
        for kind,k in [('ext',2),('ext',3),('sym',3)]:
            print(label,kind,k,test(f,kind,k),flush=True)
        hodge(data)
