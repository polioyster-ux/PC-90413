from solve import *
def brute(a,b):
    A,B=table(a),table(b)
    d,q=len(A),len(B)
    neg=[r.index(0) for r in B]
    def good(f):
        return all(len({B[f[A[x][h]]][neg[f[x]]] for x in range(d)})==d for h in range(1,d))
    return sum(good((0,)+tail) for tail in product(range(q),repeat=d-1))
assert list(types(20))==[(2,10),(20,)]
assert len(list(types(16)))==5
cases=0
for d in range(2,7):
    for q in range(d,9):
        for a,b in product(types(d),types(q)):
            n,w=solve(a,b,True)
            assert n==brute(a,b),(a,b,n)
            cases+=1
    print(d,minimum(d))
print(cases,'counts agree')

from near import completions, seed_size
assert seed_size(10**6) < 10**6
trials=0
for d in range(2,7):
    for q in range(d,9):
        for a,b in product(types(d),types(q)):
            target=brute(a,b)
            for size in ({seed_size(d),d-1} if q>d else {seed_size(d)}):
                found=list(completions(a,b,size))
                assert len(found)==len(set(found))==target,(a,b,size,target,len(found))
                trials+=1
print(trials,'seed counts agree')
