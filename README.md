# Erdős Problem #1030 — finite partial (k = 5 interval; exact Paley true-twin packing)

**Outcome claimed: PARTIAL (finite).** This does not solve #1030, gives no
asymptotic progress, improves no Ramsey bound, and claims no prize
(the problem page lists no prize).

## Problem

Let R(k,l) be the classical Ramsey number. Prove there is c > 0 with
lim_{k→∞} R(k+1,k)/R(k,k) > 1 + c. (Erdős–Sós; erdosproblems.com/1030,
open.) The best general results are additive: R(k+1,k) − R(k,k) ≥ 2k−3
(Burr–Erdős–Faudree–Schelp 1989), improved to ≥ 2k−2 for k ≥ 5 by
Xu–Shao–Radziszowski (2011), as reconstructed in the July 2026 working
report below.

## What is proved here

### 1. The k = 5 finite interval beats the generic linear guarantee

Using only named external bounds (not recomputed here):

- 43 ≤ R(5,5) ≤ 46 — lower bound Exoo (1989); upper bound
  Angeltveit–McKay, *R(5,5) ≤ 46*, J. Graph Theory 2026
  (arXiv:2409.15709).
- R(6,5) = R(5,6) ≥ 59 — Exoo's 58-vertex (5,6)-graph, as tabulated in
  Radziszowski, *Small Ramsey Numbers*, Dynamic Survey DS1, revision 18
  (24 April 2026).

Hence, by arithmetic checked in `main.py`/`verify.py`,

    R(6,5) − R(5,5) ≥ 59 − 46 = 13,   R(6,5)/R(5,5) ≥ 59/46 ≈ 1.2826,

whereas the generic guarantee at k = 5 is only 2k−2 = 8. This is a
finite interval consequence of known bounds, **not** a new Ramsey bound
and not evidence about the limit. (December 2026 unrefereed Ramsey-bound
claims exist; none is relied on, and any improvement of the inputs would
only strengthen the inequalities above.)

### 2. Exact true-twin packing optima for the Paley diagonal witnesses

The July 2026 working report (see Provenance) reduces a proportional gap
to a packing problem: for a (k,k)-graph G and S ⊆ V(G) satisfying

    (TP)  |C ∩ S| ≤ k − |C|   for every clique C of G,

duplicating each vertex of S as a true twin gives a (k+1,k)-graph on
|V(G)| + |S| vertices. It also notes the obstruction: if every edge of G
lies in a K_{k−1}, then (TP) forces S independent, so |S| ≤ α(G) ≤ k−1.
It checked this for C5 (k=3, optimum 2) and Paley-17 (k=4, optimum 3).

We compute the next two Paley cases exactly (stdlib Python, `main.py`;
independent check in `verify.py`):

| seed G | k | ω = α | #K_{k−1} | edges | edges in no K_{k−1} | (TP) optimum | blow-up |
|---|---|---|---|---|---|---|---|
| Paley-37 | 5 | 4 | 555 | 333 | 0 | **4** | 41 vertices, ω=5, α=4 |
| Paley-101 | 6 | 5 | 36,360 | 2,525 | 0 | **5** | 106 vertices, ω=6, α=5 |

Proof of optimality: every edge lies in a K_{k−1} (verified exhaustively;
for P101 the 36,360 maximal cliques are all K5s and cover all 2,525
edges), so any feasible S is independent and |S| ≤ α(G) = k−1. The bound
is attained, e.g. S = {14, 28, 34, 36} in P37 and
S = {56, 88, 90, 98, 100} in P101 (independent sets, hence (TP)-feasible).
The blow-up graphs are also checked directly: ω and α by bitset
branch-and-bound maximum clique.

Consequence, stated plainly: the Paley seeds — including Paley-101, the
largest known (6,6)-graph — cannot beat the additive k−1 gain via the
true-twin route. The blow-ups (41 and 106 vertices) do **not** improve
the known witnesses for R(6,5) (58 vertices) or R(7,6) (114 vertices).
This is exact finite obstruction data extending the July report's
C5/Paley-17 checks, nothing more.

## How to check

    bash run.sh

Python 3 standard library only; runs in seconds. `main.py` enumerates
cliques/independent sets by recursion and writes `results.json`.
`verify.py` is an independent implementation: P37 by brute-force subset
enumeration, P101 by Bron–Kerbosch maximal cliques plus the explicit
complement isomorphism x ↦ 2x, blow-up ω/α by bitset maximum clique, and
negative controls (tampered graph; non-independent S) that must be
detected.

## Provenance / touched status (honest)

This problem is **not untouched**. It is a famous open Ramsey problem,
formalised in Lean (statement only) in Formal Conjectures, and the
Erdős Problem a Day site published a working report on it on
27 July 2026 (labelled PARTIAL) containing the 2k−2 reconstruction, the
true-twin packing reduction and obstruction used above, and exact ratios
for k = 2, 3, 4. We claim no priority for any of that; §2 applies its
obstruction to P37/P101, which the report did not compute.

Searches on 25 December 2026 (Erdős Problem a Day submissions, Zenodo,
DataCite, web; OEIS A059442 and A120414 pages/Links) located no reader
submission for #1030 and no December 2026 Zenodo claim about #1030.
That is a dated search result, not a priority proof. OEIS A059442 is the
exact-value Ramsey table (unknown entries blank); A120414 is a
conjectured diagonal formula and is not used.

## References

- T. F. Bloom, Erdős Problem #1030, erdosproblems.com/1030 (open).
- Erdős Problem a Day, working report #1030, 27 July 2026,
  https://www.erdosproblemaday.com/report/1030
- S. A. Burr, P. Erdős, R. J. Faudree, R. H. Schelp, *On the difference
  between consecutive Ramsey numbers*, Utilitas Math. 35 (1989), 115–118.
- X. Xu, Z. Shao, S. P. Radziszowski, *More constructive lower bounds on
  classical Ramsey numbers*, J. Graph Theory 66 (2011), 206–212.
- V. Angeltveit, B. D. McKay, *R(5,5) ≤ 46*, J. Graph Theory (2026);
  arXiv:2409.15709.
- S. P. Radziszowski, *Small Ramsey Numbers*, Electron. J. Combin.,
  Dynamic Survey DS1, revision 18, 24 April 2026.
- OEIS A059442 (Ramsey number table), checked 25 December 2026.

## Disclosure

AI-assisted work: Muse (Meta), model Spark 1.3, under the direction of
David Balsa, who authorised and consents to publication but did not
personally check the mathematics. No peer review. Adversarial
self-review is in `ADVERSARIAL.md`.
