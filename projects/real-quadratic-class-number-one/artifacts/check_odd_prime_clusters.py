"""Finite arithmetic and combinatorial checks for the prime-cluster paper.

All inequalities asserted below use integers, including the logarithmic
regulator bound. Decimal values in selected examples are for display only.
The numerical range cannot implement the full asymptotic sieve.
"""
from __future__ import annotations
import argparse
import json
from collections import Counter
from itertools import combinations
from math import gcd, log
from pathlib import Path
from random import Random

from check_logarithmic_coverage import smallest_prime_factors
from check_small_prime_subgroups import SmallPrimeSubgroups
from check_regulator import ordinary_classes


def check_bound(D, g, T):
    """Bound log_2(epsilon) from below by log_2(T-1).

    floor(2^j log_2 n) = bit_length(n^(2^j))-1 exactly.
    All logarithms in the paper cancel their change-of-base factors.
    """
    for j in (0, 2, 4, 6, 8, 10):
        k = 1 << j
        lo_R = pow(T-1, k).bit_length()-1
        lo_g = pow(g, k).bit_length()-1
        hi_D = pow(D, k).bit_length()
        if 4*lo_R*lo_g > (hi_D - 2*k)**2:
            return j
    raise ArithmeticError((D, g, T.bit_length()))


def prime_pairs(limit, gap, cross):
    spf = smallest_prime_factors(limit)
    stats, numbers, checks = Counter(), Counter(), Counter()
    examples = {}
    smallest_ratio = float("inf")
    for p in range(3, limit+1, 4):
        if spf[p] != p:
            continue
        for q in range(p+8, min(p+gap, limit)+1, 8):
            if spf[q] != q:
                continue
            D, g, t = p*q, (q-p)//4, (q+p)//2
            # In the integral basis 1, omega=(1+sqrt(D))/2,
            # gamma=(t+sqrt(D))/2. J=(g,gamma).
            # gamma^2=t*gamma-g^2, gcd(g,t)=1 proves J^2=(gamma).
            assert D % 8 == 1 and t*t-D == 4*g*g and t % 2 == 1
            assert gcd(t, g) == gcd(g, D) == 1
            field = SmallPrimeSubgroups(D)
            assert field.h % 2 and field.unit_norm == 1
            assert field.reduce_label(g, t) == field.identity
            assert field.reduce_label(g*g, t) == field.identity
            assert field.reduce_label(g, -t) == field.identity
            stats["pairs"] += 1
            stats["odd_class_number"] += 1
            stats["principal_square_roots"] += 1
            # Ascertain the square relation at the level of generators.
            # (epsilon + epsilon^-1)=T. A square root of gamma*epsilon
            # has integral trace of square Tr(gamma*epsilon) +/- 2g.
            T = field.unit_trace
            from math import isqrt
            u = isqrt((T*T - 4)//D)
            assert T*T - D*u*u == 4
            assert (t*T+D*u) % 2 == 0
            tr = (t*T + D*u)//2
            signs = []
            for sign in (-1, 1):
                sqx = tr + 2*sign*g
                sqy, rem = divmod(tr - 2*sign*g, D)
                if rem or sqx <= 0 or sqy <= 0:
                    continue
                x, y = isqrt(sqx), isqrt(sqy)
                if x*x == sqx and y*y == sqy:
                    assert x*x - D*y*y == 4*sign*g
                    assert 2*x*y == t*u+T and (x-y) % 2 == 0
                    assert (x - y*t) % (2*g) == 0
                    signs.append(sign)
            assert len(signs) == 1, (D, signs)
            stats["square_root_generator_norm_" +
                  ("positive" if signs[0] == 1 else "negative")] += 1
            checks[check_bound(D, g, T)] += 1
            numbers[field.h] += 1
            if D <= cross:
                h2, pair = ordinary_classes(D)
                assert (h2, pair) == (field.h, (T, 1))
                stats["second_class_number_implementation"] += 1
            ratio = field.R*log(g)/(log(D)/2 - log(2))**2
            sample = dict(p=p, q=q, D=D, g=g, h=field.h,
                          R_approx=field.R, ratio_approx=ratio,
                          square_root_norm=signs[0]*g,
                          unit_trace_bits=T.bit_length())
            if ratio < smallest_ratio:
                smallest_ratio = ratio
                examples["smallest_displayed_ratio"] = sample
            for key in ("largest_class_number", "largest_regulator"):
                which = "h" if key == "largest_class_number" else "R_approx"
                if key not in examples or examples[key][which] < sample[which]:
                    examples[key] = sample
    return dict(prime_limit=limit, maximum_gap=gap, cross_check_D=cross,
                **stats, h_histogram=dict(sorted(numbers.items())),
                precision_j_histogram=dict(sorted(checks.items())),
                examples=examples)


def hamming():
    """Exhaust all subsets in dimensions 1 through 4.

    For density m/2^d check agreements^2 <= 2d log(2^d/m).
    A rational lower sum for log x = 2*atanh((x-1)/(x+1))
    avoids floating point comparisons.
    """
    from fractions import Fraction
    lower = {}
    def lower_log(d, m):
        key = d, m
        if key not in lower:
            z = Fraction((1 << d)-m, (1 << d)+m)
            lower[key] = 2*sum(z**r/r for r in range(1, 42, 2))
        return lower[key]

    rng = Random(754326)
    checks = Counter()
    def check(d, A):
        agreements = d - max((u ^ v).bit_count() for u in A for v in A)
        assert agreements**2 <= 2*d*lower_log(d, len(A))
    for d in range(1, 5):
        vertices = range(1 << d)
        for m in range(1, (1 << d)+1):
            for A in combinations(vertices, m):
                check(d, A)
                checks["exhaustive_subsets"] += 1
    for d in (5, 7, 9, 11):
        for s in range(1, 5):
            M = 64*s*(1 << d)
            for _ in range(20):
                occ = [0]*(1 << d)
                for block in rng.sample(range(M), M//32+1):
                    occ[block//(64*s)] += 1
                good = [j for j, z in enumerate(occ) if z >= s]
                assert len(good)*64 > (1 << d)
                # A single witness suffices.
                for u in good:
                    if ((1 << d)-1) ^ u in good:
                        break
                else:
                    check(d, good)
                checks["random_block_configurations"] += 1
            # Put as many occupied blocks as possible on a small Hamming ball.
            needed = M//32+1-(1 << d)*(s-1)
            many = (needed+63*s)//(63*s+1)
            good = sorted(range(1 << d), key=int.bit_count)[:many]
            assert len(good)*64 > (1 << d)
            check(d, good)
            checks["concentrated_block_configurations"] += 1
    return dict(checks)


def signs_and_primes():
    """Small reproducible CRT example. Primality is tested independently."""
    shifts = (0, 24, 48, 72)
    labels = ((1, 1), (1, 1), (-1, -1), (-1, -1))
    modulus, b = 4, 3
    local = []
    for index, ell in enumerate((79, 83, 89, 97, 101)):
        allowed = []
        coord = index % 2
        for r in range(ell):
            if all(pow(r+h, (ell-1)//2, ell) == labels[j][coord] % ell
                   for j, h in enumerate(shifts)):
                allowed.append(r)
        assert allowed
        b += modulus * ((allowed[0]-b)*pow(modulus, -1, ell) % ell)
        modulus *= ell
        local.append(dict(ell=ell, choices=len(allowed), residue=allowed[0]))
    from sympy import isprime
    # SymPy isprime uses a deterministic test below 2^64.
    for m in range(1, 1000000):
        n = b + m*modulus
        ps = [n+h for h in shifts]
        assert max(ps) < 2**64
        if all(isprime(p) for p in ps):
            assert n % 4 == 3
            for p in ps[:2]:
                for q in ps[2:]:
                    assert all(pow(p*q, (x["ell"]-1)//2, x["ell"]) ==
                               x["ell"]-1 for x in local)
            return dict(modulus=modulus, residue=b, local=local,
                        translate=n, primes=ps, cross_products=4,
                        status="toy CRT example only, with no asymptotic claim")
    raise LookupError("No toy example within the search limit")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--limit", type=int, default=5000)
    parser.add_argument("--gap", type=int, default=256)
    parser.add_argument("--cross", type=int, default=300000)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    result = dict(arithmetic=prime_pairs(args.limit, args.gap, args.cross),
                  cube=hamming(), example=signs_and_primes(),
                  limitation="Finite arithmetic and combinatorial checks only. "
                  "Regulator comparisons use exact integers. Decimals are illustrative.")
    data = json.dumps(result, indent=2) + "\n"
    print(data)
    if args.output:
        args.output.write_text(data, encoding="utf-8")
