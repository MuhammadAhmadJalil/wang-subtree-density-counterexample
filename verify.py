#!/usr/bin/env python3
"""Exact verification using only Python's standard library (Python 3.10+)."""
from fractions import Fraction
from pathlib import Path
import json


def main():
    data = json.loads(Path(__file__).with_name('tree.json').read_text())
    n = len(data['vertices'])
    assert data['vertices'] == list(range(1, n + 1))
    edges = data['edges']
    assert len(edges) == n - 1
    adj = [0] * n
    for a, b in edges:
        assert 1 <= a <= n and 1 <= b <= n and a != b
        assert not adj[a-1] & (1 << (b-1))
        adj[a-1] |= 1 << (b-1)
        adj[b-1] |= 1 << (a-1)
    full = (1 << n) - 1

    def connected(mask):
        seen = 0
        todo = mask & -mask
        while todo:
            bit = todo & -todo
            todo ^= bit
            seen |= bit
            todo |= adj[bit.bit_length()-1] & mask & ~seen
        return seen == mask

    assert connected(full)
    subtrees = [m for m in range(1, full+1) if connected(m)]
    proper = subtrees[:-1]
    assert subtrees[-1] == full
    leaves = sum(1 << i for i, a in enumerate(adj) if a.bit_count() == 1)

    def stats(s):
        sizes = [m.bit_count() - s.bit_count() for m in subtrees if m & s == s]
        return len(sizes), sum(sizes), Fraction(sum(sizes), len(sizes)*(n-s.bit_count()))

    results = {s: stats(s) for s in proper}
    best = max(t[2] for t in results.values())
    winners = [s for s in proper if results[s][2] == best]
    center = 1 << 5
    expected = {center, sum(1 << (i-1) for i in [1,2,3,4,5,6,12,13,14]),
                sum(1 << (i-1) for i in [6,7,8,9,10,11,15,16,17])}
    assert len(proper) == 274
    assert best == Fraction(31,52)
    assert set(winners) == expected
    assert results[center] == (169,1612,Fraction(31,52))
    assert not center & leaves
    print(f'Order: {n}; edges: {len(edges)}')
    print(f'Nonempty subtrees: {len(subtrees)}; proper: {len(proper)}')
    print(f'Maximum local density: {best}; maximizers: {len(winners)}')
    for s in winners:
        vertices = [i+1 for i in range(n) if s & (1 << i)]
        count, extra, density = results[s]
        print(f'S={vertices}; extensions={count}; extra total={extra}; density={density}; contains leaf={bool(s & leaves)}')

    # Independent check: directed edge-cut densities.
    def branch(u, parent):
        # Rooted connected choices that contain u (not including empty choice).
        count, total, size = 1, 1, 1
        neighbors = adj[u]
        while neighbors:
            bit = neighbors & -neighbors
            neighbors ^= bit
            v = bit.bit_length()-1
            if v == parent:
                continue
            c, t, k = branch(v, u)
            count, total = count*(1+c), total*(1+c)+count*t
            size += k
        return count, total, size

    cuts = []
    for a,b in edges:
        for u,v in [(a-1,b-1),(b-1,a-1)]:
            c,t,k = branch(u,v)
            cuts.append((u+1,v+1,Fraction(t,k*(c+1))))
    assert max(d for _,_,d in cuts) == best
    assert {(u,v) for u,v,d in cuts if d == best} == {(5,6),(7,6)}
    print('Maximal directed cut components (root, excluded neighbor):',
          [(u,v) for u,v,d in cuts if d == best])
    print('All assertions passed.')


if __name__ == '__main__':
    main()
