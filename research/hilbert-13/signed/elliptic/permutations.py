"""Finite-field Frobenius checks for fibers of the elliptic spin-line construction."""
import random
from elliptic import octic, moving_planes, fiber, interpolate

def splitting_character(roots):
    # Replace constant 1 in the published radicand by the homogeneous constant e.
    p=octic.p
    a,b,c=[-sum(pow(x,k,p) for x in roots)*pow(k,-1,p)%p for k in (4,5,6)]
    e=-1
    for x in roots:e=e*x%p
    if not a:return None
    d=(768*a**5+7840*a*a*b*e+4032*a*a*c*c-12600*a*b*b*c+4375*b**4)*pow(1792*a**4,-1,p)%p
    if not d:return None
    return int(pow(d,(p-1)//2,p)!=1)

def splits(roots):
    planes=moving_planes(roots)
    vals=[fiber(k,roots,planes) for k in range(13)]
    I,J,F=[interpolate([v[idx] for v in vals[:n+1]]) for idx,n in enumerate((8,12,4))]
    D=4*I**3-J**2
    out=[]
    for form,d in [(F,4),(I,8),(J,12),(D,24)]:
        if form.degree()!=d or form.gcd(form.diff()).degree()!=0: return None
        out.append(tuple(sorted(poly.degree() for poly,exp in form.factor_list()[1])))
    return out

def rank_f2(rows):
    span={0}
    for r in rows:span|={x^r for x in span}
    return (len(span)).bit_length()-1

if __name__=='__main__':
    rng=random.Random(33772)
    found=set(); pars=[]; basepar=None
    for k in range(500):
        x=octic.get_x(rng); all_factors=splits(x)
        square=splitting_character(x)
        if all_factors is None or square is None: continue
        new=[]
        for sig, n in zip(all_factors,(4,8,12,24)):
            if sig==(n,):new.append((n,'cycle'))
            if sig==(1,n-1):new.append((n,'fixed+long'))
            if sig.count(2)==1 and sum(j%2==0 for j in sig)==1:new.append((n,'transposition-power'))
        par=sum((((sum(s)-len(s))%2)<<i) for i,s in enumerate(all_factors))+(square<<4)
        if basepar is None:basepar=par;new.append('parity base')
        test=par^basepar
        if rank_f2(pars+[test])>len(pars):pars.append(test);new.append(('parity',len(pars)))
        if set(new)-found:
            print('x', x,'types',all_factors,'d nonsquare',square,'new',tuple(v for v in new if v not in found),flush=True)
            found.update(new)
        if len(found)==18: break
    assert len(found)==18,(found,pars)
