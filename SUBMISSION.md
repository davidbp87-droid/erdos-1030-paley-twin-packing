# Submission — Erdős #1030 — PARTIAL (finite result)

Submitter: David Balsa <davidbp87@gmail.com>
Date: 25 December 2026
Repository: https://github.com/davidbp87-droid/erdos-1030-paley-twin-packing

## Claim

Finite partial only. This does not solve Erdős #1030
(lim R(k+1,k)/R(k,k) > 1+c), gives no asymptotic progress, improves no
Ramsey bound, and is not a prize claim (no prize is listed for #1030).

1. **k = 5 interval consequence of named known bounds.**
   From 43 ≤ R(5,5) ≤ 46 (Exoo 1989; Angeltveit–McKay, J. Graph Theory
   2026, arXiv:2409.15709) and R(6,5) = R(5,6) ≥ 59 (Exoo's 58-vertex
   witness; Radziszowski DS1 rev. 18, April 2026):
   R(6,5) − R(5,5) ≥ 13 and R(6,5)/R(5,5) ≥ 59/46 ≈ 1.2826, exceeding
   the generic linear guarantee 2k−2 = 8 at k = 5. The external bounds
   are cited, not recomputed; December 2026 unrefereed Ramsey claims are
   not relied on.

2. **Exact true-twin packing optima for Paley diagonal witnesses.**
   For the (TP) packing of the July 2026 working report on #1030
   (|C∩S| ≤ k−|C| for every clique C; duplicating S as true twins gives
   a (k+1,k)-graph), the optimum is exactly 4 for Paley-37 (k=5) and
   exactly 5 for Paley-101 (k=6): every edge lies in a K_{k−1}
   (555 K4s covering 333 edges; 36,360 K5s covering 2,525 edges), so
   feasible S is independent and |S| ≤ α = k−1, attained e.g. by
   S={14,28,34,36} and S={56,88,90,98,100}. Blow-ups: 41 vertices
   (ω=5, α=4) and 106 vertices (ω=6, α=5), checked directly. These do
   not improve the known 58- and 114-vertex witnesses; they show the
   Paley seeds cannot beat the additive k−1 gain by this route,
   extending the report's C5 (optimum 2) and Paley-17 (optimum 3) checks.

## How to check

`bash run.sh` — Python 3 standard library only, seconds. `main.py`
enumerates cliques/independent sets and writes `results.json`;
`verify.py` independently rechecks (P37 brute-force subsets; P101
Bron–Kerbosch maximal cliques + complement isomorphism x↦2x; blow-up
ω/α by bitset maximum clique; negative controls).

## Novelty / touched status

Not untouched: famous open problem; Lean statement in Formal
Conjectures; Erdős Problem a Day working report 27 July 2026 (PARTIAL)
contains the packing reduction/obstruction and k≤4 ratios, all credited
in README.md. Searches on 25 December 2026 (Erdős Problem a Day
submissions, Zenodo, DataCite, web; OEIS A059442/A120414) located no
reader submission for #1030 and no December 2026 Zenodo claim about
#1030 — a dated search result, not a priority proof.

## Disclosure and consent

AI-assisted: Muse (Meta), model Spark 1.3. Adversarial self-review in
`ADVERSARIAL.md` (no independent reviewer). David Balsa authorised this
work and consents to publication; he did not personally check the
mathematics. No peer review.

Signed: David Balsa <davidbp87@gmail.com>
Publication consent: yes
Outcome claimed: partial / no prize
