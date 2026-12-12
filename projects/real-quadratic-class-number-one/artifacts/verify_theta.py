"""Certify real quadratic ordinary class numbers using Arb and one principal cycle.

Run with Python 3.10+ and python-flint. Without arguments check the three
intervals in the regulator note. Pass a fundamental discriminant to check
one field, or --through B to cross-check all fundamental discriminants <= B.
"""
from argparse import ArgumentParser
from math import isqrt

from flint import arb, ctx, fmpz

from check_regulator import fundamental_discriminants, ordinary_classes


def is_fundamental(D):
    if D < 5:
        return False
    if D % 4 == 1:
        return bool(fmpz(D).moebius_mu())
    return D % 16 in (8, 12) and bool(fmpz(D // 4).moebius_mu())


def principal_regulator(D):
    """Log of the unit given by the shortest period, of either norm."""
    r = isqrt(D)
    a = 1
    b = r - ((r - D) % 2)
    start = a, b
    root = arb(D).sqrt()
    regulator = arb(0)
    while True:
        regulator += ((root + b) / (2*a)).log()
        k = (r + b) // (2*a)
        b = 2*a*k - b
        a, rem = divmod(D-b*b, 4*a)
        if rem or a <= 0:
            raise ArithmeticError("Invalid principal complete quotient")
        if (a, b) == start:
            return regulator


def kronecker(D, n):
    """Kronecker symbol (D/n), n positive."""
    v = (n & -n).bit_length() - 1
    if v and D % 2 == 0:
        return 0
    sign = -1 if v % 2 and D % 8 in (3, 5) else 1
    return sign * int(fmpz(D).jacobi(n >> v))


def certified_class_number(D):
    if not is_fundamental(D):
        raise ValueError("Expected a positive fundamental discriminant > 1")
    for bits in (80, 160, 320):
        with ctx.workprec(bits):
            pi = arb.pi()
            root = arb(D).sqrt()
            R = principal_regulator(D)
            cutoff = (D * arb(D).log() / pi).sqrt().ceil().unique_fmpz()
            if cutoff is None:
                continue
            N = int(cutoff)
            total = arb(0)
            for n in range(1, N+1):
                sign = kronecker(D, n)
                if sign:
                    t = pi * (n*n) / D
                    total += sign * (root * t.sqrt().erfc() / n - (-t).ei())
            # The omitted terms of sqrt(D)*L(1,chi_D) are bounded in absolute
            # value by 1/(pi*N*log D). Include this radius before dividing.
            enclosure = (total + arb(0, 1 / (pi*N*arb(D).log()))) / (2*R)
            value = enclosure.unique_fmpz()
            if value is not None and value >= 1:
                return int(value), N
    raise ArithmeticError(f"No unique integer certified at D={D}")


def cross_check(start, end):
    count = ones = 0
    for D in fundamental_discriminants(end):
        if D <= start:
            continue
        actual, _ = certified_class_number(D)
        expected, _ = ordinary_classes(D)
        if actual != expected:
            raise ArithmeticError(f"D={D}: theta={actual}, cycles={expected}")
        count += 1
        ones += actual == 1
    print(f"{start} < D <= {end}: {count} matched, {ones} class number one", flush=True)


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    options = parser.add_mutually_exclusive_group()
    options.add_argument("D", type=int, nargs="?")
    options.add_argument("--through", type=int, metavar="B")
    args = parser.parse_args()
    if args.D is not None:
        h, N = certified_class_number(args.D)
        print(f"D={args.D}: h={h}, cutoff={N}")
    elif args.through is not None:
        if args.through < 5:
            parser.error("B must be at least 5")
        cross_check(0, args.through)
    else:
        for X in (1024, 4096, 16384):
            cross_check(X, 2*X)
