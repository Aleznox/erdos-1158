#!/usr/bin/env python3
"""Verify 123 <= ex_3(12, K(2,2,2)) <= 133 for Erdos #1158 (t=3, r=2 case).

Lower bound: explicit 123-triple witness on 12 vertices, checked two
independent ways (all 13,860 three-pair partitions; C4-free common links).
Upper bound: double count from the published ex_3(11) <= 100 (input, not
reproved here): each triple survives 9 of the 12 vertex deletions, so
9m <= 12*100 = 1200 and m <= 133.
Standard library only. Ends PASS/FAIL.
"""
import itertools, sys

WITNESS = [
    (0, 1, 2), (0, 1, 4), (0, 1, 5), (0, 1, 8), (0, 1, 10), (0, 1, 11),
    (0, 2, 5), (0, 2, 6), (0, 2, 10), (0, 2, 11), (0, 3, 5), (0, 3, 6),
    (0, 3, 7), (0, 3, 9), (0, 3, 11), (0, 4, 5), (0, 4, 6), (0, 4, 7),
    (0, 4, 8), (0, 4, 9), (0, 4, 10), (0, 5, 7), (0, 5, 11), (0, 6, 7),
    (0, 6, 9), (0, 6, 10), (0, 7, 10), (0, 8, 9), (0, 8, 10), (0, 8, 11),
    (1, 2, 4), (1, 2, 8), (1, 2, 9), (1, 2, 11), (1, 3, 5), (1, 3, 6),
    (1, 3, 7), (1, 3, 8), (1, 3, 9), (1, 3, 10), (1, 4, 6), (1, 4, 8),
    (1, 4, 10), (1, 5, 6), (1, 5, 7), (1, 5, 10), (1, 5, 11), (1, 6, 11),
    (1, 7, 8), (1, 7, 9), (1, 7, 10), (1, 7, 11), (1, 8, 9), (1, 8, 10),
    (1, 9, 11), (2, 3, 4), (2, 3, 5), (2, 3, 6), (2, 3, 8), (2, 4, 5),
    (2, 4, 7), (2, 4, 8), (2, 4, 11), (2, 5, 6), (2, 5, 10), (2, 6, 7),
    (2, 6, 8), (2, 6, 9), (2, 6, 10), (2, 7, 8), (2, 7, 9), (2, 7, 10),
    (2, 9, 10), (2, 9, 11), (2, 10, 11), (3, 4, 6), (3, 4, 8), (3, 4, 9),
    (3, 4, 11), (3, 5, 6), (3, 5, 8), (3, 5, 9), (3, 6, 7), (3, 7, 8),
    (3, 7, 10), (3, 7, 11), (3, 8, 10), (3, 8, 11), (3, 9, 10), (3, 9, 11),
    (3, 10, 11), (4, 5, 7), (4, 5, 8), (4, 5, 9), (4, 5, 11), (4, 6, 7),
    (4, 6, 10), (4, 6, 11), (4, 7, 9), (4, 7, 11), (4, 8, 9), (4, 8, 10),
    (4, 10, 11), (5, 6, 8), (5, 6, 10), (5, 6, 11), (5, 7, 9), (5, 7, 10),
    (5, 7, 11), (5, 8, 9), (5, 8, 11), (5, 9, 10), (6, 7, 8), (6, 8, 9),
    (6, 8, 11), (6, 9, 10), (6, 9, 11), (6, 10, 11), (7, 8, 9), (7, 8, 10),
    (7, 9, 11), (8, 10, 11), (9, 10, 11),
]

def copies(n):
    for six in itertools.combinations(range(n), 6):
        def parts(s):
            if not s:
                yield []
                return
            a = s[0]
            for i in range(1, len(s)):
                for rest in parts(s[1:i] + s[i+1:]):
                    yield [(a, s[i])] + rest
        for P in parts(list(six)):
            yield [tuple(sorted((P[0][x], P[1][y], P[2][z])))
                   for x in range(2) for y in range(2) for z in range(2)]

def count_bad(family, n):
    S = set(family)
    return sum(1 for c in copies(n) if all(t in S for t in c))

def main():
    ok = True
    W = [tuple(t) for t in WITNESS]
    print("witness triples:", len(W), "distinct:", len(set(W)))
    ok &= len(W) == 123 and len(set(W)) == 123
    ok &= all(len(t) == 3 and len(set(t)) == 3 and all(0 <= v < 12 for v in t) for t in W)
    bad = count_bad(W, 12)
    print("three-pair partitions checked: 13860, forbidden copies:", bad)
    ok &= bad == 0
    # Independent check: for each pair (a,b), common link graph must be C4-free
    S = set(W)
    c4 = 0
    for a, b in itertools.combinations(range(12), 2):
        link = {(x, y) for x, y in itertools.combinations(range(12), 2)
                if a not in (x, y) and b not in (x, y)
                and tuple(sorted((a, x, y))) in S and tuple(sorted((b, x, y))) in S}
        # C4 in link <=> two vertices with two common neighbours
        for u, v in itertools.combinations(range(12), 2):
            common = [w for w in range(12)
                      if tuple(sorted((u, w))) in link and tuple(sorted((v, w))) in link]
            if len(common) >= 2:
                c4 += 1
    print("common-link C4 obstructions:", c4)
    ok &= c4 == 0
    # Positive control: planted K(2,2,2) must be detected
    planted = [tuple(sorted((x, y, z))) for x in (0, 1) for y in (2, 3) for z in (4, 5)]
    pc = count_bad(planted, 12)
    print("positive control (planted copy) detected:", pc)
    ok &= pc >= 1
    # Upper bound arithmetic from published ex_3(11) <= 100
    ub = (12 * 100) // 9
    print("upper bound: floor(12*100/9) =", ub)
    ok &= ub == 133
    print("claim: 123 <= ex_3(12, K(2,2,2)) <= 133 (upper conditional on ex_3(11) <= 100)")
    print("PASS" if ok else "FAIL")
    return 0 if ok else 1

if __name__ == "__main__":
    sys.exit(main())
