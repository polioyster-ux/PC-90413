# PC-90413

[Physics Commons](https://openrsi.foundation/openrsi-physics/#commons/p/PC-90413) · [Original question](https://github.com/OpenRSI-Foundation/physics-commons/issues/3543)

**Partial result.** The original full-solution claim is withdrawn. Sections 2 and 3 adapt [Kohayakawa, Lee, Rödl and Samotij](https://www.math.tau.ac.il/~samotij/papers/Sidon.pdf), Lemmas 3.1–3.2 and the proof of Theorem 2.1. The rank-four polynomial organizes disjoint completions. The general single-exponential search follows from the earlier method.

Section 4 proves a separate bound. With target order d+k and 0 <= k <= (d-1)/16, every normalized solution contains a seed leaving at most 4k extra candidates. The deterministic running time is 2^O(d^(2/3) (log d)^(4/3) + k). This is subexponential for k=o(d). Whether the optimum always lies in such a window remains unresolved.

Use near.completions(a,b) with invariant-factor tuples to enumerate normalized maps for a fixed pair. Its default seed size is conservative and equals d in small examples. The optional size override is experimental. Shorter seeds can omit solutions. Tests cover 46 default counts and 38 supplementary checks at size d-1 with q>d.

## Reproduction

Use Python 3.10 or later, Node.js 18 or later and Tectonic. No third-party Python or Node modules are needed. Run from this directory.

    tectonic Article.tex
    python test.py
    python solve.py 6
    node verify14.cjs

The general solver takes a dimension as its argument and returns the minimum, the domain and target invariant factors, and the witness. Elements are indexed starting at zero in lexicographic order of residue tuples, last coordinate fastest. The solver continues the branching rule to full size, avoiding explicit storage of terminal hypergraphs. Use solve(a,b,True) to count maps normalized at zero for a pair of invariant-factor tuples.

The tests compare 46 exact counts against direct derivative tests. The faster independent benchmark verify14.cjs uses the symmetry reduction proved in Section 5. Each line in check_output.txt gives the target, then either an obstruction or the number of visited recursion nodes and the result. Search stops at the first positive type. The check is local. Physics Commons uses expert review for this question.

The value at 14 is known. The paper does not announce numerical improvements at 20 or 21. See the article bibliography for Roy and Scott, McConnell and Gross, Samotij and the two earlier bounds submissions. Codex (GPT-6) developed and tested this draft for human review.
