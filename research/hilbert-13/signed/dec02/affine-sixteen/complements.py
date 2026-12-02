"""Certify that every complement in the affine group fixes a point.

A complement is a section of projection onto the prescribed alternating group.
Translations conjugate generators. A three-cycle acts with no fixed nonzero
vector, so its affine lift can first be translated to the linear three-cycle.
Only 16 possible translations remain for the lift of the seven-cycle.
"""
from affine import pos,V,image
from collections import deque
from itertools import product

def compose(g,h):return tuple(g[j] for j in h)
def action(g):
    return (0,)+tuple(1+pos.index(image(P,g)) for P in pos)
s=action((1,2,3,4,5,6,0)); t=action((1,2,0,3,4,5,6))
assert [i for i in range(16) if t[i]==i]==[0]
identity=tuple(range(16))
def closure_size(a,b):
    seen={identity}; q=deque([identity])
    while q:
        z=q.popleft()
        for g in (a,b):
            h=compose(g,z)
            if h not in seen:
                seen.add(h); q.append(h)
    return len(seen)
assert closure_size(s,t)==2520
def translate(g,v):
    return tuple(V.index(V[i]^v) for i in g)
def short_relation(a,b,limit):
    # Any word trivial in the given linear group must lift to the identity
    # under a section. A repeated group element supplies such a relation.
    seen={identity:(identity,'')}; q=deque([identity])
    while q:
        h=q.popleft()
        lift,w=seen[h]
        if len(w)>=limit:continue
        for c,g,G in [('s',s,a),('t',t,b)]:
            l=compose(g,h); L=compose(G,lift)
            if l in seen:
                old,word=seen[l]
                if old!=L: return w+c,word
            else: seen[l]=(L,w+c);q.append(l)
    return None
def evaluate(word,a,b):
    z=identity
    for c in word:z=compose(a if c=='s' else b,z)
    return z
relations=[]
for v in V[1:]:
    a=translate(s,v)
    u,w=short_relation(a,t,20)
    assert evaluate(u,s,t)==evaluate(w,s,t) and evaluate(u,a,t)!=evaluate(w,a,t)
    relations.append((u,w))
print('linear generators on indices 0..15:',s,t)
print('failed normalized lift relations:',sorted(set(relations)))
print('compatible normalized generator translations: 0 out of the 15 nonzero translations')
