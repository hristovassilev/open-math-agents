from itertools import combinations_with_replacement
from fractions import Fraction as Q
from math import gcd
from collections import defaultdict

def poss(q):
    area0=4+1-Q(1,q)
    out=defaultdict(list)
    for m in range(4,1+int(42*area0)):
        if gcd(m,q)!=1:continue
        options=[(2,2),(3,2),(3,4),(4,4),(5,4),(6,4),(7,6)]
        for k in range(2,7):
            for tup in combinations_with_replacement([ei for ei in options if m%ei[0]==0],k):
                delta=-2+(1-Q(1,q))+sum(1-Q(1,e) for e,i in tup)
                if not (0<delta<=area0/m):continue
                gz=(4+sum(i for _,i in tup)-12)//2
                if gz<0:continue
                free=2*m+4-(m-m//q-1)-sum(m-m//e for e,i in tup)
                if free+k-2<2:continue
                if 17>m*gz+m-1:continue
                out[tup].append((m,gz))
    return out

for q in (5,6):
 print('q',q)
 for s,d in poss(q).items():print(s,d)
