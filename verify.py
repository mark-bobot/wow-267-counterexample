"""Check the WOW II #267 counterexample from scratch. Standard library only.

Usage: python3 verify.py [witness.json]
"""
import itertools
import json
import math
import sys
from collections import deque
from fractions import Fraction

def load(path):
    w = json.load(open(path))
    n = w['vertices']
    adj = {v: set() for v in range(n)}
    for u, v in w['edges']:
        assert u != v and v not in adj[u], 'graph must be simple'
        adj[u].add(v)
        adj[v].add(u)
    return n, adj

def distances(adj, s):
    d = {s: 0}
    q = deque([s])
    while q:
        u = q.popleft()
        for v in adj[u]:
            if v not in d:
                d[v] = d[u] + 1
                q.append(v)
    return d

def girth(adj):
    # Shortest cycle: BFS from every vertex, a non-tree edge closes a cycle.
    best = math.inf
    for s in adj:
        d, parent = {s: 0}, {s: None}
        q = deque([s])
        while q:
            u = q.popleft()
            for v in adj[u]:
                if v not in d:
                    d[v], parent[v] = d[u] + 1, u
                    q.append(v)
                elif parent[u] != v:
                    best = min(best, d[u] + d[v] + 1)
    return best

def total_domination_number(n, adj):
    # Smallest S such that every vertex (members of S included) has a neighbour in S.
    for k in range(1, n + 1):
        for S in itertools.combinations(range(n), k):
            s = set(S)
            if all(adj[v] & s for v in range(n)):
                return k, S

def main(path='witness.json'):
    n, adj = load(path)
    connected = len(distances(adj, 0)) == n
    g = girth(adj)
    delta = min(len(adj[v]) for v in adj)
    A = [v for v in adj if len(adj[v]) == delta]
    # WOW II definition 95: the average of all dist(s, v) > 0 with s in A and v in V.
    pos = [d for a in A for d in distances(adj, a).values() if d > 0]
    avg = Fraction(sum(pos), len(pos))
    gt, S = total_domination_number(n, adj)
    print(f'n = {n}, edges = {sum(map(len, adj.values())) // 2}')
    print(f'connected: {connected}, girth: {g}')
    print(f'minimum degree {delta}, A = {A}')
    print(f'dist_avg(A,V) = {sum(pos)}/{len(pos)} = {float(avg):.4f}, CEIL = {math.ceil(avg)}')
    print(f'total domination number = {gt}, e.g. {list(S)}')
    holds = not (connected and g >= 5) or gt >= math.ceil(avg)
    print('Conjecture 267 holds for this graph.' if holds else
          f'COUNTEREXAMPLE: girth {g} >= 5 but gamma_t = {gt} < {math.ceil(avg)}.')
    return 0 if not holds else 1

if __name__ == '__main__':
    sys.exit(main(*sys.argv[1:]))
