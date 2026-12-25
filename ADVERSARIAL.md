# Adversarial self-review — Erdős #1030 package

Reviewer: adversarial self-audit by the same AI agent (depth limit; no
independent reviewer). Date: 25 December 2026.

## Attacks tried

1. **Is the (TP) capacity direction right?** Blow-up clique = clique C of
   G plus one twin for each s ∈ C∩S, size |C|+|C∩S|. Requiring ≤ k gives
   |C∩S| ≤ k−|C|. For |C|=k−1 capacity is 1, so an edge inside S lying in
   a K_{k−1} violates (TP). Correct. Independent S: |C∩S| ≤ 1 ≤ k−|C|
   for |C| ≤ k−1. Feasible. ✔
2. **Could a feasible S be non-independent via an edge in no K_{k−1}?**
   That is exactly what was checked exhaustively: 0 such edges in both
   P37 and P101, by two methods (clique enumeration in main.py;
   brute-force subsets for P37 and Bron–Kerbosch maximal cliques for
   P101 in verify.py). Counts agree: 555 K4s / 333 edges; 36,360 K5s /
   2,525 edges. ✔
3. **Is α really k−1?** P37: brute force, no independent 5-set. P101:
   ω=5 by Bron–Kerbosch (all 36,360 maximal cliques have size 5) and
   complement isomorphism x↦2x verified entrywise, so α=ω=5. ✔
4. **Blow-up ω/α not just inferred:** constructed explicitly and checked
   by bitset maximum-clique branch-and-bound: (41, ω=5, α=4),
   (106, ω=6, α=5). ✔
5. **k=5 arithmetic:** 59−46=13 > 8=2·5−2; 59/46≈1.2826. Inputs are
   external and named; if a December 2026 claim improves R(5,6)≥59 or
   R(5,5)≤46, inequalities only strengthen. If R(5,5)≤46 were wrong,
   §1 would fall — it is a peer-reviewed JGT 2026 result, cited as such,
   not recomputed. ✔ (conditional, declared)
6. **Novelty inflation check:** July 2026 report already has the
   reduction, obstruction, C5/Paley-17 optima, and k≤4 ratios. We claim
   only P37/P101 optima and the k=5 interval consequence. The blow-ups
   do not improve known Ramsey witnesses; README says so. No asymptotic
   or prize claim anywhere. ✔
7. **Negative controls:** adding edges inside an independent 4-set of
   P37 is detected (creates K5 / raises ω); a non-independent candidate
   S is detected. Both in verify.py. ✔
8. **Clean-copy:** package copied to a fresh directory, `bash run.sh`
   rerun from scratch (see run.log in repo history / parent report).

## Residual weaknesses (declared)

- §1 is bound arithmetic on known results; a reviewer may class the
  package EXPOSITION rather than PARTIAL. We claim PARTIAL (finite)
  because §2 contains exact values not in the July report, but the
  distinction is the reviewer's to make.
- "No submission / no December Zenodo claim" is a dated search result
  (25 Dec 2026), not a proof of absence.
- Self-review only; no independent human or agent reviewer.
