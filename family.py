"""The 18-vertex witness is one member of a family: a fixed girth-5 core with a pendant path.

Core: the 6-cycle 4-5-6-7-8-9 plus the path 5-10-11-7 (girth 5). Attach a path of L new
vertices at vertex 4; its far end is the unique leaf. L = 10 gives the witness in witness.json.

gamma_t is computed exactly: every subset of the 8 core vertices, then an exact dynamic
programme along the path. Standard library only.  Usage: python3 family.py [max_L]
"""
import itertools
import math
import sys
from fractions import Fraction

CORE = {4: {5, 9}, 5: {4, 6, 10}, 6: {5, 7}, 7: {6, 8, 11}, 8: {7, 9}, 9: {8, 4}, 10: {5, 11}, 11: {10, 7}}

def gamma_t(L):
    best = math.inf
    for k in range(9):
        for S in itertools.combinations(CORE, k):
            s = set(S)
            # Every core vertex except 4 needs a core neighbour in S (4 can also use path vertex 1).
            if any(not (CORE[v] & s) for v in CORE if v != 4):
                continue
            core_ok_4 = bool(CORE[4] & s)
            x0 = 4 in s
            # DP over path vertices 1..L. State (x_{i-1}, x_i); vertex i-1 checked when x_i is chosen.
            INF = math.inf
            dp = {}
            for x1 in (0, 1):
                if not core_ok_4 and not x1:  # vertex 4 needs 5, 9 or path vertex 1
                    continue
                dp[(x0, x1)] = x1
            for i in range(2, L + 1):
                new = {}
                for (a, b), cost in dp.items():   # a = x_{i-2}, b = x_{i-1}
                    for c in (0, 1):
                        if not (a or c):           # path vertex i-1 needs x_{i-2} or x_i
                            continue
                        key = (b, c)
                        new[key] = min(new.get(key, INF), cost + c)
                dp = new
            tail = min((cost for (a, b), cost in dp.items() if a), default=INF)  # leaf L needs x_{L-1}
            best = min(best, k + tail)
    return best

def average(L):
    # dist from the leaf: along the path to vertex 4, then core distances from 4.
    core_from_4 = {4: 0, 5: 1, 9: 1, 6: 2, 8: 2, 10: 2, 7: 3, 11: 3}
    total = sum(range(1, L)) + sum(L + d for d in core_from_4.values())
    return Fraction(total, L + 8 - 1)

if __name__ == '__main__' and '--construction' not in sys.argv:
    top = int(sys.argv[1]) if len(sys.argv) > 1 else 60
    for L in range(1, top + 1):
        g, c = gamma_t(L), math.ceil(average(L))
        print(f'L={L:3d} n={L + 8:3d} gamma_t={g:3d} ceil(dist_avg)={c:3d}' + ('  COUNTEREXAMPLE' if g < c else ''))

def check_construction(k):
    """G_k: tail L = 4k+2. Check the explicit total dominating set and the inequality exactly."""
    L = 4 * k + 2
    adj = {v: set(ns) for v, ns in CORE.items()}
    path = [4] + [('p', i) for i in range(1, L + 1)]
    for a, b in zip(path, path[1:]):
        adj.setdefault(a, set()).add(b)
        adj.setdefault(b, set()).add(a)
    S = {4, 7, 11, ('p', 1)} | {('p', i) for j in range(1, k + 1) for i in (4 * j, 4 * j + 1)}
    assert len(S) == 2 * k + 4
    assert all(adj[v] & S for v in adj), 'not a total dominating set'
    leaf = ('p', L)
    assert [v for v in adj if len(adj[v]) == 1] == [leaf]
    dist = {leaf: 0}
    frontier = [leaf]
    while frontier:
        nxt = []
        for u in frontier:
            for w in adj[u]:
                if w not in dist:
                    dist[w] = dist[u] + 1
                    nxt.append(w)
        frontier = nxt
    avg = Fraction(sum(dist.values()), len(adj) - 1)
    assert avg == Fraction(16 * k * k + 76 * k + 62, 8 * k + 18)
    assert math.ceil(avg) == 2 * k + 5 > len(S)
    return len(adj), len(S), avg

if __name__ == '__main__' and '--construction' in sys.argv:
    for k in range(2, 2001):
        check_construction(k)
    print('Construction checked for k = 2..2000: gamma_t <= 2k+4 < 2k+5 = CEIL[dist_avg].')
