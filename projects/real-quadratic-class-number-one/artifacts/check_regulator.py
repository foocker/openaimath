"""Compare a short character sum with ordinary class numbers. Python 3.10+."""
from fractions import Fraction
from math import isqrt
from sys import argv


def fundamental_discriminants(bound):
    squarefree = bytearray([1]) * (bound + 1)
    for k in range(2, isqrt(bound) + 1):
        for n in range(k*k, bound + 1, k*k):
            squarefree[n] = 0
    for d in range(2, bound + 1):
        if squarefree[d]:
            D = d if d % 4 == 1 else 4*d
            if D <= bound:
                yield D


def ordinary_classes(D):
    """Count GL(2,Z) cycles of reduced quadratic irrationals of discriminant D."""
    root = isqrt(D)
    states = set()
    for b in range(2 - D % 2, root + 1, 2):
        num = (D - b*b) // 4
        # sqrt(D)-b < 2a < sqrt(D)+b, and a divides num.
        for a in range((root - b)//2 + 1, (root + b)//2 + 1):
            if num % a == 0:
                states.add((a, b))

    units = set()
    h = 0
    while states:
        start = a, b = next(iter(states))
        h += 1
        u, v, w, z, det = 1, 0, 0, 1, 1
        while True:
            states.remove((a, b))
            k = (root + b) // (2*a)
            # Multiply the period matrix by [[k,1],[1,0]].
            u, v, w, z = k*u+v, u, k*w+z, w
            det = -det
            b = 2*a*k - b
            a, remainder = divmod(D - b*b, 4*a)
            assert remainder == 0
            if (a, b) == start:
                break
        units.add((u+z, det))
    assert len(units) == 1, (D, units)
    return h, units.pop()


def odd_mobius_terms(Y):
    """For odd squarefree n, retain its prime factors and mu(n)/n."""
    for n in range(1, Y + 1, 2):
        factors = []
        r = n
        for q in range(3, isqrt(n) + 1, 2):
            if r % q == 0:
                r //= q
                if r % q == 0:
                    break
                factors.append(q)
        else:
            if r > 1:
                factors.append(r)
            yield factors, Fraction((-1)**len(factors), n)


def test(D, unit, terms):
    # Euler's criterion for the odd part of the Kronecker character.
    M = Fraction(0)
    for factors, value in terms:
        for q in factors:
            sign = pow(D, (q-1)//2, q)
            if sign == 0:
                break
            if sign == q-1:
                value = -value
        else:
            M += value
    if M <= 0:
        return False

    chi2 = 0 if D % 2 == 0 else (1 if D % 8 == 1 else -1)
    trace, norm = unit
    scale = 10**12
    root = isqrt(D * scale**2)
    # 0.693147180559 < log(2) < 0.693147180560.
    # For even k the trace T = epsilon^k + epsilon^(-k), so T-1 < epsilon^k < T.
    k = 1
    while k <= 65536:
        trace, norm = trace**2 - 2*norm, 1
        k *= 2
        bits = (trace-1).bit_length()
        factor = (2-chi2)*M/k
        if factor * (bits-1)*693147180559 > Fraction(3*(root+1), 4):
            return True
        if factor * bits*693147180560 < Fraction(3*root, 4):
            return False
    raise ArithmeticError(f"Threshold not separated for D={D}")


def run(X):
    terms = list(odd_mobius_terms(isqrt(X)))
    total = ones = passed = 0
    errors = []
    for D in fundamental_discriminants(2*X):
        if D <= X:
            continue
        h, unit = ordinary_classes(D)
        hit = test(D, unit, terms)
        total += 1
        ones += h == 1
        passed += hit
        if hit != (h == 1):
            errors.append((D, h))
    print(f"X={X}, Y={isqrt(X)}, fields={total}, h=1: {ones}, "
          f"test positive: {passed}, disagreements: {len(errors)}, examples: {errors[:5]}")


if __name__ == "__main__":
    for D, expected in [(5, 1), (8, 1), (12, 1), (40, 2), (229, 3)]:
        assert ordinary_classes(D)[0] == expected
    for bound in (map(int, argv[1:]) if len(argv) > 1 else (1024, 4096, 16384)):
        run(bound)
