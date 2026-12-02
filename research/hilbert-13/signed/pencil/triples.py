from itertools import permutations
from collections import Counter
from sympy.combinatorics import Permutation as P,PermutationGroup
n=7
def prod(p,q):return tuple(p[x] for x in q)
def inv(p):return tuple(p.index(i) for i in range(n))
def cycle(p):
    visited=set();lens=[]
    for i in range(n):
        if i in visited:continue
        x=i;k=0
        while x not in visited:
            visited.add(x);k+=1;x=p[x]
        lens.append(k)
    return tuple(sorted(lens))
kinds={2:(1,1,1,2,2),4:(1,2,4),5:(1,1,5),7:(7,)}
g=(1,2,0,4,5,3,6) # (0 1 2)(3 4 5)
for first,second in [(4,4),(5,5),(7,7),(2,7)]:
    counts=Counter()
    for beta in permutations(range(n)):
        if cycle(beta)!=kinds[first] or cycle(inv(prod(g,beta)))!=kinds[second]:continue
        group=PermutationGroup([P(g),P(beta)])
        counts[group.order()]+=1
    print(3,first,second,sorted(counts.items()))
