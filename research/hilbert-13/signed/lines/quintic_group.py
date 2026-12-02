"""Finite-field Macaulay certificate for the exact 120 quintic Tschirnhaus choices."""
from math import factorial
import numpy as np
import sympy as sp
from numba import njit


def exponents(d):
    return [(i,j,k,d-i-j-k) for i in range(d+1)
            for j in range(d-i+1) for k in range(d-i-j+1)]


def equations(prime,a,b,c):
    traces=[7]
    coeff=[1,0,0,0,a,b,c,1]
    for k in range(1,26):
        val=sum(coeff[j]*traces[k-j] for j in range(1,min(k,8)))
        if k<=7: val+=k*coeff[k]
        traces.append(-val%prime)
    free0=(5*b*pow(7,-1,prime))%prime
    free4=(4*a*pow(7,-1,prime))%prime
    def eval_coefficient(k,e):
        from math import comb
        i,j,l,m=e
        h=k-sum(e);total=0
        for h1 in range(h+1):
            for m1 in range(m+1):
                power=5*h1+i+2*j+3*l+4*m1
                total+=comb(h,h1)*pow(free0,h-h1,prime)*comb(m,m1)*pow(free4,m-m1,prime)*traces[power]
        return total*(factorial(k)//(factorial(h)*factorial(i)*factorial(j)*factorial(l)*factorial(m)))%prime
    return [{e:v for d in range(k+1) for e in exponents(d) if (v:=eval_coefficient(k,e))}
            for k in (2,3,4,5)]


@njit(cache=True)
def row_echelon(matrix,prime):
    height,width=matrix.shape
    rows=np.full(width,-1,np.int32)
    inverses=np.ones(prime,np.int32)
    for x in range(2,prime):
        inverses[x]=prime-(prime//x)*inverses[prime%x]%prime
    for i in range(height):
        for j in range(width):
            val=matrix[i,j]%prime
            if val==0:continue
            if rows[j]<0:
                inv=inverses[val]
                for k in range(j,width):
                    matrix[i,k]=matrix[i,k]%prime*inv%prime
                rows[j]=i
                break
            prev=rows[j]
            for k in range(j,width):
                matrix[i,k]-=val*matrix[prev,k]
    return rows


@njit(cache=True)
def remainder(matrix,rows,index,prime):
    vec=np.zeros(len(rows),np.int32);vec[index]=1
    for i in range(len(rows)):
        v=vec[i]%prime
        if v and rows[i]>=0:
            for k in range(i,len(rows)):vec[k]-=v*matrix[rows[i],k]
    return vec%prime


def build(prime,a,b,c):
    eq=equations(prime,a,b,c)
    # Rows in increasing construction degree, columns in descending graded order.
    mons=[e for d in range(11,-1,-1) for e in exponents(d)];ids={e:i for i,e in enumerate(mons)}
    specs=[(j,m) for d in range(2,12) for j,k in enumerate((2,3,4,5))
           if d>=k for m in exponents(d-k)]
    mat=np.zeros((len(specs),len(mons)),dtype=np.int32)
    for i,(j,m) in enumerate(specs):
        for e,val in eq[j].items():mat[i,ids[tuple(a+b for a,b in zip(e,m))]]=val
    rows=row_echelon(mat,prime)
    bases=np.nonzero(rows<0)[0]
    if len(bases)!=120 or any(sum(mons[k])>10 for k in bases):return None
    # Multiplication by the first linear coefficient; cyclicity below checks it separates.
    vectors=[]
    for j in bases:
        e=list(mons[j]);e[0]+=1
        vectors.append(remainder(mat,rows,ids[tuple(e)],prime)[bases])
    M=np.array(vectors);unit=np.zeros(120,dtype=np.int64);unit[list(bases).index(ids[(0,0,0,0)])]=1
    powers=[unit]
    for i in range(120):powers.append((powers[-1]@M)%prime)
    krylov=np.array(powers[:120],dtype=np.int32)
    # Solve for x^120 and for all four original unknowns in the power basis.
    units=[remainder(mat,rows,ids[tuple(int(k==j) for k in range(4))],prime)[bases] for j in range(4)]
    rhs=np.array([powers[120],*units],dtype=np.int32).T
    system=np.column_stack([krylov.T,rhs])
    piv=row_echelon(system,prime)
    if any(piv[:120]<0):return None
    answers=np.zeros((120,5),dtype=np.int64)
    for i in range(119,-1,-1):
        row=system[piv[i]]
        answers[i]=(row[120:]-row[i+1:120]@answers[i+1:])%prime
    assert np.array_equal((krylov.T@answers)%prime,rhs)
    t=sp.Symbol("t")
    q=sp.Poly.from_list([1]+[int(-v)%prime for v in reversed(answers[:,0])],t,modulus=prime)
    if q.gcd(q.diff()).degree()>0:return None
    # Directly substitute the recovered four univariate coordinate polynomials
    # into the four original trace equations modulo q.
    xs=[np.array(answers[:,j],dtype=np.int64) for j in range(1,5)]
    assert xs[0][1]==1 and sum(xs[0])==1
    relation=np.array(answers[:,0],dtype=np.int64)
    def times(u,v):
        vec=np.convolve(u,v)%prime
        for k in range(len(vec)-1,119,-1):
            if vec[k]:vec[k-120:k]=(vec[k-120:k]+vec[k]*relation)%prime
        return vec[:120]
    one=np.zeros(120,dtype=np.int64);one[0]=1
    values={(0,0,0,0):one}
    for d in range(1,6):
        for m in exponents(d):
            j=next(k for k in range(4) if m[k])
            lower=list(m);lower[j]-=1
            values[m]=times(values[tuple(lower)],xs[j])
    for pol in eq:
        assert not np.any(sum(v*values[m] for m,v in pol.items())%prime)
    # The substitution gives 120 distinct geometric solutions; the degree bound
    # for the projective equations shows these exhaust the fiber.
    factors=q.factor_list()[1]
    return sorted(f.degree() for f,e in factors)


if __name__ == "__main__":
    cases = [
        (23,12,24, [5,6,6,15,88], [3,4]),
        (42,27,4, [1,19,21,79], [1,1,5]),
        (22,5,9, [1,1,20,26,35,37], [2,5]),
    ]
    x = sp.Symbol("x")
    for a,b,c,expected,expected_septic in cases:
        actual = build(47,a,b,c)
        assert actual == expected
        septic = sp.Poly(x**7+a*x**3+b*x**2+c*x+1,x,modulus=47)
        assert septic.gcd(septic.diff()).degree() == 0
        original = sorted(q.degree() for q,e in septic.factor_list()[1])
        assert original == expected_septic
        print((a,b,c), "quintics", actual, "septic", original,
              "sign bits", ((120-len(actual))%2,(7-len(original))%2), flush=True)
