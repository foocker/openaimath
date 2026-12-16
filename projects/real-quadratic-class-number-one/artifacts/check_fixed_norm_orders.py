"""Finite tests for signed fixed norms, conductors and prime supports.

Tests use exact integer arithmetic and symbolic identities. They exercise
individual steps and do not test the asymptotic exceptional-set estimates.
"""
from __future__ import annotations
import argparse
from collections import Counter, defaultdict
from itertools import product
import json
from math import gcd, isqrt
from pathlib import Path

from check_logarithmic_coverage import smallest_prime_factors
from check_small_prime_subgroups import SmallPrimeSubgroups
from check_nonsquare_norms import conjugate, compare


def field_of_order(t, g, spf):
    D = t*t - 4*g
    n, f = D, 1
    while n > 1:
        p, e = spf[n], 0
        while n % p == 0:
            n //= p
            e += 1
        f *= p**(e//2)
    d = D//(f*f)
    if d % 4 != 1:
        f //= 2
    Delta = D//(f*f)
    assert Delta % 4 in (0, 1) and D == f*f*Delta
    return Delta, f


def norm(t, g, w):
    a, b = w
    return a*a+t*a*b+g*b*b


def multiply(t, g, x, y):
    a, b = x
    c, d = y
    return a*c-g*b*d, a*d+b*c+t*b*d


def reduce_height(t, g, w, stats):
    m = norm(t, g, w)
    assert m
    if compare(w, t) > 0:
        w = conjugate(t, w)
    j, x = 0, w
    while compare(x, t) < 0:
        j += 1
        x = -g*x[1], x[0]+t*x[1]
        assert j <= 100000
    a, b = x
    c = gcd(a, b)
    assert m % c == 0 and norm(t, g, x) == m*g**j
    assert abs(a*b)*t <= 8*abs(m*g**j)
    assert max(a*a,b*b) <= 8*abs(m*g**j)
    assert norm(t, g, (a//c, b//c))*c*c == m*g**j
    stats["reductions"] += 1
    stats["negative_norm_input"] += m < 0
    stats["nontrivial_content"] += c > 1
    stats["max_j"] = max(j, stats["max_j"])
    return a,b


def check_fields(T):
    spf = smallest_prime_factors((2*T)**2 + 4*30)
    stats = Counter()
    totals, by_g = Counter(), {}
    for g in (-30, -15, -12, -6, -5, -4, -3, -2,
              2, 3, 4, 5, 6, 12, 15, 30):
        per_d = Counter()
        for t in range(T+1, 2*T+1):
            if gcd(t, g) != 1:
                continue
            Delta, f = field_of_order(t, g, spf)
            K = SmallPrimeSubgroups(Delta)
            per_d[Delta] += 1
            stats["fields_with_multiplicity"] += 1
            stats["maximal_order"] += f == 1
            stats["nonmaximal_order"] += f != 1
            stats["even_class_number"] += not K.h % 2
            stats["negative_generator_norm"] += g < 0
            stats["max_conductor"] = max(stats["max_conductor"], f)
            x, s = K.unit_trace, K.unit_norm
            y = isqrt((x*x-4*s)//Delta)
            assert x*x-Delta*y*y == 4*s
            # Write f*epsilon in the order basis 1,gamma.
            a, r = divmod(f*x-t*y, 2)
            assert r == 0
            w = a, y
            assert norm(t, g, w) == s*f*f
            assert all(reduce_height(t, g, w, stats))
            # Multiply by powers of gamma, conjugates and rational scalars.
            for z in ((0, 1), (t, -1), (1, 2), (4, 0)):
                v = multiply(t, g, w, z)
                assert norm(t, g, v) == norm(t, g, w)*norm(t, g, z)
                reduce_height(t, g, v, stats)
            totals[K.h] += 1
        assert max(per_d.values()) <= 3*sum(g % b == 0 for b in range(1, abs(g)+1))
        by_g[g] = dict(fields=len(per_d), parameters=sum(per_d.values()),
                       largest_multiplicity=max(per_d.values()))
    return dict(T=T, **stats, by_norm=by_g, h_histogram=dict(sorted(totals.items())))


def check_curves():
    from sympy import Poly, Symbol, resultant
    x = Symbol("x")
    stats = Counter()
    seq = [Poly(c0+c1*x, x) for c0, c1 in product(range(-3,4), repeat=2)
           if c0 or c1]
    for F,G in product(seq, repeat=2):
        if F.gcd(G).degree() > 0:
            continue
        if F.degree() == 0:
            R = abs(int(F.LC()))
        elif G.degree() == 0:
            R = abs(int(G.LC()))
        else:
            R = abs(int(resultant(F,G,x)))
        assert R
        for g in (-6, -2, 2, 4, 15):
            P = G*G-Poly(x,x)*F*G+g*F*F
            assert not P.is_zero
            if P.degree() == 0:
                # Form G(z+g/z)-z F(z+g/z) as a Laurent polynomial.
                coeff = Counter()
                for (j,), v in G.terms():
                    if j == 1:
                        coeff[1] += int(v)
                        coeff[-1] += int(v)*g
                    else:
                        coeff[0] += int(v)
                for (j,), v in F.terms():
                    if j == 1:
                        coeff[2] -= int(v)
                        coeff[0] -= int(v)*g
                    else:
                        coeff[1] -= int(v)
                assert sum(bool(v) for v in coeff.values()) == 1
                stats["constant_norm_curves"] += 1
            else:
                stats["nonconstant_curves"] += 1
            for t in (17, 103, 802, 10393):
                f, h = int(F.eval(t)), int(G.eval(t))
                w = gcd(f, h)
                assert w and R % w == 0
                C = norm(t, g, (-h//w, f//w))
                assert C and C*w*w == int(P.eval(t))
                stats["resultant_and_norm_checks"] += 1
    return dict(stats)


def check_local_roots():
    """A separate test with split polynomials and repeated integral roots.
    Fractional roots of x^e-p^r at p when 0<r<e exercise the ceiling rule.
    """
    from fractions import Fraction
    from check_nonsquare_norms import valuation
    stats = Counter()
    for p in (2,3,5,7,11):
        for e in range(2, 8):
            for r in range(1, e):
                residues = defaultdict(set)
                for u in range(-103, 104):
                    if not u:
                        v = Fraction(r, e)
                    else:
                        v = min(valuation(u, p), Fraction(r, e))
                    m = -(-v.numerator // v.denominator)
                    actual = valuation(u**e - p**r, p)
                    assert e*v == actual and m*e >= actual and m <= actual+1
                    for k in range(1, m+1):
                        residues[k].add(u % (p**k))
                    stats["fractional_root_valuations"] += 1
                assert all(len(v) <= 1 for v in residues.values())
        for roots in ((-3, 3, 3, 3, 13), (0, 1, 2, 2, p, p*p, 2*p*p)):
            residues = defaultdict(set)
            for u in range(-103, 104):
                if u in roots:
                    continue
                val, V = 0, 1
                for j, a in enumerate(roots):
                    m = valuation(u-a, p)
                    val += m
                    V *= u-a
                    for k in range(1, m+1):
                        residues[j,k].add(u % p**k)
                assert valuation(V,p) == val
                stats["integral_root_valuations"] += 1
            assert all(len(v) <= 1 for v in residues.values())
    return dict(stats)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--T", type=int, default=512)
    ap.add_argument("--output", type=Path)
    args = ap.parse_args()
    if not __debug__ or args.T < 128:
        raise RuntimeError("Need assertions and a dyadic lower endpoint of at least 128")
    data = dict(orders=check_fields(args.T), support=check_curves(),
                valuations=check_local_roots(),
                limitation="Exact finite examples only. They do not bound the asymptotic exceptional set.")
    txt = json.dumps(data, indent=2)+"\n"
    print(txt)
    if args.output:
        args.output.write_text(txt, encoding="utf-8")
