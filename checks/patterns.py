"""Small independent checks on the local arguments, not a proof of the bound."""
from itertools import combinations as choose, product
from fractions import Fraction as Q
from arithmetic import ACCEPT, check


def delete(s, i):
    return s[:i]+s[i+1:]


def ten():
    # 5 is the symbol at infinity.
    system = {frozenset([i, (i+1) % 5, j]) for i in range(5)
              for j in (5, (i+3) % 5)}
    check(len(system) == 10, "block count")
    for e in choose(range(6), 2):
        check(sum(set(e) <= f for f in system) == 2, "pair balance")
    # Condition on the first colours of four distinct vertices. Each possible
    # second-level test either has constant outcome or uses the same design.
    def raw(t):
        return frozenset(t) in system
    def test(t):
        if len(set(t)) > 1:
            return raw(t)
        return None
    good = 0
    for v in product(range(6), repeat=3):
        verdict = test(v)
        good += (sum(map(raw, product(range(6), repeat=3)))
                 if verdict is None else 216 * verdict)
    check(Q(good, 216**2) == ACCEPT[3], "two-level probability")
    for v in product(range(6), repeat=4):
        cases = [test(s) for s in choose(v, 3)]
        if None not in cases:
            check(sum(cases) <= 2, "first level")
        elif len(set(v)) == 1:
            check(sum(raw(s) for s in choose(v, 3)) <= 2, "second level")
        else:
            check(cases.count(None) == 1 and not any(cases), "three equal")
    return system


def sign_test():
    for t in product(range(2), repeat=3):
        check(sum(a != b for a, b in choose(t, 2)) <= 2, "colours")
    def pf(v, e):
        a, b, c, d = v
        return abs(e[a, b]*e[c, d]-e[a, c]*e[b, d]+e[a, d]*e[b, c]) == 3
    total = 0
    for bits in product((-1, 1), repeat=10):
        e = dict(zip(choose(range(5), 2), bits))
        count = sum(pf(v, e) for v in choose(range(5), 4))
        check(count <= 2, "Pfaffians")
        total += count
    check(Q(total, 5*1024) == ACCEPT[4], "Pfaffian probability")
    for z in [5, 6]:
        # A prescribed alternating pattern up to global reversal.
        n = sum(all(t[j] == (-1)**j*t[0] for j in range(z))
                for t in product((-1, 1), repeat=z))
        check(Q(n, 2**z) == ACCEPT[z], "alternating probability")
        for missing in choose(range(z+1), 3):
            for signs in product((-1, 1), repeat=3):
                requested = {}
                for i, sign in zip(missing, signs):
                    v = delete(tuple(range(z+1)), i)
                    for j in range(z):
                        requested.setdefault(delete(v, j), set()).add(sign*(-1)**j)
                check(any(len(s) == 2 for s in requested.values()), "three facets")


def touch(a, b):
    return len(a-b) <= 1


def private_test():
    # The two original heads are k, k+1. Two further symbols accommodate
    # all equality patterns of private tips outside the common target.
    cases = 0
    for k in range(4, 10):
        T = frozenset(range(k))
        I, J = T-{0} | {k}, T-{1} | {k+1}
        for a, b in product(range(k, k+4), repeat=2):
            if a in I or b in J:
                continue
            for x, y in product(T-{0}, T-{1}):
                P, Q1 = I-{x} | {a}, J-{y} | {b}
                if touch(P, J) or touch(Q1, I):
                    continue
                required = ((a == b and x == 1 and y == 0)
                            or (a == k+1 and b == k and x == y))
                check(not touch(P, T) and not touch(Q1, T), "escape")
                check(touch(P, Q1) == required, "private collision")
                cases += 1
    return cases


def owners():
    n = 0
    # Fix B and all its specified owners. The one additional symbol covers
    # all extensions of a face of B by an unnamed point.
    for k in range(4, 15):
        B = frozenset(range(k))
        for b in (2, 3, 4):
            rows = [B-{i} | {k+i} for i in range(b)]
            doubles = 0
            for h in B:
                for v in range(k, k+b+1):
                    C = B-{h} | {v}
                    if C in rows:
                        continue
                    idx = [j for j in range(b) if touch(C, rows[j])]
                    pred = [j for j in range(b) if h == j or v == k+j]
                    check(pred == idx, "shared owners")
                    doubles += len(idx) == 2
                    n += 1
            check(doubles == b*(b-1), "number of doubles")
    return n


if __name__ == "__main__":
    print(len(ten()), "blocks, checked two colour levels")
    sign_test()
    print("All 1024 five-point sign assignments and alternating tests passed")
    print(private_test(), "private comparisons")
    print(owners(), "owner comparisons")
