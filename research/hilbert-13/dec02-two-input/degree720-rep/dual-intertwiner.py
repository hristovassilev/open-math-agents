"""Find and check a linear duality between the two actual Billi--Wawak data."""
import sympy as s
from sympy.polys.matrices import DomainMatrix
from itertools import combinations
w=s.symbols('w')
reduce=lambda p:s.rem(s.expand(p),w*w+w+1,w)
A=s.Matrix([[1,0,0,0,0,0],[0,-1-w,0,0,0,0],[0,0,1,0,0,0],
            [0,0,0,0,0,1],[-1+w,0,1-w,-w,w,1],[2,0,-1,-1,0,-1]])
B=s.Matrix([[0,1,0,0,0,0],[0,0,1,0,0,0],[0,0,0,1,0,0],[0,0,0,0,1,0],
            [1,0,0,0,0,0],[-1,1,-w,0,w,1]])


def find(k):
    cols=[]
    for i in range(6):
        for j in range(6):
            for e in range(2):
                E=s.zeros(6);E[i,j]=w**e
                matrices=[A*E-w**k*E*A.T,B*E*B.T-E]
                col=[]
                for m in matrices:
                    for y in m:
                        v=reduce(y);col.extend([v.coeff(w,0),v.coeff(w,1)])
                cols.append(s.Matrix(col))
    mat=s.Matrix.hstack(*cols);ns=DomainMatrix.from_Matrix(mat).nullspace().to_Matrix()
    print('k',k,'rational nullity',ns.rows)
    if not ns.rows:return
    vec=ns[0,:]; C=s.Matrix(6,6,lambda i,j:vec[12*i+2*j]+w*vec[12*i+2*j+1])
    det=reduce(C.det(method='domain-ge'));assert det
    assert (A*C-w**k*C*A.T).applyfunc(reduce)==s.zeros(6)
    assert (B*C*B.T-C).applyfunc(reduce)==s.zeros(6)
    print(C,'det',det,flush=True)


if __name__=='__main__':
    for k in range(3):find(k)
