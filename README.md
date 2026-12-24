# Erdős #1158 (t=3, r=2): 123 ≤ ex₃(12, K(2,2,2)) ≤ 133

Finite partial result for Erdős problem #1158 in the case t=3, r=2.
Let ex₃(n) be the maximum number of triples on n vertices containing no
K(2,2,2) (three disjoint pairs with all eight transversal triples present).

**Claim:** 123 ≤ ex₃(12) ≤ 133.

- **Lower bound 123:** explicit witness of 123 triples on 12 vertices,
  embedded in `verify_erdos1158.py`, found by iterated local search
  (perturbation + greedy refill + 1–1 swaps) in December 2026.
- **Upper bound 133:** double count from the published ex₃(11) ≤ 100
  (Danzper, commit 5498ad2, 21 Dec 2026, as recorded in the review of
  submission yvzh5c on erdosproblemaday.com). Each triple survives 9 of
  the 12 single-vertex deletions, so 9m ≤ 12·100 = 1200 and m ≤ 133.
  The input ex₃(11) ≤ 100 is cited, not reproved here.

Previously published finite table (December 2026, erdosproblemaday.com):
n = 6, 7, 8, 9 → 16, 28, 38, 54 (exact); n = 10 → 73 (exact);
n = 11 → 96–100. No value or bound for n = 12 was located on the problem
page, in its submissions, or in web search on 24 December 2026. No claim
of absolute bibliographic novelty is made.

## Verify

```
python3 verify_erdos1158.py
```

Standard library only, under a second. It checks the witness over all
13,860 three-pair partitions of 6-subsets of 12 vertices, independently
checks that every common-link graph is C4-free, runs a planted-copy
positive control, and checks the upper-bound arithmetic. Ends PASS/FAIL.

## Scope

A finite bound for one small case (t=3, r=2, n=12). It does not determine
ex₃(12) exactly and says nothing about the asymptotic question in #1158,
which remains open. The upper end is conditional on the cited published
bound ex₃(11) ≤ 100; the lower end (123) is unconditional.

## Search notes (not part of the claim)

The same search was first aimed at a 97-triple witness on 11 vertices
(published best: 96). Simulated annealing reached 93; iterated local
search reached 96 repeatedly (including 4×600 s seeded runs, ~2.9M
iterations, no 97); CP-SAT (240 s) and SAT with cardinality ≥ 97
(Kissat/CaDiCaL/Glucose, ~8 min) returned UNKNOWN. This is evidence
only — it does not prove ex₃(11) = 96.

## License

MIT.
