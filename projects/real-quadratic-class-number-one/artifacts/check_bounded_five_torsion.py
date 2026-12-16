"""Exact local, lattice and finite class-group tests for the five-torsion note.

The finite tests do not prove the asymptotic estimates. Run with Python 3.10+
from artifacts. Uses the project's ordinary real quadratic class arithmetic.
"""
from __future__ import annotations
from collections import Counter, defaultdict
import argparse
from itertools import product
import json
from math import gcd
from pathlib import Path
from random import Random

from check_regulator import fundamental_discriminants
from check_small_prime_subgroups import SmallPrimeSubgroups


def crt(a, m, b, n):
    assert gcd(m, n) == 1
    return (a + m*((b-a)*pow(m, -1, n) % n)) % (m*n)


def phi(q, t, e, l, xi, r):
    i = pow(e, -1, r)
    return (i*l*(q+t*pow(xi, -1, r))) % r, (i*l*xi*(q*xi-t)) % r


def digit_checks():
    stats = Counter()
    for p in (3, 5, 7, 11):
        for q, t in [(p, 1), (1, p), (2*p, p+2), (p+2, 2*p)]:
            for e in (1, 2):
                if gcd(e, q*t) > 1:
                    continue
                n = p**2
                units = [a for a in range(n) if a % p]
                corrections = defaultdict(set)
                for l, xi in product(units, repeat=2):
                    x, y = phi(q, t, e, l, xi, n)
                    a1 = l*l*pow(e, -1, n) % n
                    b1 = l*l*xi*xi*pow(e, -1, n) % n
                    assert (b1*q*q-a1*t*t-e*x*y) % n == 0
                    assert x % p and y % p
                    if t % p == 0:
                        assert (xi*xi*x-y) % p == 0
                        correction = a1-e*x*x*pow(q, -2, n)
                        want = -2*e*t*x*x*pow(q**3*xi, -1, n)
                        divisor = p
                        stats["t_branch"] += 1
                    else:
                        assert (xi*xi*x+y) % p == 0
                        a4 = (q*q*b1-e*x*y)*pow(t, -2, n*n)
                        assert (a4-a1) % n == 0
                        correction = a4-e*(q*q*y*y*pow(t, -4, n*n)
                                             - x*y*pow(t, -2, n*n))
                        want = 2*e*q**3*xi*y*y*pow(t, -5, n*n)
                        divisor = p**3
                        stats["q_branch"] += 1
                    assert (correction-want) % (p*divisor) == 0
                    assert correction % divisor == 0
                    corrections[(x % p, y % p)].add((correction//divisor) % p)
                for values in corrections.values():
                    assert 1 <= len(values) <= 2
                    stats["correction_lists"] += 1
                    stats["two_choices"] += len(values) == 2
    return stats


def lift_checks():
    stats = Counter()
    # Include ramification at 5, the factor two and mixed moduli.
    for d in (2,3,4,5,6,7,8,9,10,11,12,15,16,20,25,27):
        for q,t in ((1,1), (1,2), (2,3), (5,3), (3,5), (7,4)):
            units = [a for a in range(d) if gcd(d, a) == 1]
            J = 0
            for xi in units:
                l = units[-1]
                x0,y0 = phi(q,t,1,l,xi,d*d)
                inv = pow(xi,-1,d)
                row1 = q+t*inv, -l*t*inv**2
                row2 = xi*(q*xi-t), l*(2*q*xi-t)
                det = row1[0]*row2[1]-row1[1]*row2[0]
                discr = t*t-t*q*xi-q*q*xi*xi
                assert (det+2*l*inv*discr) % d == 0
                fibres = Counter()
                for i,j in product(range(d),repeat=2):
                    x,y = phi(q,t,1,l+i*d,xi+j*d,d*d)
                    assert (x-x0-d*(i*row1[0]+j*row1[1])) % (d*d) == 0
                    assert (y-y0-d*(i*row2[0]+j*row2[1])) % (d*d) == 0
                    fibres[x,y] += 1
                    stats["lifts"] += 1
                ker = gcd(d,2*discr)
                assert set(fibres.values()) == {ker}
                stats["kernels"] += 1
                stats["nontrivial_kernels"] += ker > 1
                J += ker*len(units)
            tau = sum(d % i == 0 for i in range(1,d+1))
            assert J <= 2*d*d*tau*tau
    return stats


def lattice_checks(seed, trials):
    stats = Counter()
    rng = Random(seed)
    # A, B are the factors supported on the large prime-power modulus.
    for rep in range(trials):
        while True:
            A = rng.choice((1,2,4,5))
            B = rng.choice((1,3,9,7))
            a,b = rng.randrange(1,31), rng.randrange(1,31)
            q,t = A*a,B*b
            if gcd(q,t) == gcd(A*B,a*b) == 1:
                break
        zq = zt = 1
        for p in (3,5,7,11,13):
            if q % p == 0 and q % (p*p) and a % p == 0:
                zq *= p
            if t % p == 0 and t % (p*p) and b % p == 0:
                zt *= p
        M1, M2 = a**3*zq, b*zt
        N, P = a**3*b, M1*M2
        assert P == N*zq*zt
        e,h = rng.randint(1,20),rng.choice((-1,1))*rng.randint(1,50)

        def random_vector():
            m,n = rng.randint(-300,300),rng.randint(-300,300)
            y1 = crt(-e*h*n*pow(t,-2,M1),M1,2*e*h*m*pow(q,-2,M2),M2)
            y2 = crt(e*h*(2*q*q*n*pow(t,-4,M1)-m*pow(t,-2,M1)),M1,0,M2)
            y1 += P*rng.randint(-3,3)
            y2 += P*rng.randint(-3,3)
            return m,n,y1,y2

        vec = random_vector()
        m,n,y1,y2 = vec
        r,s,X,Y = random_vector()
        assert (m*X+n*Y-r*y1-s*y2) % P == 0
        m,n,y1,y2 = B*B*m,A*A*n,(A*B)**2*y1,B**4*y2
        G1,r1 = divmod(y2,b)
        G2,r2 = divmod(b*b*y1+e*h*n,a**3)
        H3,r3 = divmod(b*b*y2+e*h*m+2*a*a*y1,a**3)
        H4,r4 = divmod(5*y1-2*a*H3,b)
        assert r1 == r2 == r3 == r4 == 0
        p1 = H3*a**3-2*H4*a*a*b-5*G1*b**3
        p2 = -5*G2*a**3+2*H3*a*b*b+H4*b**3
        assert p1 == 5*e*h*m and p2 == -5*e*h*n
        recovered = (p1//(5*e*h*B*B),-p2//(5*e*h*A*A),
                     (b*H4+2*a*H3)//(5*(A*B)**2), b*G1//B**4)
        assert vec == recovered
        hp = abs(h)
        while gcd(hp,5*a*b) > 1:
            hp //= gcd(hp,5*a*b)
        lam = a*pow(b,-1,hp)
        assert (H3*lam**3-2*H4*lam**2-5*G1) % hp == 0
        assert (-5*G2*lam**3+2*H3*lam+H4) % hp == 0
        stats["vectors"] += 1
        stats["nontrivial_z"] += P != N
        stats["signed_frequency_negative"] += h < 0
        stats["removed_frequency_factor"] += hp != abs(h)
        stats["nontrivial_reduced_frequency"] += hp > 1
    return stats


def trace_checks(seed, trials):
    rng = Random(seed)
    stats = Counter()
    # Take principal I,J with generators theta and psi, and use
    # alpha=theta^2 * bar(psi), beta=theta * psi^2.
    for rep in range(trials):
        D = rng.choice((5,8,12,13,17,21,24,28,29,33,37,40,41,44,53,60,65,69))
        B0 = D % 2
        C0 = (D-B0)//4

        def primitive_pair():
            while True:
                x,y = rng.randrange(-35,36),rng.randrange(-35,36)
                if gcd(x,y) == 1:
                    return x,y

        def bar(x):
            return x[0]+B0*x[1], -x[1]

        def mul(x,y):
            return x[0]*y[0]+C0*x[1]*y[1], x[0]*y[1]+x[1]*y[0]+B0*x[1]*y[1]

        def norm(x):
            return mul(x,bar(x))[0]

        theta,psi = primitive_pair(),primitive_pair()
        a,b = norm(theta),norm(psi)
        alpha = mul(mul(theta,theta),bar(psi))
        beta = mul(theta,mul(psi,psi))
        if alpha[1]*beta[1] == 0:
            continue
        if alpha[1] < 0:
            alpha = -alpha[0],-alpha[1]
        if beta[1] < 0:
            beta = -beta[0],-beta[1]
        v,w = alpha[1],beta[1]
        s,rem = divmod(mul(alpha,beta)[1],b)
        assert rem == 0
        r,rem = divmod(mul(alpha,bar(beta))[1],a)
        assert rem == 0
        g = gcd(v,w)
        q,t = v//g,w//g
        e = gcd(g,a*b)
        assert gcd(e,q*t*(g//e)) == 1
        assert a % e == b % e == 0
        assert s % (e*g) == r % (e*g) == 0
        assert b*v*v-a*w*w == s*r
        assert (a*q*q-(s//g)**2) % t == 0
        assert (b*t*t-(r//g)**2) % q == 0
        assert (b*s-a*r)**2-4*a*a*b*w*w == D*v*v*w*w
        assert (b*s+a*r)**2-4*a*b*b*v*v == D*v*v*w*w
        d = (g//e)//gcd(2,g//e)
        if d > 1:
            u = B0*v+2*alpha[0]
            z = B0*w+2*beta[0]
            if d % 2 == 0:
                assert z % 2 == u % 2 == 0
                z,u = z//2,u//2
            else:
                z,u = z*pow(2,-1,d*d),u*pow(2,-1,d*d)
            l = z*pow(b,-1,d*d) % (d*d)
            xi = u*pow(a*l,-1,d*d) % (d*d)
            assert (l*l-a) % (d*d) == (l*l*xi*xi-b) % (d*d) == 0
            assert phi(q,t,1,l,xi,d*d) == (s//g % (d*d),r//g % (d*d))
            stats["unit_congruences"] += 1
            stats["even_modulus"] += d % 2 == 0
            stats["five_in_modulus"] += d % 5 == 0
        stats["irrational_pairs"] += 1
        stats["ramified_overlap"] += e > 1
        stats["negative_a"] += a < 0
        stats["negative_b"] += b < 0
    return stats


def scan_discriminants(bound):
    stats = defaultdict(Counter)
    for D in fundamental_discriminants(bound):
        K = SmallPrimeSubgroups(D)
        t = 1
        if K.h % 5 == 0:
            for x in range(K.h):
                if x == K.identity:
                    continue
                xx = K.multiply(x,x)
                if K.multiply(K.multiply(xx,xx),x) == K.identity:
                    t += 1
        assert K.h % t == 0 and (t == 1) == (K.h % 5 != 0)
        assert t in {5**i for i in range(10)}
        for group in ("all", "even_D" if D % 2 == 0 else "odd_D",
                      "even_h" if K.h % 2 == 0 else "odd_h"):
            stats[group]["fields"] += 1
            stats[group]["sum_five_torsion"] += t
            stats[group]["five_divides_h"] += t > 1
            stats[group]["rank_at_least_two"] += t >= 25
    return dict(bound=bound, families=dict(stats))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--bound", type=int, default=100000)
    parser.add_argument("--seed", type=int, default=161226)
    parser.add_argument("--trials", type=int, default=30000)
    args = parser.parse_args()
    data = dict(seed=args.seed, trials=args.trials,
                digit=digit_checks(), lifting=lift_checks(),
                lattice=lattice_checks(args.seed,args.trials),
                trace=trace_checks(args.seed,args.trials),
                classes=scan_discriminants(args.bound))
    report = json.dumps(data, indent=2)+"\n"
    if args.output:
        args.output.write_text(report,encoding="utf-8")
    print(report,end="")
