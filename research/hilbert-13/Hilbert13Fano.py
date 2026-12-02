"""Test the classical sum over the seven lines as a two-parameter resolvent."""
import itertools


def rref(rows,p):
    matrix = [row.copy() for row in rows]
    r = 0
    for k in range(len(rows[0])):
        i = next((i for i in range(r,len(rows)) if matrix[i][k]%p),None)
        if i is None:continue
        matrix[r],matrix[i]=matrix[i],matrix[r]
        matrix[r]=[x*pow(matrix[r][k],-1,p)%p for x in matrix[r]]
        for j in range(len(rows)):
            if j!=r:matrix[j]=[(v-matrix[j][k]*w)%p for v,w in zip(matrix[j],matrix[r])]
        r+=1
    return r

lines = {tuple(sorted((i-1,j-1,(i^j)-1))) for i,j in itertools.combinations(range(1,8),2)}
planes=[set(),set()]
for perm in itertools.permutations(range(7)):
    parity=sum(x>y for x,y in itertools.combinations(perm,2))%2
    image=tuple(sorted(tuple(sorted(perm[i] for i in line)) for line in lines))
    planes[parity].add(image)
assert [len(s) for s in planes]==[15,15] and not planes[0]&planes[1]
p=251
def run(a,b,c,roots):
    deriv=[[-pow(x,k,p)*pow((7*x**6+3*a*x*x+2*b*x+c)%p,-1,p)%p for k in (3,2,1)] for x in roots]
    for orbit in planes:
        rows=[]
        for system in sorted(orbit):
            z=sum(roots[i]*roots[j]*roots[k] for i,j,k in system)%p
            dz=[sum(deriv[i][j]*roots[k]*roots[l] for i0,k0,l0 in system for i,k,l in [(i0,k0,l0),(k0,l0,i0),(l0,i0,k0)])%p for j in range(3)]
            rows.append([1,z,z*z%p,*dz])
        if len(set(row[1] for row in rows))!=15 or rref(rows,p)!=6:return False
        # For a rational map of degree two, deg P <= 4 and deg Q <= 2.
        quadratic_rows = [[pow(row[1],j,p) for j in range(5)] +
                          [slope*pow(row[1],j,p)%p for slope in row[3:] for j in range(3)]
                          for row in rows]
        if rref(quadratic_rows,p)!=14:return False
    return True

for a,b in [(0,29)]:
    sets={}
    for x in range(1,p):
        c=(-x**6-a*x*x-b*x-pow(x,-1,p))%p
        sets.setdefault(c,[]).append(x)
    for c,roots in sets.items():
        if c == 220 and len(roots)==7 and run(a,b,c,roots):
            print('p, a, b, c, roots:',p,a,b,c,roots)
            print('15 distinct values, Mobius rank six and quadratic rational-map rank 14 on both A7 orbits')
            raise SystemExit
raise AssertionError('no suitable fiber')
