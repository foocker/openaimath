"""Exact checks for the genus dictionary, adjacent walks and deleted prime sets.

The arithmetic part uses the project's ordinary class labels. The comparison
on split primes is independent of the construction of the quotient G/G^2.
No finite test estimates the exceptional set in an asymptotic theorem.
"""
from __future__ import annotations
import argparse
from collections import Counter
from itertools import product
from math import isqrt
from pathlib import Path
import json

from check_logarithmic_coverage import smallest_prime_factors, square_root_mod_prime
from check_small_prime_subgroups import SmallPrimeSubgroups
from check_small_ideal_products import convolution, multiplication_table
from check_regulator import fundamental_discriminants


def quadratic_characters(field, table):
    """Construct binary coordinates on the quotient by squares."""
    coord = {table[g][g]: 0 for g in range(field.h)}
    bit = 1
    for g in range(field.h):
        if g in coord:
            continue
        coset = {table[g][a]: v | bit for a, v in coord.items()}
        assert len(coset) == len(coord) and not (coord.keys() & coset.keys())
        coord.update(coset)
        bit *= 2
    assert all(coord[table[a][b]] == coord[a] ^ coord[b]
               for a in range(field.h) for b in range(field.h))
    return [tuple((-1)**((mask & coord[g]).bit_count()) for g in range(field.h))
            for mask in range(1, bit)]


def legendre(d, q):
    value = pow(d, (q-1)//2, q)
    return -1 if value == q-1 else value


def check_fields(bound, prime_bound):
    fundamental = set(fundamental_discriminants(bound))
    spf = smallest_prime_factors(prime_bound)
    primes = [q for q in range(3, prime_bound+1, 2) if spf[q] == q]
    stats = Counter()
    examples = []
    ranks = Counter()
    for D in sorted(fundamental):
        stats['fields'] += 1
        field = SmallPrimeSubgroups(D)
        factorizations = [(d, D//d) for d in range(5, isqrt(D)+1)
                          if d in fundamental and D % d == 0 and D//d in fundamental]
        assert bool(factorizations) == (field.h % 2 == 0)
        if not factorizations:
            continue
        stats['even_class_number_fields'] += 1
        table = multiplication_table(field)
        chars = quadratic_characters(field, table)
        assert len(chars) == len(factorizations)
        stats['nontrivial_quadratic_characters'] += len(chars)
        ranks[(len(chars)+1).bit_length()-1] += 1
        split = []
        for q in primes:
            if legendre(D, q) != 1:
                continue
            root = square_root_mod_prime(D, q)
            if (root-D) % 2:
                root += q
            g, gi = field.reduce_label(q, root), field.reduce_label(q, -root)
            assert table[g][gi] == field.identity
            split.append((q, g))
        observed = Counter(tuple(chi[g] for q, g in split) for chi in chars)
        predicted = Counter()
        for d, e in factorizations:
            pattern = tuple(legendre(d, q) for q, g in split)
            assert pattern == tuple(legendre(e, q) for q, g in split)
            predicted[pattern] += 1
        assert predicted == observed, (D, observed, predicted)
        stats['split_rational_prime_occurrences'] += len(split)
        stats['genus_prime_comparisons'] += len(split) * len(chars)
        stats['fields_with_separated_nontrivial_patterns'] += len(observed) == len(chars)
        if len(chars) >= 7 and len(examples) < 5:
            examples.append(dict(D=D, h=field.h, factorizations=factorizations,
                                 split_primes=len(split), signatures=len(observed)))
    return dict(bound=bound, odd_primes_through=prime_bound, **stats,
                two_rank_histogram=dict(sorted(ranks.items())), examples=examples)


def check_walks():
    """Uniform source tilted by a negative quadratic coefficient -a/b."""
    stats = Counter()
    for h in range(2, 25, 2):
        table = [[(i+j) % h for j in range(h)] for i in range(h)]
        for b in range(1, 12):
            for a in range(b+1):
                counts = [b-(-1)**g*a for g in range(h)]
                total = sum(counts)
                pairs = convolution(counts, counts, table)
                step = [total*counts[i]+pairs[i] for i in range(h)]
                mu_power = counts
                pi_power = step
                for k in range(1, 7):
                    next_power = convolution(mu_power, counts, table)
                    adjacent = [a*total*mu_power[g]+b*next_power[g] for g in range(h)]
                    assert all(h*n == sum(adjacent) for n in adjacent)
                    denom = sum(pi_power)
                    assert all(8**k * abs(h*n-denom) <= denom for n in pi_power)
                    stats['adjacent_walk_point_checks'] += h
                    stats['averaged_walk_point_checks'] += h
                    mu_power = next_power
                    pi_power = convolution(pi_power, step, table)
    return dict(stats)


def check_deletions():
    """Enumerate retained sets and arbitrary orientations in a uniform model."""
    stats = Counter()
    maxima = {}
    for h in range(2, 18):
        least = next(p for p in range(2, h+1) if h % p == 0)
        worst = 0
        # Each pair {g,-g} represents one rational prime of weight two.
        # The singleton orbits have weight one. Choices only select classes.
        orbits = [sorted({g, (-g) % h}) for g in range(h//2+1)]
        assert sum(map(len, orbits)) == h
        for retained in product(*([[None]+orb for orb in orbits])):
            mass = sum(len(orb) for orb, g in zip(orbits, retained) if g is not None)
            if mass*least <= h:
                continue
            steps = set(retained) - {None}
            reached = {0}
            length = 0
            while len(reached) < h:
                larger = reached | {(a+b) % h for a in reached for b in steps}
                assert len(larger) > len(reached), (h, steps)
                reached = larger
                length += 1
            worst = max(worst, length)
            stats['oriented_subsets_above_threshold'] += 1
        maxima[h] = worst
        subgroup = set(range(0, h, least))
        assert len(subgroup)*least == h and len(subgroup) < h
        assert all((a+b) % h in subgroup for a in subgroup for b in subgroup)
        stats['threshold_counterexamples'] += 1
    return dict(stats, maximum_directed_diameters=maxima)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--bound', type=int, default=100000)
    parser.add_argument('--prime-bound', type=int, default=251)
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    if not __debug__:
        raise RuntimeError('Assertions must be enabled')
    result = dict(fields=check_fields(args.bound, args.prime_bound),
                  walks=check_walks(), deletions=check_deletions(),
                  arithmetic='Exact integer checks, using project ordinary class labels',
                  limitation='Finite comparisons do not verify the asymptotic prime estimates.')
    data = json.dumps(result, indent=2) + '\n'
    print(data)
    if args.output:
        args.output.write_text(data, encoding='utf-8')
