"""Verify independent Frobenius signs for both spin chiralities and the square root."""
import random
from permutations import octic, splits, rank_f2, splitting_character

def parity(factors):
    return (sum(factors)-len(factors))%2

if __name__ == '__main__':
    rng=random.Random(33772)
    base=None; independent=[]
    for step in range(300):
        x=octic.get_x(rng)
        y=[x[1],x[0]]+x[2:]
        pos=splits(x); neg=splits(y); d=splitting_character(x)
        if pos is None or neg is None or d is None:continue
        assert pos[0] == neg[0]
        vec=[parity(sig) for sig in pos+neg]+[d]
        sign=sum(s<<k for k,s in enumerate(vec))
        if base is None:
            base=sign
        elif rank_f2(independent+[base^sign])==len(independent):
            continue
        else:
            independent.append(base^sign)
        print(x,'parities +/−/d',''.join(map(str,vec[:4])),''.join(map(str,vec[4:8])),d,'D factors',pos[-1],neg[-1], 'rank',len(independent))
        if len(independent)==8:break
    assert len(independent)==8
