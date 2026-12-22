"""Small-seed enumeration for PC-90413. Python 3.10+."""
from itertools import combinations, product
from solve import table


def seed_size(d):
    bound = 144*d*d*(d-1).bit_length()
    r = 1
    while r < d and r**3 < bound:
        r += 1
    return min(d, 1+2*r)


def completions(a, b, size=None):
    """Normalized maps. Undersized experimental seeds may miss maps."""
    A, B = table(a), table(b)
    d, q = len(A), len(B)
    k = q-d
    if k < 0:
        return
    if size is None:
        size = seed_size(d)
    if not 1 <= size <= d:
        raise ValueError("Invalid seed size")

    def add(x, y):
        return A[x//q][y//q]*q+B[x%q][y%q]

    def sums(S):
        return {add(x, y) for i, x in enumerate(S) for y in S[i:]}

    def legal(S):
        return len(sums(S)) == len(S)*(len(S)+1)//2

    def lists(S):
        P = sums(S)
        used = {x//q for x in S}
        return [[z for z in range(i*q, (i+1)*q)
                 if add(z,z) not in P and all(add(z,x) not in P for x in S)]
                for i in range(d) if i not in used]

    def small(L):
        return all(L) and sum(len(row)-1 for row in L) <= 4*k

    for I in combinations(range(1, d), size-1):
        for values in product(range(q), repeat=size-1):
            S = (0,) + tuple(i*q+y for i,y in zip(I,values))
            if not legal(S):
                continue
            L = lists(S)
            if not small(L):
                continue
            for extra in product(*L):
                F = tuple(sorted(S+extra))
                if not legal(F):
                    continue
                first = next(J for J in combinations(range(1,d),size-1)
                             if small(lists((0,)+tuple(F[i] for i in J))))
                if I == first:
                    yield tuple(x%q for x in F)
