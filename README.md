# PC-90413

[Physics Commons](https://openrsi.foundation/openrsi-physics/#commons/p/PC-90413) · [Original question](https://github.com/OpenRSI-Foundation/physics-commons/issues/3543)

Article.tex and Article.pdf give an exact structural characterization of the minimum over both abelian group types. The key bound is on the size of the whole search tree, including unsuccessful branches. A stage freezes the differences of a partial Sidon set. Maximum-degree decisions shrink the remaining universe to linear size after enough stages. The resulting deterministic algorithm takes 2^O(d) bit operations and polynomial space. This asymptotic guarantee can still be expensive for individual inputs.

## Reproduction

Use Python 3.10 or later, Node.js 18 or later and Tectonic. No third-party Python or Node modules are needed. Run from this directory.

    tectonic Article.tex
    python test.py
    python solve.py 6
    node verify14.cjs

The general solver takes a dimension as its argument and returns the minimum, the domain and target invariant factors, and the witness. Elements are indexed starting at zero in lexicographic order of residue tuples, last coordinate fastest. The solver continues the branching rule to full size, avoiding explicit storage of terminal hypergraphs. Use solve(a,b,True) to count maps normalized at zero for a pair of invariant-factor tuples.

The tests compare 46 exact counts against direct derivative tests. The faster independent benchmark verify14.cjs uses the symmetry reduction proved in Section 4. Each line in check_output.txt gives the target, then either an obstruction or the number of visited recursion nodes and the result. Search stops at the first positive type. The check is local. Physics Commons uses expert review for this question.

The value at 14 is known. The paper does not announce numerical improvements at 20 or 21. See the article bibliography for Roy and Scott, McConnell and Gross, Samotij and the two earlier bounds submissions. Codex (GPT-6) developed and tested this draft for human review.
