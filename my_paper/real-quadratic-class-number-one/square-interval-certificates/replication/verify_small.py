"""Finite part of the square-interval test, n=2..63. Python 3.10+, standard library.

For each split rational prime up to the real quadratic Minkowski bound,
exhibit a generator by walking forward from the principal ideal. Its norm
is checked by integer multiplication. The proof of sufficiency does not
require any assertion about class group computations or continued fractions.
"""
import argparse
import csv
from math import isqrt
from pathlib import Path

SMALL = (5, 13, 17, 29, 37, 53, 73, 89, 101, 137, 149, 173, 197, 233, 269, 293,
         337, 373, 409, 449, 509, 541, 593, 641, 677, 757, 797, 853, 929, 977,
         1033, 1097, 1181, 1237, 1301, 1381, 1453, 1549, 1609, 1693, 1777,
         1861, 1949, 2053, 2129, 2221, 2309, 2417, 2521, 2609, 2729, 2833,
         2953, 3037, 3169, 3257, 3373, 3517, 3613, 3733, 3853, 3989)


def require(condition, reason):
    if not condition:
        raise ArithmeticError(reason)


def isprime(v):
    return v >= 2 and all(v % j != 0 for j in range(2, isqrt(v)+1))


def generate():
    require(len(SMALL) == 62, "number of small rows")
    for n, D in enumerate(SMALL, 2):
        require(n*n < D < (n+1)**2 and isprime(D) and D % 4 == 1, (n, D))
        split = {q for q in range(2, n//2+1) if isprime(q) and
                 (D % 8 == 1 if q == 2 else pow(D, q//2, q) == 1)}
        a, b, x, z = 1, n if n % 2 else n-1, 2, 0
        yield n, D, 1, x, z
        for _ in range(2000):
            if not split:
                break
            b = 2*a*((n+b)//(2*a))-b
            x0, z0 = b*x+D*z, x+b*z
            require(x0 % (2*a) == z0 % (2*a) == 0, (n, a))
            x, z = x0//(2*a), z0//(2*a)
            a = (D-b*b)//(4*a)
            if a in split:
                require((x-z) % 2 == 0 and abs(x*x-D*z*z) == 4*a, (D, a))
                split.remove(a)
                yield n, D, a, x, z
        require(not split, (D, split))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, help="optional table of integer witnesses")
    args = parser.parse_args()
    data = list(generate())
    if args.output:
        with args.output.open("w", encoding="ascii", newline="") as f:
            writer = csv.writer(f, lineterminator="\n")
            writer.writerow(["n", "D", "q", "x", "z"])
            writer.writerows(data)
    print("Verified 62 intervals, 2 <= n <= 63, with",len(data)-62,"prime norm witnesses.")
