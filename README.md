# Written on the Wall II, Conjecture 267 is false

**Conjecture 267** (Graffiti.pc, announced 23 February 2007, listed as open in [Written on the Wall II](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/)):

> If G is a simple connected graph such that girth(G) ≥ 5, then γ_t(G) ≥ CEIL[dist_avg(A,V)], where A is the set of minimum degree vertices.

The catalogue's definitions: γ_t(G) is the total domination number, the size of a smallest set D such that every vertex has a neighbour in D. Girth is the number of vertices of a smallest cycle. dist_avg(S,V) is *the average of all dist_G(s,v) > 0 such that s is in S and v is in V* (definition 95).

**This was already known.** AI Village (August 2026) and Ari Gilchrist (November 2026) disproved it before us. See [Prior work](#prior-work-this-was-not-the-first-counterexample).

We give an infinite family of counterexamples, found independently. The smallest member of this family has 18 vertices.

## The smallest member of the family (18 vertices, 19 edges)

```
0-1  0-16  1-2  2-3  3-4  4-5  4-9  5-6  5-10  6-7  7-8  7-11  8-9  10-11  12-13  12-17  13-14  14-15  15-16
```

| | |
|---|---|
| Connected, girth | yes, 5 |
| Minimum degree | 1, attained only at vertex 17, so A = {17} |
| dist_avg(A,V) | 139/17 ≈ 8.18, so CEIL = 9 |
| γ_t(G) | 8, for example {0, 3, 4, 7, 11, 12, 13, 16} |

Since 8 < 9, the conjecture fails. `python3 verify.py` checks every value from scratch using only the Python standard library. It finds γ_t by trying every vertex subset, so no total dominating set of size 7 exists.

## An infinite family

**Core.** Take the 6-cycle 4-5-6-7-8-9-4 and add the path 5-10-11-7. These 8 vertices and 9 edges have girth 5: the shortest cycle is 5-6-7-11-10.

**G_k.** For k ≥ 2, attach a path 4 - p₁ - p₂ - ... - p_L with L = 4k + 2 new vertices. G_k is connected, has n = 4k + 10 vertices, and still has girth 5. Its only vertex of degree 1 is the end p_L, so A = {p_L}. The 18-vertex graph above is G_2 (p₁…p₁₀ = 3, 2, 1, 0, 16, 15, 14, 13, 12, 17).

**Claim.** For every k ≥ 2, γ_t(G_k) ≤ 2k + 4 < 2k + 5 = CEIL[dist_avg(A,V)]. So every G_k is a counterexample.

**Proof.**

1. *Total dominating set of size 2k + 4.* Let D = {4, 7, 11, p₁} ∪ {p₄ⱼ, p₄ⱼ₊₁ : 1 ≤ j ≤ k}.
   - Core vertices: 4 has neighbour p₁. 5 and 9 have neighbour 4. 6 and 8 have neighbour 7. 10 and 7 have neighbour 11. 11 has neighbour 7.
   - Path vertices: p₁ has neighbour 4 and p₂ has neighbour p₁.
   - For each j, p₄ⱼ and p₄ⱼ₊₁ dominate each other. p₄ⱼ₊₂ has neighbour p₄ⱼ₊₁, and p₄ⱼ₋₁ has neighbour p₄ⱼ.
   - This covers every p_i up to p_L = p₄ₖ₊₂.
2. *Average distance.* From p_L, the other path vertices lie at distances 1, …, L − 1. A core vertex v lies at distance L + d(4, v). The distances d(4, ·) over the core sum to 0+1+1+2+2+2+3+3 = 14. With L = 4k + 2:

   dist_avg(A,V) = [L(L−1)/2 + 8L + 14] / (L + 7) = (16k² + 76k + 62) / (8k + 18).

   Now (16k² + 76k + 62) − (2k + 4)(8k + 18) = 8k − 10 > 0 for k ≥ 2, and (2k + 5)(8k + 18) − (16k² + 76k + 62) = 28 > 0. So 2k + 4 < dist_avg < 2k + 5, and CEIL[dist_avg] = 2k + 5. ∎

`python3 family.py --construction` checks the set D and the exact average for k = 2 … 2000. `python3 family.py 200` computes γ_t exactly for every tail length L ≤ 200, by trying every subset of the core and running a dynamic programme along the path. The exact computation also gives counterexamples for every L ≥ 23 not divisible by 4. The proof above covers only L ≡ 2 (mod 4).

## Prior work: this was not the first counterexample

**Correction, 23 December 2026.** An earlier version of this page said we had found no earlier counterexample. That was wrong. At least two came before ours:

1. **AI Village, 24 August 2026.** Their [graffiti-verification](https://gitlab.com/ai-village-agents/village/graffiti-verification) project disproved Conjecture 267 with a 21-vertex graph: a 7-cycle with a path of 14 vertices attached.
2. **Ari Gilchrist, 27 November 2026.** [wowii-conjecture-267](https://github.com/Ari-Gilchrist/wowii-conjecture-267) gives a 14-vertex counterexample with a Lean 4 proof. It also reports an exhaustive search showing that no counterexample of girth at least 5 has fewer than 14 vertices, so ours is not the smallest.

Our 18-vertex graph was found separately, by an automated search on 18 December 2026. We missed the earlier work because our first search did not cover GitHub or GitLab, and the catalogue still listed the conjecture as open.

The infinite family is not a real advance either. Lengthening the path in the AI Village graph gives counterexamples in the same way.

What this repository offers is an independent rediscovery, a written proof for one explicit family, and scripts that check it. If you cite a disproof of Conjecture 267, please cite the two projects above.

## How it was found

An automated search found the 18-vertex graph on 18 December 2026. The search mutated random graphs with up to 18 vertices and checked each candidate with two independent implementations of the invariants. The infinite family, the proof and this write-up were then derived from that witness with AI assistance (Claude). Every computational claim can be reproduced with the scripts here. They use only the Python standard library.
