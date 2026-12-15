"""Finite arithmetic checks for the two December 15 local ideal drafts.

Run python -B projects/real-quadratic-class-number-one/artifacts/check_local_ideals.py
from the repository root with Python 3.10+ and python-flint. No floating point
arithmetic is used. These checks do not test asymptotic laws or Vojta's inequality.
"""
from collections import Counter
from fractions import Fraction
from itertools import product
from math import gcd, isqrt
from random import Random

from flint import fmpz


def require(ok, context):
    if not ok:
        raise ArithmeticError(context)


def sign(a, b, p):
    """Sign of a+b*sqrt(p), for positive nonsquare p."""
    if b < 0:
        return -sign(-a, -b, p)
    if b == 0:
        return (a > 0) - (a < 0)
    return 1 if a >= 0 or p*b*b > a*a else -1


def in_window(p, a, q, threshold):
    """alpha=(a+q*sqrt(p))/2, b=1/24, norm at most sqrt(p)/threshold."""
    if (a-q) % 2 or gcd((a-q)//2, q) != 1:
        return False
    norm = abs(a*a-p*q*q)//4
    if norm*norm*threshold**2 > p:
        return False
    # sqrt(p) < alpha^2/|N| <= p^(7/12). Raise the upper test to power 12.
    if sign(a*a+q*q*p, 2*a*q-4*norm, p) <= 0:
        return False
    x, y = 1, 0
    for _ in range(24):
        x, y = a*x+p*q*y, a*y+q*x
    return sign(x-(4*norm)**12*p**7, y, p) <= 0


def direct(p, limit, threshold):
    matches = set()
    for q in range(1, limit+1):
        s = isqrt(p*q*q)
        # In the segment |bar(alpha)| <= 1/sqrt(threshold).
        for a in range(s-1, s+3):
            if in_window(p, a, q, threshold):
                matches.add((a, q))
    return matches


def via_fractions(p, limit, threshold):
    matches = set()
    s = isqrt(p)
    base = 2*((s-1)//2)+1
    num, den = -base, 2
    k0, k1, q0, q1 = 0, 1, 1, 0
    while True:
        digit = (s+num)//den
        k0, k1 = k1, digit*k1+k0
        q0, q1 = q1, digit*q1+q0
        if q1 > limit:
            return matches
        a = base*q1+2*k1
        if in_window(p, a, q1, threshold):
            matches.add((a, q1))
        num = digit*den-num
        den, rem = divmod(p-num*num, den)
        require(den > 0 and not rem, (p, num, den))


def next_prime_one(n):
    p = n+(1-n) % 4
    while not fmpz(p).is_prime():
        p += 4
    return p


def compare(p, limit, threshold):
    require(p <= limit**24 and threshold >= 4, (p, limit))
    # q <= (1+1/sqrt(p))*p^(1/24)/sqrt(threshold) <= limit.
    lhs = direct(p, limit, threshold)
    rhs = via_fractions(p, limit, threshold)
    require(lhs == rhs, (p, threshold, lhs, rhs))
    return lhs


def strip_check():
    """Check stripping and trace/norm recovery with signed discriminants.

    Store x+y*w as (x,y), w=(e+sqrt(delta))/2 where e=delta mod 2.
    """
    total = 0
    for delta in (-3, -4, -7, -8, -15, -20, 5, 8, 12, 13, 17, 21, 24, 29):
        e = delta % 2
        d = (delta-e)//4

        def multiply(a, b):
            x, y = a
            z, w = b
            return x*z+d*y*w, x*w+y*z+e*y*w

        def conjugate(a):
            x, y = a
            return x+e*y, -y

        def norm(a):
            return multiply(a, conjugate(a))[0]

        # Use distinct absolute norms to avoid counting associates twice.
        reps = {}
        for y in range(1, 10):
            for x in range(-12, 13):
                n = abs(norm((x, y)))
                if n > 1 and gcd(2*x+e*y, n) == 1:
                    reps.setdefault(n, (x, y))
        for m in (1, 2, 3, 5):
            for anchor in sorted(reps)[:5]:
                seen = set()
                for n, alpha in reps.items():
                    if n == anchor:
                        continue
                    product = multiply(alpha, conjugate(reps[anchor]))
                    a = (1, 0)
                    for _ in range(m):
                        a = multiply(a, product)
                    common = gcd(*a)
                    beta = a[0]//common, a[1]//common
                    u, v, r = 2*beta[0]+e*beta[1], beta[1], norm(beta)
                    require(u*v*r and u*u-4*r == delta*v*v, (delta, m, beta))
                    require(gcd(u, r) == 1 and gcd(u*u, 4*r) <= 4, (u, r))
                    require(abs(r)*common**2 == (n*anchor)**m, (n, anchor, m))
                    require((u, v, r) not in seen, (delta, m, n, anchor))
                    seen.add((u, v, r))
                    total += 1
    print(f"Signed norm-equation checks: {total}")


def word_checks(bound=150):
    """Enumerate all prefix words through a given denominator, including ()."""
    stack = [((), 0, 1)]
    counts = Counter()
    words = []
    while stack:
        word, prev, current = stack.pop()
        counts[current] += 1
        if current <= 4:
            words.append((word, current))
        for a in range(1, (bound-prev)//current + 1):
            stack.append((word+(a,), current, prev+a*current))
    for d in range(1, bound+1):
        phi = sum(gcd(m, d) == 1 for m in range(1, d+1))
        require(counts[d] == 2*phi, (d, counts[d], phi))

    # Check equation (4) and the interval length for two marked digits.
    def denom(word):
        prev, current = 0, 1
        for digit in word:
            prev, current = current, digit*current+prev
        return prev, current

    checked = 0
    for (w, d), (v, e), a in product(words, words, (5, 17, 33)):
        prev, current = denom(w+(a,)+v)
        lower = d*e*a
        require(lower <= current <= lower*Fraction(6, 5)**4, (w, v, a))
        # Consecutive last digits give one interval, also for empty words.
        lo, hi = 7, 26
        lengths = sum(Fraction(1, q*(q+current))
                      for q in (b*current+prev for b in range(lo, hi+1)))
        expected = Fraction(hi-lo+1, (lo*current+prev)*((hi+1)*current+prev))
        require(lengths == expected, (w, v, a, lengths, expected))
        checked += 1
    print(f"Finite words: {sum(counts.values())}, denominators 1..{bound}, "
          f"marked prefix checks: {checked}")


if __name__ == "__main__":
    word_checks()
    rng = Random(20261215)
    primes = {next_prime_one(rng.randrange(10**48, 2*10**48)) for _ in range(160)}
    for threshold in (4, 8, 32):
        counts = [len(compare(p, 104, threshold)) for p in sorted(primes)]
        print(f"p in (10^48, 2*10^48), {len(primes)} primes, T={threshold}, "
              f"matches={sum(counts)}, maximum={max(counts)}")
    # Force a prefix close to [0;8,8,...]=sqrt(17)-4.
    scale = 10**32
    root = (10**40+1)*scale + 2*(isqrt(17*scale**2)-4*scale)
    witness = next_prime_one(root**2//scale**2)
    hits = compare(witness, 2200, 4)
    require(len(hits) >= 4, (witness, hits))
    print(f"p={witness}, T=4, denominators={sorted(q for _, q in hits)}")
    strip_check()
