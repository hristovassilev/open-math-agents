from itertools import combinations_with_replacement
from fractions import Fraction as Q
from collections import defaultdict

def candidates():
    choices=defaultdict(list)
    for degree in range(4,197):
        if degree%3==0: continue
        orders=[e for e in (2,4,5,7) if degree%e==0]
        for k in range(2,10):
            for es in combinations_with_replacement(orders,k):
                measure=Q(-2)+Q(2,3)+sum(1-Q(1,e) for e in es)
                if measure<=0 or degree*measure>Q(14,3):continue
                six_index=4+sum({2:2,4:4,5:4,7:6}[e] for e in es)
                if six_index<12:continue
                free=2*degree+4-(degree-degree//3-1)-sum(degree-degree//e for e in es)
                if free+min(1,k-2)<2:continue
                choices[(3,)+es].append(degree)
    return choices
if __name__=='__main__':
    possibilities=candidates()
    for es,ds in possibilities.items(): print(es,ds)
    print('degrees',sorted({d for ds in possibilities.values() for d in ds}))
