"""Integer checks for the determinant and norm arguments near a square.

Coordinates (a,b) denote a+b*gamma, gamma^2=t*gamma-g^2.
The determinant tests use exact congruences with manufactured rows, so they
also cover parameter ranges in which archimedean examples would be rare.
No asymptotic bound is inferred from the numerical tests.
"""
from __future__ import annotations
from argparse import ArgumentParser
from collections import Counter
from itertools import product
import json
from math import gcd, isqrt
from pathlib import Path
from random import Random

from check_logarithmic_coverage import smallest_prime_factors
from check_small_prime_subgroups import SmallPrimeSubgroups


def nonsquare(n):
    return n < 0 or isqrt(n)**2 != n


def norm(t, g, w):
    a, b = w
    return a*a+t*a*b+g*g*b*b


def multiply(t, g, x, y):
    a, b = x
    c, d = y
    return a*c-g*g*b*d, a*d+b*c+t*b*d


def power(t, g, w, n):
    ans = (1, 0)
    while n:
        if n % 2:
            ans = multiply(t, g, ans, w)
        w = multiply(t, g, w, w)
        n //= 2
    return ans


def conjugate(t, x):
    return (x[0]+t*x[1], -x[1])


def compare(x, t):
    """Sign of x^2 - conjugate(x)^2."""
    a, b = x
    return b*(2*a+t*b)


def check_reduction(t, g, x, stats):
    m = norm(t, g, x)
    assert nonsquare(m)
    if compare(x, t) > 0:
        x = conjugate(t, x)
    def at(k):
        return multiply(t, g, x, power(t, g, (0, 1), k))
    low, j = -1, 1
    while compare(at(j), t) < 0:
        low, j = j, 2*j
    while low+1 < j:
        mid = (low+j)//2
        if compare(at(mid), t) >= 0:
            j = mid
        else:
            low = mid
    u, v = at(j)
    assert compare((u, v), t) >= 0 and (not j or compare(at(j-1), t) < 0)
    c = gcd(u, v)
    assert abs(m) % c == 0 and norm(t, g, (u, v)) == m*g**(2*j)
    a, b = u//c, v//c
    C = norm(t, g, (a, b))
    assert gcd(a, b) == 1 and a*b and nonsquare(C)
    assert abs(a*b)*t <= 8*abs(C)
    assert a*a <= 8*abs(C) and b*b <= 8*abs(C)
    assert C*c*c == m*g**(2*j)
    stats["reductions"] += 1
    stats["negative_norms"] += m < 0
    stats["nontrivial_content"] += c > 1
    stats["max_j"] = max(j, stats["max_j"])
    return j


def small_orders(limit):
    stats = Counter()
    for g in (2, 3, 4, 5, 6, 10, 12, 15, 18, 30):
        for t in range(4*g*g+5, 4*g*g+5+limit):
            if gcd(t, g) != 1:
                continue
            D = t*t-4*g*g
            stats["orders"] += 1
            stats["orders_nonmaximal_by_odd_square"] += any(
                D % (p*p) == 0 for p in (3, 5, 7, 11, 13, 17, 19))
            for v, w, k in ((1, 1, 0), (1, -2, 3), (3, 4, 5),
                            (2*g, -g, 8), (-3, 3*g, 16), (g*g, -t, 5)):
                x = multiply(t, g, (v, w), power(t, g, (t, -1), k))
                if nonsquare(norm(t, g, x)):
                    check_reduction(t, g, x, stats)
    return dict(stats)


def cluster_orders(bound, maxg):
    stats = Counter()
    spf = smallest_prime_factors(bound)
    record = None
    for g in range(2, maxg+1, 2):
        if not nonsquare(g):
            continue
        for p in range(3, bound-4*g+1, 4):
            q, t = p+4*g, p+2*g
            if spf[p] != p or spf[q] != q or t <= 4*g*g+1:
                continue
            D = p*q
            K = SmallPrimeSubgroups(D)
            assert K.h % 2 == 1 and K.unit_norm == 1 and K.reduce_label(g, t) == K.identity
            # The square root of gamma*epsilon generates (g,gamma).
            T = K.unit_trace
            U = isqrt((T*T-4)//D)
            assert T*T-D*U*U == 4
            tr = (t*T+D*U)//2
            roots = []
            for sign in (-1, 1):
                x2 = tr+2*sign*g
                y2, r = divmod(tr-2*sign*g, D)
                if r or nonsquare(x2) or nonsquare(y2):
                    continue
                x, y = isqrt(x2), isqrt(y2)
                assert x*x-D*y*y == 4*sign*g and 2*x*y == t*U+T
                a, r = divmod(x-t*y, 2)
                assert not r and a % g == 0
                assert norm(t, g, (a, y)) == sign*g
                roots.append((a, y))
            assert len(roots) == 1
            j = check_reduction(t, g, roots[0], stats)
            stats["fields"] += 1
            if record is None or j > record["j"]:
                record = dict(p=p, q=q, D=D, g=g, t=t, j=j, h=K.h,
                              trace_bits=T.bit_length(),
                              norm=norm(t, g, roots[0]))
    return dict(prime_bound=bound, g_bound=maxg, **stats, largest_j_example=record)


def valuation(n, p):
    n = abs(n)
    assert n != 0
    k = 0
    while n % p == 0:
        k += 1
        n //= p
    return k


def determinant(rows):
    """Bareiss over the integers."""
    a = [list(row) for row in rows]
    n = len(a)
    div, sign = 1, 1
    for i in range(n-1):
        if a[i][i] == 0:
            pivot = next((j for j in range(i+1, n) if a[j][i]), None)
            if pivot is None:
                return 0
            a[pivot], a[i] = a[i], a[pivot]
            sign *= -1
        for j in range(i+1, n):
            for k in range(i+1, n):
                a[j][k], r = divmod(a[j][k]*a[i][i]-a[j][i]*a[i][k], div)
                assert r == 0
        div = a[i][i]
    return sign*a[-1][-1]


def check_determinants():
    stats = Counter()
    rng = Random(160237)
    for g, r, q, d, other in product((2, 3, 5, 6, 12, 35), (1, 2, 5),
                                     (0, 1, 4, 9, 16, 30), range(1, 7), (0, 1)):
        h, M = g**q, g**r
        rows = []
        n = 2*(d+1)
        for k in range(1, n+1):
            t = 1+k*M
            if q:
                root = 0
                for _ in range(q):
                    root = -g*g*pow(t+root, -1, h) % h
                if other:
                    root = -t-root
                z = root + h*rng.randint(-700, 700)
                a, b = z, 1
                assert norm(t, g, (a, b)) % h == 0
            elif not other:
                a, b = rng.randrange(1, 100), 1
            else:
                a, b = 1, g*rng.randrange(1, 100)
            rows.append([w*t**i for w in (a, b) for i in range(d+1)])
        det = determinant(rows)
        stats["matrices"] += 1
        if not det:
            stats["zero_determinants"] += 1
            continue
        lower = min(r*((n-s)*(n-s-1)+s*(s-1))//2+s*q for s in range(n+1))
        assert det % (g**lower) == 0
        assert 4*r*(lower-d*(d+1)*r-(d+1)*q) >= -q*q
        stats["nonzero_determinants"] += 1
        for p in (2, 3, 5, 7):
            if g % p == 0:
                assert valuation(det, p) >= lower*valuation(g, p)
                stats["local_valuations"] += 1
                stats["sharp_integral_weight"] += valuation(det, p) == lower*valuation(g, p)
    return dict(stats)


def check_polynomials():
    """If the lowest nonzero coefficient in powers of x=t-2g
    has odd index or nonsquare value it precludes a polynomial square.
    Verify this for examples with and without common factors.
    """
    stats = Counter()
    values = list(product(range(-2, 3), repeat=3))
    for g in (2, 3, 4, 5):
        for F, G in product(values, repeat=2):
            if not any(F) and not any(G):
                continue
            W = [0]*6
            for i, j in product(range(3), repeat=2):
                W[i+j] += (G[i]-g*F[i])*(G[j]-g*F[j])
                W[i+j+1] -= F[i]*G[j]
            k = next(i for i, c in enumerate(W) if c)
            assert k % 2 or not nonsquare(W[k])
            for C in (2, 6, -1, -4, 37):
                assert k % 2 or nonsquare(C*W[k])
                stats["specializations"] += 1
                stats["odd_multiplicity"] += k % 2
                stats["common_zero_at_degenerate_point"] += F[0] == G[0] == 0
    return dict(stats)


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--range", type=int, default=500)
    parser.add_argument("--primes", type=int, default=2500)
    parser.add_argument("--max-g", type=int, default=22)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    data = dict(orders=small_orders(args.range),
                clusters=cluster_orders(args.primes, args.max_g),
                determinants=check_determinants(),
                polynomials=check_polynomials(),
                limitation="All tests use integers. Congruence matrices are synthetic. "
                           "No asymptotic claim is inferred from these data.")
    text = json.dumps(data, indent=2)+"\n"
    print(text)
    if args.output:
        args.output.write_text(text, encoding="utf-8")
