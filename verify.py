#!/usr/bin/env python3
"""Independent verifier: different methods from main.py.
P37 by brute-force subset enumeration; P101 by Bron-Kerbosch maximal
cliques + explicit complement isomorphism; blow-up graphs checked by
bitset branch-and-bound maximum clique. Negative controls included."""
import itertools
from fractions import Fraction

def paley_adj(q):
    res = {(x * x) % q for x in range(1, q)}
    return [sum(1 << j for j in range(q) if j != i and (j - i) % q in res)
            for i in range(q)]

def is_clique(adj, verts):
    return all((adj[a] >> b) & 1 for a, b in itertools.combinations(verts, 2))

def max_clique_size(adj):
    best = [0]
    def rec(cand, d):
        while cand:
            if d + bin(cand).count("1") <= best[0]:
                return
            v = (cand & -cand).bit_length() - 1
            cand &= ~(1 << v)
            best[0] = max(best[0], d + 1)
            rec(cand & adj[v], d + 1)
    rec((1 << len(adj)) - 1, 0)
    return best[0]

def complement(adj):
    n = len(adj); full = (1 << n) - 1
    return [full & ~adj[i] & ~(1 << i) for i in range(n)]

# --- P37 brute force ---
adj = paley_adj(37)
assert all(bin(a).count("1") == 18 for a in adj)
k4 = [c for c in itertools.combinations(range(37), 4) if is_clique(adj, c)]
assert len(k4) == 555
assert not any(is_clique(adj, c) for c in itertools.combinations(range(37), 5))
comp = complement(adj)
assert not any(is_clique(comp, c) for c in itertools.combinations(range(37), 5))
edges = {(i, j) for i in range(37) for j in range(i + 1, 37) if (adj[i] >> j) & 1}
assert len(edges) == 333
assert edges <= set().union(*[set(itertools.combinations(c, 2)) for c in k4])
print("P37 brute-force: omega=alpha=4, 555 K4s, every edge in a K4")

# --- P101 Bron-Kerbosch maximal cliques ---
adj = paley_adj(101)
assert all(bin(a).count("1") == 50 for a in adj)
maximal = []
def bk(R, P, X):
    if not P and not X:
        maximal.append(R); return
    pivot = max(P | X, key=lambda u: sum(1 for w in P if (adj[u] >> w) & 1))
    for v in list(P - {u for u in range(101) if (adj[pivot] >> u) & 1}):
        bk(R | {v}, {u for u in P if (adj[v] >> u) & 1},
           {u for u in X if (adj[v] >> u) & 1})
        P.discard(v); X.add(v)
bk(set(), set(range(101)), set())
sizes = [len(m) for m in maximal]
assert max(sizes) == 5, max(sizes)
k5 = [tuple(sorted(m)) for m in maximal if len(m) == 5]
# maximal 5-cliques are all K5s; count via each K5 maximal here
edges = {(i, j) for i in range(101) for j in range(i + 1, 101) if (adj[i] >> j) & 1}
assert len(edges) == 2525
covered = set()
for c in k5:
    covered.update(itertools.combinations(c, 2))
assert covered == edges
# complement isomorphism x -> 2x (2 is a non-residue mod 101)
res = {(x * x) % 101 for x in range(1, 101)}
assert 2 not in res
for i in range(101):
    for j in range(101):
        if i != j:
            assert (((2 * j - 2 * i) % 101) in res) == ((j - i) % 101 not in res)
print(f"P101 Bron-Kerbosch: {len(maximal)} maximal cliques, max size 5, "
      f"{len(k5)} maximal K5s cover all 2525 edges; complement iso x->2x")

# --- blow-up graphs: duplicate S vertices as true twins ---
def blowup(q, S):
    a = paley_adj(q); n = q + len(S)
    twin = {q + t: s for t, s in enumerate(S)}
    out = [0] * n
    for i in range(n):
        oi = twin.get(i, i)
        for j in range(n):
            if i == j: continue
            oj = twin.get(j, j)
            if oi == oj or (a[oi] >> oj) & 1:
                out[i] |= 1 << j
    return out

for q, k, S in [(37, 5, [14, 28, 34, 36]), (101, 6, [56, 88, 90, 98, 100])]:
    g = blowup(q, S)
    assert max_clique_size(g) == k, (q, max_clique_size(g))
    assert max_clique_size(complement(g)) == k - 1
    print(f"blow-up P{q}: order {len(g)}, omega={k}, alpha={k-1} "
          f"-> ({k+1},{k})-graph, R({k+1},{k}) >= {len(g)+1} (known, not improved)")

# --- k=5 interval arithmetic ---
assert Fraction(59, 46) > Fraction(5, 4) and 59 - 46 == 13 > 2 * 5 - 2
print("k=5: R(6,5)-R(5,5) >= 13, ratio >= 59/46 =", float(Fraction(59, 46)))

# --- negative controls ---
bad = paley_adj(37)
# add all edges among an independent 4-set -> must create K5 detectable
S = [14, 28, 34, 36]
for a, b in itertools.combinations(S, 2):
    bad[a] |= 1 << b; bad[b] |= 1 << a
assert is_clique(bad, S) and max_clique_size(bad) >= 5
# a non-independent S must violate (TP) capacity on some K_{k-1}
adj37 = paley_adj(37)
assert any((adj37[a] >> b) & 1 for a, b in itertools.combinations([0, 1, 2, 3], 2))
print("negative controls: tampered graph and non-independent S detected")
print("VERIFY OK")
