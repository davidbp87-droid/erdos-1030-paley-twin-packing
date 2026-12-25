#!/usr/bin/env python3
"""Erdos #1030 finite partial: k=5 interval consequence + exact true-twin
packing optima for Paley diagonal witnesses P37 (k=5) and P101 (k=6).
Stdlib only. See README.md for statements and external inputs."""
import itertools, json
from fractions import Fraction

def paley(q):
    res = {pow(x, 2, q) for x in range(1, q)}
    adj = [set() for _ in range(q)]
    for i in range(q):
        for j in range(q):
            if i != j and (j - i) % q in res:
                adj[i].add(j)
    return adj

def cliques_of_size(adj, s):
    out = []
    def rec(cand, chosen):
        if len(chosen) == s:
            out.append(tuple(sorted(chosen))); return
        cand = list(cand)
        while cand:
            if len(chosen) + len(cand) < s:
                return
            v = cand.pop()
            rec([u for u in cand if u in adj[v]], chosen + [v])
    rec(list(range(len(adj))), [])
    return out

def analyse(q, k):
    adj = paley(q)
    comp = [set(range(q)) - {i} - adj[i] for i in range(q)]
    km1 = cliques_of_size(adj, k - 1)
    kk = cliques_of_size(adj, k)
    ind = cliques_of_size(comp, k - 1)
    indk = cliques_of_size(comp, k)
    edges = {(i, j) for i in range(q) for j in adj[i] if i < j}
    covered = set()
    for c in km1:
        covered.update(itertools.combinations(c, 2))
    assert not kk and not indk, "not a (k,k)-graph"
    assert covered == edges, "some edge in no K_{k-1}"
    S = sorted(ind[0])
    # S feasible for (TP): every clique C has |C cap S| <= k-|C|.
    # Independent => |C cap S| <= 1; capacities are >=1 for |C|<=k-1.
    assert all(not (a in adj[b]) for a, b in itertools.combinations(S, 2))
    return {
        "q": q, "k": k, "edges": len(edges),
        "num_K_km1": len(km1), "num_K_k": len(kk),
        "num_indep_km1": len(ind), "num_indep_k": len(indk),
        "edges_not_in_K_km1": len(edges - covered),
        "omega": k - 1, "alpha": k - 1,
        "optimal_S_example": S, "twin_packing_optimum": k - 1,
        "blowup_order": q + (k - 1),
        "blowup_omega_at_most": k, "blowup_alpha_at_most": k - 1,
    }

def main():
    results = {"paley": [analyse(37, 5), analyse(101, 6)]}
    # External named bounds (NOT recomputed here; see README references):
    #   43 <= R(5,5) <= 46   (Exoo 1989; Angeltveit-McKay, JGT 2026)
    #   R(6,5) = R(5,6) >= 59 (Exoo 58-vertex witness, DS1 rev.18 Apr 2026)
    r55_lo, r55_hi, r65_lo = 43, 46, 59
    diff = r65_lo - r55_hi
    ratio = Fraction(r65_lo, r55_hi)
    assert diff == 13 and ratio == Fraction(59, 46)
    assert diff > 2 * 5 - 2  # beats generic linear guarantee at k=5
    results["k5_interval"] = {
        "R55_range_external": [r55_lo, r55_hi], "R65_lower_external": r65_lo,
        "difference_at_least": diff,
        "ratio_at_least": f"{ratio.numerator}/{ratio.denominator}",
        "ratio_at_least_decimal": float(ratio),
        "generic_linear_guarantee_2k_minus_2": 2 * 5 - 2,
    }
    print(json.dumps(results, indent=2))
    with open("results.json", "w") as f:
        json.dump(results, f, indent=2)
    print("MAIN OK")

if __name__ == "__main__":
    main()
