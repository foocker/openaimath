"""Check the two finite examples in two-prime-euler-products.tex.

From the repository root, with Python 3.10+ and python-flint, run
python -B projects/real-quadratic-class-number-one/artifacts/check_two_prime_examples.py
"""
from math import isqrt

from flint import fmpz

from check_regulator import ordinary_classes
from check_split_primes import is_principal, principal_cycle
from verify_theta import certified_class_number


def check(p, b, n, expected_d, expected_h, witness):
    delta, rem = divmod(p - 5 * p**n, b)
    t = b + delta
    d = t*t - 4*p
    if rem or d != expected_d or d % 8 != 5 or not fmpz(d).is_prime():
        raise ArithmeticError(f"Unexpected discriminant for {p=}, {b=}, {n=}")
    # theta = (t+sqrt(d))/2 and theta-b have the displayed norms.
    if (t*t - d != 4*p or (t-2*b)**2 - d != 20*p**n
            or t % p == 0 or (t-2*b) % 5 == 0):
        raise ArithmeticError(f"Norm or trace mismatch at {d=}")
    r = isqrt(d)
    cycle = principal_cycle(d, r)
    for q, expected in [(p, True), (5, True), (witness, False)]:
        if not fmpz(q).is_prime() or fmpz(d).jacobi(q) != 1:
            raise ArithmeticError(f"Expected a split prime at {d=}, {q=}")
        root = int(fmpz(d).sqrtmod(q))
        for s in (root, -root):
            if is_principal(d, r, cycle, q, s) != expected:
                raise ArithmeticError(f"Unexpected ideal class at {d=}, {q=}")
    cycles, _ = ordinary_classes(d)
    theta, cutoff = certified_class_number(d)
    if cycles != theta or cycles != expected_h:
        raise ArithmeticError(f"Class-number mismatch for {d=}, {cycles=}, {theta=}")
    print(f"D={d}  t={t}  principal=5,{p}  nonprincipal={witness}  "
          f"cycles={cycles}  theta={theta}  cutoff={cutoff}")


if __name__ == "__main__":
    check(59, 21, 2, 647789, 3, 7)
    check(227, 189, 2, 1375021, 5, 3)
