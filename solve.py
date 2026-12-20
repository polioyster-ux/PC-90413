# Exact implementation of the staged decision tree. Python 3.10+
from itertools import product
from math import prod
import sys

def types(n, lo=1):
    if n==1:
        yield ()
    for i in range(max(2,lo),n+1,lo):
        if n%i==0:
            for tail in types(n//i,i):
                yield (i,)+tail

def table(t):
    v=list(product(*(range(m) for m in t)))
    ix={x:i for i,x in enumerate(v)}
    return [[ix[tuple((a+b)%m for a,b,m in zip(x,y,t))] for y in v] for x in v]

def solve(a,b,count=False):
    A,B=table(a),table(b)
    d,q=len(A),len(B)
    if q<d or (d%2==0 and q-sum(B[i][i]==0 for i in range(q))<d):
        return 0,None
    def add(i,j):
        return A[i//q][j//q]*q+B[i%q][j%q]
    neg=[row.index(0) for row in B]
    inv=[row.index(0) for row in A]
    def sub(i,j):
        return add(i,inv[j//q]*q+neg[j%q])
    def extend(S,P,x):
        z={add(x,y) for y in S+(x,)}
        return None if z&P else P|z
    witness=None
    def visit(S,P,V,left=0,D=None):
        nonlocal witness
        if len(S)==d:
            witness=[i%q for i in sorted(S)]
            return 1
        if not left:
            left=min(len(S),d-len(S))
            D={sub(i,j) for i in S for j in S if i!=j}
        total=0
        while V:
            loads={}
            for i in V:
                loads[i//q]=loads.get(i//q,0)+1
            if len(loads)<d-len(S):
                break
            def key(i):
                return (sum(add(i,h) in V for h in D),-loads[i//q],-i)
            x=max(V,key=key)
            V.remove(x)
            R=extend(S,P,x)
            if R is not None:
                T=S+(x,)
                W={y for y in V if y//q!=x//q and extend(T,R,y) is not None}
                total+=visit(T,R,W,left-1,D)
                if total and not count:
                    break
        return total
    V={i for i in range(q,d*q) if extend((0,),{0},i) is not None}
    n=visit((0,),{0},V)
    return n,witness

def minimum(d):
    assert d>=2
    for q in range(d,6*d+1):
        for a,b in product(types(d),types(q)):
            n,w=solve(a,b)
            if n:
                return q,a,b,w
    raise AssertionError

if __name__=='__main__':
    print(minimum(int(sys.argv[1])))

