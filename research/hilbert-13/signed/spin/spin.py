from fractions import Fraction as Q
from math import factorial,prod,comb
from collections import Counter
from itertools import product
import sympy as s
def partitions(n,k=1):
    if n==0:yield ();return
    for i in range(k,n+1):
        for t in partitions(n-i,i):yield (i,)+t
D=38;ord=840
prime=s.nextprime(1000000)
while (prime-1)%ord:prime=s.nextprime(prime)
root=pow(int(s.primitive_root(prime)),(prime-1)//ord,prime)
nums=[0]*(D+1)
for cycles in partitions(7):
    if (7-len(cycles))%2:continue
    typ=Counter(cycles)
    N=factorial(7)//prod(k**v*factorial(v) for k,v in typ.items())
    eigs=Counter(Q(j,k) for k in cycles for j in range(k))
    eigs[Q(0)]-=1
    angles=list(v for v,n in eigs.items() if 0<v<Q(1,2) for j in range(n))+[Q(0)]*(eigs[0]//2)+[Q(1,2)]*(eigs[Q(1,2)]//2)
    assert len(angles)==3
    for parity in (0,1):
        sigs=[sigs for sigs in product([1,-1],repeat=3) if sigs.count(-1)%2==parity]
        ls=[sum(v*sig for v,sig in zip(angles,sigmas))/2 for sigmas in sigs]
        roots=[pow(root,int(angle*ord)%ord,prime) for angle in ls]
        tr=[1]+[0]*D
        for j in roots:
            for k in range(1,D+1):tr[k]=(tr[k]+j*tr[k-1])%prime
        for k in range(0,D+1,2):nums[k]+=N*tr[k]
out=[x*pow(2*2520,-1,prime)%prime for x in nums]
assert comb(3+D,3)<prime
print(prime,[(i,j) for i,j in enumerate(out) if j])
