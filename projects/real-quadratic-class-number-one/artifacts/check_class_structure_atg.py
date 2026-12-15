"""Exact finite checks for the four structural results in the note."""
from fractions import Fraction
from math import acosh, asin, isqrt, pi, sqrt


def reduced_states(p):
    r = isqrt(p)
    states = []
    for b in range(1, r + 1):
        for a in range(1, r + 1):
            if r - b < 2*a < r + b and (p - b*b) % (4*a) == 0:
                states.append((a, b))
    return sorted(states)


def cf_step(p, state):
    a, b = state
    k = (isqrt(p) + b) // (2*a)
    b1 = 2*a*k - b
    a1, rem = divmod(p - b1*b1, 4*a)
    assert rem == 0 and a1 > 0
    return a1, b1


def cf_cycles(p):
    states = reduced_states(p)
    remaining = set(states)
    cycles = []
    while remaining:
        start = min(remaining)
        cycle = []
        x = start
        while True:
            assert x in remaining
            remaining.remove(x)
            cycle.append(x)
            x = cf_step(p, x)
            if x == start:
                break
        cycles.append(cycle)
    return states, cycles


def dyadic_single_cycle(n):
    B = (n - 1).bit_length()
    numerator = (2**B + n//2) // n
    z = Fraction(numerator, 2**B)
    error = abs(Fraction(1) - n*z)
    assert error <= Fraction(1, 2)
    return B, z, error


def main():
    states, cycles = cf_cycles(229)
    expected_states = sorted([
        (1, 15), (3, 11), (5, 13), (9, 7),
        (3, 13), (9, 11), (5, 7),
    ])
    expected_cycles = [
        [(1, 15)],
        [(3, 11), (5, 13), (9, 7)],
        [(3, 13), (9, 11), (5, 7)],
    ]
    assert states == expected_states
    assert cycles == expected_cycles

    # The ideal generator omega=(11+sqrt(229))/2 has polynomial
    # X^2 - 11X - 27, which splits as X(X+1) modulo 3.
    assert (11*11 + 4*27) == 229
    assert (71*71 - 3) % 229 == 0

    # A putative element of norm +/-3, after unit reduction, has
    # y in {-1,0,1}; none of x^2 in these sets is a square.
    forbidden = {12, 241, 217, -12}
    assert all(x not in {k*k for k in range(20)} for x in forbidden)

    for p, h_expected in [(5, 1), (13, 1), (17, 1), (229, 3), (233, 1)]:
        _, c = cf_cycles(p)
        assert len(c) == h_expected
        if h_expected == 1:
            n = sum(len(cycle) for cycle in c)
            B, z, err = dyadic_single_cycle(n)
            print(f"p={p}: h=1, n={n}, B={B}, rounded={z}, "
                  f"operator-error={err}")

    s = 6/pi**2 * (2/7*acosh(7/2) + asin(2/7))
    assert s > 0.5104
    print(f"s(1/7)={s:.10f}; D=229 cycles={cycles}; local checks passed")


if __name__ == "__main__":
    main()
