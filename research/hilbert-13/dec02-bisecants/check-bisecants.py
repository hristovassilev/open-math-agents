"""Direct degree-84 elimination for bisecants on the quadric of directions."""
from importlib import import_module
import json
from pathlib import Path

t = import_module("check-focal-pencil")
h = import_module("check-flex-plane")
p = t.p
here = Path(__file__).parent


def remainders(rows,v):
    _,A,B,C = h.moment(rows,v,3)[::-1]
    D,E,F,G,H = h.moment(rows,v,4)[::-1]
    r = D*(2*A*B*C-B**3)+E*A*(B*B-A*C)-F*A*A*B+G*A**3
    z = D*(A*C*C-B*B*C)+E*A*B*C-F*A*A*C+H*A**3
    return r%p,z%p,A,B,C


def at(rows,s):
    x,b0,b1,c0,c1=rows
    b=[(a+s*d)%p for a,d in zip(b0,b1)]
    c=[(a+s*d)%p for a,d in zip(c0,c1)]
    frame=list(zip(x,b,c))
    assert all(sum(row[i] for row in frame)%p==0 for i in range(3))
    assert all(sum(row[i]*row[j] for row in frame)%p==0
               for i in range(3) for j in range(i,3))
    vals=[remainders(frame,v) for v in range(9)]
    r=t.interp([w[0] for w in vals[:7]])
    z=t.interp([w[1] for w in vals[:8]])
    A=t.interp([w[2] for w in vals[:2]])
    B=t.interp([w[3] for w in vals[:3]])
    C=t.interp([w[4] for w in vals[:4]])
    for i,g in enumerate((r,z,A,B,C)):
        assert sum(c*8**k for k,c in enumerate(g))%p==vals[8][i]
    delta=t.interp([(w[3]**2-4*w[2]*w[4])%p for w in vals[:5]])
    return h.resultant(r,z),h.resultant(A,B),h.resultant(A,C),h.resultant(r,delta)


def test(rows):
    x,b0,b1,c0,c1=rows
    v=import_module("verify")
    orientation=v.check_flag(rows)
    vals=[at(rows,s) for s in range(88)]
    R,F,L,D=[t.pol(t.interp([v[i] for v in vals[:n+1]]))
           for i,n in enumerate((84,4,6,48))]
    for i,g in enumerate((R,F,L,D)):
        assert all(int(g.eval(j))%p==vals[j][i] for j in (85,86,87))
    assert R.degree()==84 and F.degree()==4
    assert F.gcd(F.diff()).degree()==0 and F.gcd(L).degree()==0
    Q=R.exquo(F**3)
    assert Q.degree()==72 and Q.gcd(F).degree()==0 and Q.gcd(Q.diff()).degree()==0
    return (orientation, tuple(sorted(f.degree() for f,m in Q.factor_list()[1])),
            D.gcd(Q).degree())


def main():
    base=json.loads((here/'focal-witnesses.json').read_text())
    extra=json.loads((here/'secant-extra.json').read_text())
    rows=[a for a,b in base]+[extra[0]]
    expectations=[(1,1,70),(2,33,37),(1,1,5,9,56),(1,1,3,16,20,31),tuple(extra[1])]
    subset_sizes=set(range(73))
    signs=set()
    orientations=set()
    endpoints_separate=False
    for frame,expected in zip(rows,expectations):
        orientation,cycles,exception_degree=test(frame)
        endpoints_separate |= (exception_degree==0)
        assert cycles==expected
        s={0}
        for d in cycles:
            s |= {a+d for a in s}
        subset_sizes &= s
        signs.add((72-len(cycles))%2)
        orientations.add(orientation)
        print('input',frame[0],'degree and multiplicities 84 = 3*4 + 72',
              'residual cycles',cycles,'endpoint-double-test gcd degree',exception_degree)
    x,b0,b1,c0,c1=rows[0]
    for s,v,chi in ((163,8,p-1),(232,305,1)):
        frame=list(zip(x,[(a+s*b)%p for a,b in zip(b0,b1)],
                       [(a+s*b)%p for a,b in zip(c0,c1)]))
        r,z,A,B,C=remainders(frame,v)
        assert not r and not z and A and pow((B*B-4*A*C)%p,(p-1)//2,p)==chi
        print('rational bisecant',s,v,'residual quadratic',A,B,C,'quadratic character',chi)
    assert subset_sizes=={0,72} and signs=={0,1} and len(orientations)==1
    assert endpoints_separate
    print('common subset sizes',sorted(subset_sizes),'signs',sorted(signs),
          'contains prime 37 via second row')


if __name__=='__main__':
    main()
