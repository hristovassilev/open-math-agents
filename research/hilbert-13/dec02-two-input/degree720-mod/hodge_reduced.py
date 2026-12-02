"""Linear Hodge constraints in the 27 alternating coefficients independent of h_0."""
from test720 import frames, models, weights, kernel, p, sp, np, t, px, x, change_matrix
from itertools import combinations
from math import comb

def test(data):
    frame,F,N,hs=frames(*data,return_functions=True)
    I=list(combinations(range(6),3))
    cols=[(i,d) for i,r in enumerate(I) for d in range(1+(sum(weights[k+1] for k in r)-12)//7)]
    assert len(cols)==27
    fourier=sp.Matrix([[pow(105,(5*w*j)%7,p) for w in weights] for j in range(7)])
    front=int(fourier.det())*pow(7,-1,p)%p
    rows={+1:[], -1:[]}
    for z in range(8):
        ff=px(F.subs(t,z));den=int(N.eval(z))%p
        assert den and ff.gcd(ff.diff()).degree()==0
        vals=[px(h.subs(t,z)*pow(den,-1,p))%ff for h in hs[1:]]
        trs=np.array([sum(int((px(x**(j+k))%ff).nth(k)) for k in range(7))%p for j in range(13)])
        h=np.array([[int(a.nth(k))%p for k in range(7)] for a in vals],dtype=np.int64)
        h[:,0]-=(h@trs[:7])%p*pow(7,-1,p)%p
        G=h@np.array([[trs[i+j] for j in range(7)] for i in range(7)],dtype=np.int64)@h.T%p
        g=np.array(sp.Matrix(G.tolist()).inv_mod(p).tolist(),dtype=np.int64)
        def minor(r,s):
            a,b,c=r;d,e,f=s
            return (g[a,d]*(g[b,e]*g[c,f]-g[b,f]*g[c,e])-g[a,e]*(g[b,d]*g[c,f]-g[b,f]*g[c,d])+g[a,f]*(g[b,d]*g[c,e]-g[b,e]*g[c,d]))%p
        detT=front*(z-data[-1])**2
        for c in data[-2]:detT*=z-c
        detT%=p
        assert 7*detT**2%p==int(sp.Matrix(G.tolist()).det())%p
        star=[]
        for r in I:
            c=tuple(j for j in range(6) if j not in r)
            sg=(-1)**sum(i>j for i,j in combinations(c+r,2))
            star.append([sg*minor(c,s)%p for s in I])
        star=np.array(star)
        for sign in [1,-1]:
            matrix=(detT*star-sign*12*np.eye(20,dtype=np.int64))%p
            rows[sign].extend(np.array([matrix[:,i]*pow(z,d,p)%p for i,d in cols]).T)
        print('t=',z,'remaining coefficients, + / - Hodge orientation:',
              [len(kernel(np.array(rows[sign]))) for sign in [1,-1]])
    inds=list(combinations(range(7),3))
    colmap=[(inds.index(tuple(h+1 for h in I[i])),d) for i,d in cols]
    br=[]
    for (c,e,v,base),m in zip(frame,[1,1,1,3]):
        mat=change_matrix(inds,base,'ext')
        new=[]
        for j,ii in enumerate(inds):
            for h in range(max(0,(sum(v[k] for k in ii)-m+e-1)//e)):
                new.append([mat[j,i]*comb(d,h)*pow(c,d-h,p)%p if d>=h else 0 for i,d in colmap])
        br.append(np.array(new))
    for sign in [1,-1]:
        basis=kernel(np.array(rows[sign]));mats=[m@basis.T%p for m in br]
        print(sign,'dimension',len(basis),'single-branch codimensions',[len(basis)-len(kernel(m)) for m in mats])
        print('after successive branches',[len(kernel(np.vstack(mats[:i]))) for i in range(1,5)])

for label,*data in models:
    print(label);test(data)
