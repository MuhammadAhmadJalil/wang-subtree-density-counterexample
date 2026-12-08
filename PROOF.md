# Proof and exact calculations

## 1. Setting and statement

Wang's Conjecture 20 (Electronic Journal of Combinatorics 33(1), 2026, #P1.60, p. 19; [DOI](https://doi.org/10.37236/13813)) reads:

> Let T be a finite tree. Then the subtree(s) that attains maximal local density contains at least one leaf of T.

We use nonempty proper subtrees throughout, as in the definition of local density, and assume the ambient tree has at least two vertices. In a tree, a connected vertex set determines a unique subtree. Write μ_T(S) for the average order of all subtrees containing S, including S and T themselves. Set

$$D_T(S)=\frac{\mu_T(S)-|S|}{|T|-|S|}.$$

We prove the existential interpretation and give a non-path counterexample to the universal interpretation. The paper's Example 18 already implies that paths of order at least three contradict the universal interpretation.

## 2. Branch decomposition and existential theorem

**Lemma.** Let S be a nonempty proper subtree of T. Let C_1,...,C_r be the components of T minus the vertices of S. For each i let S_i be the subtree induced by the complement of C_i. Then

$$D_T(S)=\frac{\sum_{i=1}^r |C_i|D_T(S_i)}{\sum_{i=1}^r |C_i|}.$$

**Proof.** Each C_i has exactly one edge to S, since T is connected and acyclic. Denote the endpoint of this edge in C_i by u_i. Every subtree containing S is obtained uniquely by making, independently in each C_i, one of the following choices: the empty set, or a connected vertex set containing u_i. Conversely every such tuple of choices gives a subtree containing S.

Let A_i be the number of these choices (including the empty choice) and B_i the sum of their cardinalities. A uniformly chosen subtree containing S corresponds to a uniformly chosen tuple from a Cartesian product. The expected number of extra vertices from C_i is therefore B_i/A_i. Summing and normalizing gives

$$D_T(S)=\frac{\sum_i B_i/A_i}{\sum_i |C_i|}.$$

The subtree S_i is nonempty, connected and proper: it is the other component of the deletion of the unique edge from C_i to S. Its extensions have exactly the A_i choices described above. Hence

$$D_T(S_i)=\frac{B_i}{A_i|C_i|},$$

which gives the identity. ∎

**Theorem.** The maximum local density over all nonempty proper subtrees equals the maximum density over the two components of each single-edge deletion, taken over all edges of T. In particular a maximizing subtree containing a leaf of T always exists.

**Proof.** Every edge-deletion component is itself an eligible subtree, so its density cannot exceed the global maximum. Conversely the lemma expresses every eligible subtree's density as a weighted average of edge-deletion component densities, and therefore bounds it by their maximum. The two maxima are equal.

Each component of an edge deletion contains a leaf of the original tree: choose a vertex at maximum distance from the endpoint of the deleted edge on that side. If the component is a singleton then that endpoint itself has degree one in T. Otherwise the farthest vertex is not the endpoint and has degree one in T. Taking any maximizing edge-deletion component proves the existential assertion. ∎

The lemma also gives an equality criterion: a subtree is globally maximizing if and only if all of its outside components have associated edge-cut densities equal to the global maximum, because every weight in the average is strictly positive.

## 3. A 17-vertex branching counterexample

Let T have vertex set {1,...,17} and edges

- (i,i+1) for i=1,...,10;
- (1,12), (1,13), (1,14);
- (11,15), (11,16), (11,17).

It is a tree with six leaves, two vertices of degree four and nine vertices of degree two. Its middle vertex 6 is not a leaf.

### 3.1. The density at the middle vertex

Deleting vertex 6 leaves two identical rooted components of eight vertices each (rooted at vertices 5 and 7). In either component the choices for extension are the empty set, a path prefix of length 1, 2, 3 or 4, or the full five-vertex path prefix with any subset of its three leaves.

There are 1+4+8=13 choices. The sum of their cardinalities is

$$0+(1+2+3+4)+8\cdot5+3\cdot4=62.$$

The last term counts each of the three leaves in four subsets. The two sides can be chosen independently, so there are 13²=169 subtrees containing vertex 6. The total number of extra vertices across them is 2·13·62=1612. Consequently

$$D_T(\{6\})=\frac{1612}{169\cdot16}=\frac{31}{52}.$$

### 3.2. Global upper bound by directed edge cuts

By Section 2 it suffices to inspect all edge cuts, considering each component in turn as the outside component C. The associated density is the sum of sizes of all rooted connected choices in C, including the empty set, divided by their number and by |C|.

**Path edge cuts.** Every outside component formed by deleting a path edge consists of k consecutive path vertices including an endpoint and its three leaves, for some integer k from 1 to 10. The root is the path vertex adjacent to the removed edge. There are k+8 choices: the empty set, prefixes of lengths 1,...,k−1, and eight full prefixes with leaf subsets. Their total cardinality is k(k−1)/2+8k+12. The density is therefore

$$f(k)=\frac{k(k-1)/2+8k+12}{(k+3)(k+8)}.$$

For integer k from 1 to 10,

$$\frac{31}{52}-f(k)=\frac{(k-5)(5k-24)}{52(k+3)(k+8)}\geq0,$$

with equality only at k=5. Indeed the two factors have the same sign for k≤4 and k≥6, and the first vanishes at 5.

| k | f(k) |
|---:|---:|
| 1 | 5/9 |
| 2 | 29/50 |
| 3 | 13/22 |
| 4 | 25/42 |
| 5 | 31/52 |
| 6 | 25/42 |
| 7 | 89/150 |
| 8 | 13/22 |
| 9 | 10/17 |
| 10 | 137/234 |

**Leaf edge cuts.** If the outside component is a singleton leaf, its density is 1/2. If it is the remaining 16-vertex tree, its root is the path endpoint with two remaining leaves. The long branch beyond this root is the k=10 component above, with 18 optional choices of total size 137. A nonempty rooted choice contains the root, any subset of its two adjacent leaves, and any choice in the long branch. Including the empty choice gives 1+4·18=73 choices. Their total size is 72+72+4·137=692. Thus this cut has associated density

$$\frac{692}{16\cdot73}=\frac{173}{292}<\frac{31}{52}.$$

The cases exhaust all directed edge cuts. Only the two eight-vertex outside components rooted at 5 and 7 have associated density 31/52. The branch decomposition proves the global upper bound 31/52, attained at {6} as calculated above.

### 3.3. All maximizing subtrees

By the equality criterion in Section 2, the outside components of any maximizing subtree must be drawn from those two eight-vertex components. At least one outside component must be present, because the subtree is proper. Both components are disjoint. There are exactly three possibilities: exclude the left component only, exclude the right component only, or exclude both. Their complements are respectively

- {6,7,8,9,10,11,15,16,17};
- {1,2,3,4,5,6,12,13,14};
- {6}.

All three complements are nonempty and connected; all attain density 31/52. The last contains no leaf of T. This proves the claimed branching-tree counterexample and the complete list of maximizers. ∎

## 4. Computational cross-check

`verify.py` enumerates every nonempty vertex subset, tests connectivity, then calculates densities from all containing subtrees using exact rational arithmetic. It also computes each directed cut density independently by a rooted-tree recurrence. It asserts the global maximum, all three maximizing sets, the count of 274 proper subtrees, and the middle vertex's extension statistics. No computational result is required for the proof above.

## Reference

Ruoyu Wang, *Extrema of Local Mean and Local Density in a Tree*, The Electronic Journal of Combinatorics 33(1) (2026), #P1.60, DOI: [10.37236/13813](https://doi.org/10.37236/13813).
