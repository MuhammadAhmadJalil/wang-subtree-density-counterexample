# On Wang's Conjecture 20 on Maximal Local Subtree Density

A 17-vertex branching-tree counterexample to the universal interpretation of Conjecture 20, together with a proof of the existential interpretation.

## Source

Ruoyu Wang, *Extrema of Local Mean and Local Density in a Tree*, The Electronic Journal of Combinatorics **33**(1) (2026), #P1.60, Conjecture 20, p. 19. Published 27 March 2026.

- DOI: [10.37236/13813](https://doi.org/10.37236/13813)
- [Journal article](https://www.combinatorics.org/ojs/index.php/eljc/article/view/v33i1p60)
- [Published PDF](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v33i1p60/pdf/)

## Counterexample

Let T consist of the path 1–2–...–11 with three additional leaves attached to vertex 1 and three attached to vertex 11.

```text
12 13 14                       15 16 17
  \ | /                         \ | /
    1--2--3--4--5--6--7--8--9--10--11
                  ^
            middle vertex
```

For a nonempty proper subtree S of T, let μ_T(S) be the mean order of the subtrees containing S. Its local density is

$$D_T(S)=\frac{\mu_T(S)-|S|}{|T|-|S|}.$$

The maximum local density is exactly **31/52**. There are exactly three maximizing subtrees:

| Subtree (vertex set) | Order | Local density | Contains a leaf of T? |
|---|---:|---:|---|
| {6} | 1 | 31/52 | No |
| {1,2,3,4,5,6,12,13,14} | 9 | 31/52 | Yes |
| {6,7,8,9,10,11,15,16,17} | 9 | 31/52 | Yes |

The middle vertex therefore contradicts the claim that every maximizing subtree contains a leaf of T. The example is not a path and lies beyond the paper's reported computational search through order 15. It is not claimed to be a smallest counterexample.

## General theorem

For every finite tree T of order at least two, at least one nonempty proper subtree maximizing local density contains a leaf of T. In fact, a maximizing subtree can always be chosen as one component of an edge deletion.

The proof expresses local density as a size-weighted average of densities associated with the components outside the chosen subtree. See [PROOF.md](PROOF.md) for the complete argument and an analytical verification of all three maximizers.

## Reproduce the result

Requires Python 3.10 or later. No third-party packages are needed.

```bash
python verify.py
```

The script checks every nonempty proper connected vertex subset (274 in total), uses exact rational arithmetic, and independently checks all directed edge cuts. Expected output is in [results.txt](results.txt); the labeled tree is in [tree.json](tree.json).

## Scope and interpretation

Conjecture 20 is ambiguous about whether all maximizers or at least one maximizer must contain a leaf. The universal statement fails even for paths, as follows from Example 18 of the source paper. The branching example addresses the more substantive non-path setting, while the theorem proves the existential statement in full. This repository does not assert publication priority or that either observation is previously unknown.

## License

[MIT](LICENSE).
