"""Finite structural checks only. No numerical estimate of a threshold."""
from fractions import Fraction
from itertools import combinations
import argparse
import json
from pathlib import Path


def forest(n, edges):
    p = list(range(n))

    def root(i):
        while i != p[i]:
            i = p[i]
        return i

    for a, b in edges:
        u, v = root(a), root(b)
        if u == v:
            return False
        p[u] = v
    return True


def classify(arms, direct, paths):
    """All input vertices are terminals. A path is (left, right, length)."""
    q = len(arms)
    if q == 0 or any(type(s) is not int or s < 0 for a in arms for s in a):
        raise ValueError("a nonempty list of finite nonnegative arm lists is required")
    edges = set()
    for a, b in direct:
        if not (0 <= a < q and 0 <= b < q and a != b):
            raise ValueError("invalid pair")
        e = tuple(sorted((a, b)))
        if e in edges:
            raise ValueError("repeated direct edge")
        edges.add(e)
    n, all_edges, lengths = q, list(edges), []
    for a, b, length in paths:
        if not (0 <= a < q and 0 <= b < q and a != b and type(length) is int and length >= 2):
            raise ValueError("invalid path")
        seq = [a, *range(n, n + length - 1), b]
        all_edges.extend(zip(seq, seq[1:]))
        lengths.append(length)
        n += length - 1
    r = max((s for a in arms for s in a), default=0)
    top = [a.count(r) >= 2 for a in arms]
    few = len(edges) <= 1
    long = min(lengths, default=5) >= 5
    short = min(lengths, default=3) >= 3 and forest(n, all_edges)
    denom, exponent = None, None
    if r >= 2 and any(top) and (long or short):
        if few:
            denom = 2*r + 1
        elif all(top):
            if forest(q, edges):
                denom = 2*r + 2
            else:
                exponent = "1"
    if denom is not None:
        exponent = str(1 + Fraction(1, denom))
    return dict(base_vertices=n, vertices=n+2*sum(map(sum, arms)),
                base_edges=len(all_edges), direct_edges=len(edges),
                base_forest=forest(n, all_edges), exponent=exponent)


def regression():
    tested = 0
    for r in range(2, 9):
        for n in range(5, 21):
            for s in range(2, r+1):
                z = classify([[r,r], [s,s]], [(0,1)], [(0,1,n)])
                assert not z["base_forest"] and z["exponent"] == str(Fraction(2*r+2, 2*r+1))
                tested += 1
            for t in range(1, 7):
                z = classify([[r,r]]*(t+2), [(i,i+1) for i in range(t+1)], [(0,t+1,n)])
                assert not z["base_forest"] and z["exponent"] == str(Fraction(2*r+3, 2*r+2))
                tested += 1
    arms = [[2,2]]*4
    pairs = list(combinations(range(4), 2))
    for mask in range(1 << len(pairs)):
        direct = [e for i,e in enumerate(pairs) if mask & (1 << i)]
        before = classify(arms, direct, [])
        after = classify(arms, direct, [(a,b,5+i%4) for i,(a,b) in enumerate(pairs)])
        assert after["exponent"] == before["exponent"]
        assert not after["base_forest"]
        tested += 1
    assert classify(arms, [], [(0,1,2)])["exponent"] is None
    assert classify(arms, [], [(0,1,3)])["exponent"] == "6/5"
    assert classify(arms, [(0,1)], [(0,1,4)])["exponent"] is None
    assert classify([[3,3],[3,1],[2,2]], [(0,1),(1,2)], [(0,2,5)])["exponent"] is None
    return dict(cases=tested, boundary_checks=4,
                two=classify(arms[:2], [(0,1)], [(0,1,6)]),
                three=classify(arms[:3], [(0,1),(1,2)], [(0,2,5)]))


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("input", nargs="?", type=Path)
    args = cli.parse_args()
    if args.input:
        print(json.dumps(classify(**json.loads(args.input.read_text(encoding="utf8"))), indent=2))
    else:
        result = regression()
        recorded = Path(__file__).parent/"verification/examples.json"
        if recorded.exists() and result != json.loads(recorded.read_text(encoding="utf8")):
            raise SystemExit("record mismatch")
        print(json.dumps(result, indent=2))
