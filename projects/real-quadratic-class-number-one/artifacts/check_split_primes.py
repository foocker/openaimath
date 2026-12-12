"""Check the parity and principal-prime criteria. Python 3.10+ and python-flint.

The default run checks parity up to D=32768 and counts every prime in
(log(X)^8, 2*log(X)^8] for each odd-class-number candidate up to X=512.
"""
from argparse import ArgumentParser
from math import isqrt

from flint import arb, ctx, fmpz

from check_regulator import fundamental_discriminants, ordinary_classes


def has_positive_factorization(D, discriminants):
    return any(d in discriminants and D % d == 0 and D // d in discriminants
               for d in range(5, isqrt(D) + 1))


def prime_interval(X):
    with ctx.workprec(128):
        y = arb(X).log()**8
        bounds = [v.floor().unique_fmpz() for v in (y, 2*y)]
        if None in bounds:
            raise ArithmeticError("Could not certify prime interval endpoints")
        low, high = map(int, bounds)
    sieve = bytearray([1]) * (high + 1)
    for p in range(2, isqrt(high) + 1):
        if sieve[p]:
            sieve[p*p::p] = bytes((high - p*p)//p + 1)
    return low, high, [p for p in range(low + 1, high + 1) if sieve[p]]


def step(D, r, a, b):
    # One step of the continued fraction for (sqrt(D)+b)/(2*a).
    # If a is negative we need ceil(sqrt(D)) instead of floor(sqrt(D)).
    k = (r + (a < 0) + b) // (2*a)
    b = 2*a*k - b
    a, rem = divmod(D - b*b, 4*a)
    if rem or not a:
        raise ArithmeticError("Invalid ideal basis")
    return a, b


def principal_cycle(D, r):
    a, b = start = (1, r - ((r-D) % 2))
    cycle = {start}
    while True:
        a, b = step(D, r, a, b)
        if (a, b) == start:
            return cycle
        cycle.add((a, b))


def is_principal(D, r, cycle, p, b):
    # The ideal has basis p and (b+sqrt(D))/2. Both roots give the same test.
    a = p
    if (b-D) % 2:
        b += p
    while not (0 < b <= r and r-b < 2*a <= r+b):
        a, b = step(D, r, a, b)
    return (a, b) in cycle


def count_primes(D, primes):
    r, d = isqrt(D), fmpz(D)
    cycle = principal_cycle(D, r)
    split = principal = 0
    for p in primes:
        if d.jacobi(p) != 1:
            continue
        b = int(d.sqrtmod(p))
        split += 1
        hit = is_principal(D, r, cycle, p, b)
        if split <= 20 and hit != is_principal(D, r, cycle, p, -b):
            raise ArithmeticError(f"Conjugate ideals disagree for {D=}, {p=}")
        principal += hit
    return split, principal


def check(bound, X):
    fields = set(fundamental_discriminants(bound))
    low, high, primes = prime_interval(X)
    print(f"{X=}, {low} < p <= {high}, {len(primes)} primes", flush=True)
    odd = ones = tested = false_positives = false_negatives = 0
    for D in sorted(fields):
        h, _ = ordinary_classes(D)
        even = has_positive_factorization(D, fields)
        if even != (h % 2 == 0):
            raise ArithmeticError(f"Parity disagreement for {D=}, {h=}")
        odd += not even
        ones += h == 1
        if D > X or even:
            continue
        tested += 1
        split, principal = count_primes(D, primes)
        if h == 1 and split != principal:
            raise ArithmeticError(f"Nonprincipal prime in class number one for {D=}")
        passed = 2*principal > split
        false_positives += passed and h != 1
        false_negatives += not passed and h == 1
        if h > 1 or not split:
            print(f"{D=}, {h=}, {split=}, {principal=}, {passed=}", flush=True)
    print(f"Parity through {bound}: {len(fields)} matched, {odd=}, {ones=}")
    print(f"Majority through {X}: {tested=}, {false_positives=}, {false_negatives=}")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--through", type=int, default=32768, metavar="B")
    parser.add_argument("--X", type=int, default=512)
    args = parser.parse_args()
    if not 5 <= args.X <= args.through:
        parser.error("Require 5 <= X <= B")
    check(args.through, args.X)
