"""Reproducible finite arithmetic checks for the working paper on mean 5-torsion.

Run with Python 3.10+ and SymPy. Identities and congruences below are exact.
These tests do not establish the estimates for growing boxes or the mean.
"""
from __future__ import annotations

from collections import Counter
from fractions import Fraction as F
from itertools import product
import argparse
import json
from math import comb, gcd, prod
from pathlib import Path
from random import Random

import sympy as sp


def quotient(a, b):
    q, r = divmod(a, b)
    assert r == 0, (a, b)
    return q


def crt(a, m, b, n):
    return (a + m*((b-a)*pow(m, -1, n) % n)) % (m*n)


class Quadratic:
    """Elements x + y*omega in the order of discriminant D."""

    def __init__(self, D):
        assert D % 4 in (0, 1)
        self.D = D
        self.B, self.C = D % 2, D//4

    def mult(self, *args):
        a, b = 1, 0
        for x, y in args:
            a, b = a*x+self.C*b*y, a*y+b*x+self.B*b*y
        return a, b

    def bar(self, z):
        return z[0]+self.B*z[1], -z[1]

    def norm(self, z):
        return self.mult(z, self.bar(z))[0]

    def tr(self, z):
        return 2*z[0]+self.B*z[1]

    def strip(self, z):
        x, y = z
        n = abs(self.norm(z))
        b = 2*(x*pow(y, -1, n) % n)+self.B
        if b > n:
            b -= 2*n
        assert -n < b <= n
        t = ((b-self.B)//2, 1)
        assert all(h % n == 0 for h in self.mult(t, self.bar(z)))
        return b

    def form(self, n, b):
        return (n, b, quotient(b*b-self.D, 4*n))

    def signed_theta(self, a, b):
        return (b+self.B)//2, -1  # numerator of a*theta

    def signed_psi(self, a, b):
        return (b-self.B)//2, 1   # numerator of a*psi

    def box(self, alpha, form1, form2):
        a, b1, c1 = form1
        b, b2, c2 = form2
        th, ps = self.signed_theta(a, b1), self.signed_psi(b, b2)
        values = []
        for j, i in product(range(2), range(3)):
            val = self.mult(alpha, *([th]*i), *([ps]*j))
            values.append(tuple(quotient(z, a**i*b**j) for z in val))
        v, k0, m0, l, n, p0 = (z[1] for z in values)
        cube = v, k, m, l, n, p = v, -k0, -m0, l, n, -p0
        u = self.tr(alpha)
        assert 2*a*k == u-b1*v and 2*b*l == u+b2*v
        assert a*m == b1*k+c1*v
        assert 2*b*n == (b1-b2)*k+2*c1*v
        assert 2*b*p == 2*c1*k-(b1-b2)*m
        assert forms(cube) == (form1, form2)
        return cube

    def quintic(self, alpha, beta, form1, form2):
        a, b1, c1 = form1
        b, b2, c2 = form2
        delta = gcd(*form1)
        gamma = self.mult(alpha, alpha, beta)
        th, psbar = self.signed_theta(a, b1), self.bar(self.signed_psi(b, b2))
        rhs = [0]*6
        def cd(z, i, j, is_alpha):
            mul = self.mult(z, *([th]*i), *([self.bar(psbar) if is_alpha else psbar]*j))
            return quotient(mul[1], a**i * b**j)
        for i, j, k in product(range(3), range(3), range(2)):
            V = cd(alpha, i, 0, True)
            L = cd(alpha, i, 1, True)
            U = cd(alpha, j, 0, True)
            L2 = cd(alpha, j, 1, True)
            T = cd(beta, k, 0, False)
            K = -cd(beta, k, 1, False)
            M = -cd(beta, k, 2, False)
            rhs[i+j+k] += comb(2,i)*comb(2,j)*(L*L2*T+2*L*K*U-M*V*U)
        for i in range(6):
            num = self.mult(gamma, *([th]*i))
            denom = b*b*a**i
            y = quotient(num[1], denom)
            assert rhs[i] == comb(5, i)*y
            # gamma/delta * theta^i must be in the order of D/delta^2.
            tr = quotient(self.tr(num), denom*delta)
            D1 = quotient(self.D, delta**2)
            assert (tr - (D1 % 2)*y) % 2 == 0
        assert abs(self.norm(gamma)) == abs(a//delta)**5*delta**3*(b*b*delta)**2


def forms(cube):
    v, k, m, l, n, p = cube
    return (v*n+k*l, l*m-v*p, k*p+m*n), (v*m+k*k, l*m+v*p-2*k*n, l*p+n*n)


def conjugate(form):
    a, b, c = form
    return a, -b, c


def neg(z):
    return -z[0], -z[1]


def check_pair(K, alpha, beta, f1, f2, stats):
    a, b = f1[0], f2[0]
    D = K.D
    assert K.norm(alpha) == a*a*b and K.norm(beta) == a*b*b
    F1 = v, k, m, l, n, p = K.box(alpha, f1, f2)
    F2 = w, kk, mm, ll, nn, pp = K.box(beta, f2, conjugate(f1))
    s = quotient(K.mult(alpha, beta)[1], b)
    r = quotient(K.mult(alpha, K.bar(beta))[1], a)
    u, up = K.tr(alpha), K.tr(beta)
    assert (s, r) == (kk*v+l*w, ll*v-k*w)
    assert b*v*v == a*w*w+s*r
    assert (w*u, v*up) == (b*s-a*r, b*s+a*r)
    assert D*v*v == u*u-4*a*a*b
    assert D*w*w == up*up-4*a*b*b
    if v*w and gcd(v, w) == 1:
        assert (a*v**2-s*s) % w == 0
        assert (a*w**4-v*v*r*r+s*r*w*w) % (v**3) == 0
        stats["coprime"] += 1
    K.quintic(alpha, beta, f1, f2)
    K.quintic(beta, neg(K.bar(alpha)), f2, conjugate(f1))
    stats["pairs"] += 1
    stats["negative_a"] += a < 0
    stats["negative_b"] += b < 0
    stats["both_negative"] += a < 0 and b < 0
    stats["both_traces_nonzero"] += u*up != 0
    stats["one_content_nontrivial"] += max(gcd(*f1), gcd(*f2)) > 1
    stats["different_contents"] += gcd(*f1) != gcd(*f2)


def generator_checks(seed, trials):
    rng, stats = Random(seed), Counter()
    eps = {5:(0,1), 8:(1,1), 12:(2,1), 13:(1,1), 17:(3,2), 21:(2,1),
           24:(5,2), 28:(8,3), 29:(2,1), 33:(19,8), 37:(5,2), 40:(3,1),
           41:(27,10), 44:(10,3), 53:(3,1), 60:(4,1), 65:(7,2), 69:(11,3)}
    def primitive():
        while True:
            x, y = rng.randrange(-20,21), rng.randrange(-20,21)
            if gcd(x, y) == 1:
                return x, y
    for _ in range(trials):
        D = rng.choice(list(eps))
        K = Quadratic(D)
        assert abs(K.norm(eps[D])) == 1
        x, y = primitive(), primitive()
        i, j = rng.randrange(5), rng.randrange(5)
        stats["marking_"+str((2*i+j) % 5)] += 1
        alpha = K.mult(x, x, K.bar(y), *([eps[D]]*i))
        beta = K.mult(x, y, y, *([eps[D]]*j))
        if alpha[1] < 0:
            alpha = neg(alpha)
        if beta[1] < 0:
            beta = neg(beta)
        a = (-1 if K.norm(beta)<0 else 1)*abs(K.norm(x))
        b = (-1 if K.norm(alpha)<0 else 1)*abs(K.norm(y))
        f1, f2 = K.form(a, K.strip(x)), K.form(b, K.strip(y))
        check_pair(K, alpha, beta, f1, f2, stats)
    return dict(stats)


def chart_checks(seed, trials):
    rng, stats = Random(seed), Counter()
    for _ in range(trials):
        while True:
            v, w = rng.randrange(1,15), rng.randrange(1,15)
            if gcd(v,w) == 1:
                break
        s, r = rng.randrange(-40,41), rng.randrange(-40,41)
        a = crt(s*s*pow(v,-2,w), w, v*v*r*r*pow(w,-4,v**3)-s*r*pow(w,-2,v**3), v**3)
        a += rng.randint(-4,3)*v**3*w
        b = quotient(a*w*w+s*r, v*v)
        if not a*b:
            continue
        u, up = quotient(b*s-a*r, w), quotient(b*s+a*r, v)
        D = quotient(u*u-4*a*a*b, v*v)
        if D <= 0 or D % 4 not in (0, 1) or D % 16 in (0,4) or D % 25 == 0:
            continue
        K = Quadratic(D)
        # Compute the middle coefficients independently from the two unit charts.
        i = pow(v, -1, w)
        j = quotient(1-i*v, w)
        b1, b2 = i*u+j*up, -i*u+j*up
        b1 = (b1+abs(a)-1) % (2*abs(a)) - abs(a)+1
        b2 = (b2+abs(b)-1) % (2*abs(b)) - abs(b)+1
        alpha = quotient(u-K.B*v, 2), v
        beta = quotient(up-K.B*w, 2), w
        f1, f2 = K.form(a,b1), K.form(b,b2)
        check_pair(K, alpha, beta, f1, f2, stats)
        if stats["pairs"] % 12 == 0:
            # Scaling both cubes changes their contents and the order.
            c = 7
            K2 = Quadratic(D*c**4)
            A2 = quotient(c**3*u-K2.B*c*v, 2), c*v
            B2 = quotient(c**3*up-K2.B*c*w, 2), c*w
            check_pair(K2, A2, B2, tuple(c*c*z for z in f1), tuple(c*c*z for z in f2), stats)
            stats["scaled"] += 1
    return dict(stats)


def modular(num, den, m):
    return F((num*pow(den, -1, m)) % m, m)


def jacobi(a, m):
    """Elementary Jacobi symbol, including the modulus 1."""
    assert m > 0 and m % 2
    sign, a = 1, a % m
    while a:
        while a % 2 == 0:
            if m % 8 in (3,5):
                sign = -sign
            a //= 2
        if a % 4 == m % 4 == 3:
            sign = -sign
        a, m = m % a, a
    return sign if m == 1 else 0


def phase_checks(seed, trials):
    rng, stats = Random(seed), Counter()
    def rand():
        return rng.randint(-500,500)
    for _ in range(trials):
        M = rng.choice((20,40,60,140,180))
        d = rng.choice((1,2,4,5,10,25,50))
        C = 4*M*d
        A, B = rng.choice((1,2,4,8)), rng.choice((1,5,25))
        q, t, k = 1,1,1
        while gcd(q,C) > 1 or q == 1:
            q = rng.randrange(3,100,2)
        while gcd(t,C*q) > 1 or t == 1:
            t = rng.randrange(3,100,2)
        while gcd(k,C*q*t) > 1 or k == 1:
            k = rng.randrange(3,500,2)
        sig = rng.choice((-1,1))
        n = sig*d*k
        a1, a2, h, lam = rand(), rand(), rand(), rand()
        b = a1*q**3*t+M*rand()
        ts = B*t
        y = -ts**2*b*pow(n,-1,q**3) + rand()*q**3
        J = sig*A**2*b**2
        assert (b-a1*q**3*t) % M == (ts**2*b+n*y) % (q**3) == 0
        assert modular(n*A*A*q*q*y*y, M*t*ts**4, q**3) == modular(4*J,C*k*t,q)
        quad = n*pow(M*A*A*q**5,-1,t)
        lin = -b*pow(M*q**3,-1,t)
        assert modular(-lin**2,4*quad,t) == modular(-J,C*k*q,t)
        p0 = modular(-J,C*k*q,t) + modular(4*J,C*k*t,q)
        p1 = modular(5*J,C*k*t,q)+modular(J,C*t*q,k)+modular(J,t*q*k,C)-F(J,C*t*q*k)
        assert (p0-p1).denominator == 1
        v1 = C*k*q, -4*sig*M*ts**2*q
        v2 = 0, M*q**3
        for db, dy in (v1, v2):
            assert db % M == (ts**2*db+n*dy) % (q**3) == dy % M == 0
            assert db % (C*k*q) == 0
        det = v1[0]*v2[1]-v1[1]*v2[0]
        assert det == C*M*k*q**4
        u1 = F(4*ts**2*h+q**2*lam, C*k*q**3)
        u2 = F(sig*h, M*q**3)
        assert u1*v1[0]+u2*v1[1] == lam and u1*v2[0]+u2*v2[1] == sig*h
        c = (4*M)*(ts**2*pow(4*M*n,-1,q**3) % (q**3))
        N1 = quotient(4*h*(ts**2-n*c), q**3)
        assert u1-c*u2 == F(N1,C*k)+F(lam,C*k*q)
        assert (N1*q**3-4*h*ts**2) % (C*k) == 0
        qlin = lam*pow(C*k,-1,q)
        klin = (4*ts**2*h+lam*q*q)*pow(C*q**3,-1,k)
        clin = (N1*q+lam)*pow(k*q,-1,C)
        assert ((u1-c*u2)-F(qlin,q)-F(klin,k)-F(clin,C)).denominator == 1
        qquad = 5*sig*A*A*pow(C*k*t,-1,q)
        kquad = sig*A*A*pow(C*t*q,-1,k)
        C1 = 20*A**2*C
        assert modular(-qlin**2,4*qquad,q) == modular(-sig*t*lam**2,C1*k,q)
        p2 = modular(-qlin**2,4*qquad,q)+modular(-klin**2,4*kquad,k)
        z = t*pow(q,-1,k) % k
        poly = 20*B**4*z**5*h*h+10*B**2*z**3*h*lam+z*lam**2
        combined = modular(-sig*poly,5*A**2*C,k)
        p3 = combined + modular(sig*t*lam**2,k*q,C1) - F(sig*t*lam**2,C1*k*q)
        assert (p2-p3).denominator == 1
        cx = sig*pow(C,-1,k)
        ch = 2*B**2*C**2*pow(A,-1,k)
        cl = -2*pow(A,-1,k)
        u, g, ell = cx*z % k, ch*h % k, cl*lam % k
        assert combined == modular(-20*u**5*g*g+10*u**3*g*ell-u*ell**2,20,k)
        symbols = jacobi(quad,t)*jacobi(qquad,q)*jacobi(kquad,k)
        sign = (-1)**sum((i//2)*(j//2) for i,j in ((t,k),(q,t),(q,k)))
        fixed = jacobi(sig*d*M,t)*jacobi(5*sig*C,q)*jacobi(sig*C,k)
        assert symbols == sign*fixed
        assert F(M*q**3* M* (M*q**3*t), (M*q**3*t)**2*det)**2*t*q*k == F(1,C*C*q**7*t*k)
        stats["trials"] += 1
        stats["negative_frequency"] += sig < 0
        stats["composite_k"] += not sp.isprime(k)
        stats["negative_jacobi_product"] += symbols == -1
    return dict(stats)


def combine_counters(*counters):
    out = Counter({F(0):1})
    for ctr in counters:
        nxt = Counter()
        for a, count in out.items():
            for b, weight in ctr.items():
                nxt[(a+b) % 1] += count*weight
        out = nxt
    return out


def fourier_fibres():
    """Full character multisets before Gauss evaluation, equality in Q/Z."""
    stats = Counter()
    for q,t,k,d,A,B in [(3,7,11,1,2,5),(7,3,13,1,4,1),(3,11,7,2,1,1),
                          (9,7,11,1,2,1),(3,7,13,5,1,5)]:
        for sig in (-1,1):
            M, n, C = 20, sig*d*k, 80*d
            ts = B*t
            N, L = q**3*t, M*q**3*t
            a1, a2 = 7, 13
            b = (a1*N % M)+2*M
            y = -b*ts**2*pow(n,-1,q**3) % (q**3)
            def R(x):
                return crt(x*x*pow(A*q,-2,t),t,
                           (A*q*y)**2*pow(ts,-4,q**3)-x*y*pow(ts,-2,q**3),q**3)
            direct = Counter(F((n*pow(M,-1,N)*M*R(x) + a1*N*x-b*x) % L,L) for x in range(L))
            gauss_t = Counter(modular(n*x*x-b*A*A*q*q*x,M*A*A*q**5,t) for x in range(t))
            expected = combine_counters(gauss_t,Counter({modular(4*sig*A**2*b*b,C*k*t,q):M*q**3}))
            assert direct == expected
            stats["full_first_sums"] += 1
            stats["first_character_evaluations"] += L
            h, lam = -sig*a2*q**3+M*3, -17
            c = 4*M*(ts*ts*pow(4*M*n,-1,q**3) % (q**3))
            dual1 = F(4*ts**2*h+q**2*lam,C*k*q**3)
            dual2 = F(sig*h,M*q**3)
            coeff = F(a2,M)+dual2
            T = (coeff*q**3)
            assert T.denominator == 1
            direct = Counter()
            for b in range(a1*N % M,C*k*q,M):
                J = sig*A*A*b*b
                phase = (modular(5*J,C*k*t,q)+modular(J,C*t*q,k)
                         +modular(J,t*q*k,C)+b*dual1)
                for j in range(M):
                    y = -c*b+q**3*j
                    direct[(phase+coeff*y)%1] += 1
                    stats["second_character_evaluations"] += 1
            N1 = quotient(4*h*(ts**2-n*c),q**3)
            fc = Counter(modular(sig*A*A*z*z+(N1*q+lam)*t*z,t*q*k,C)
                         for z in range(a1*N % M,C,M))
            fq = Counter(modular(5*sig*A*A*z*z+lam*t*z,C*k*t,q) for z in range(q))
            fk = Counter(modular(sig*A*A*z*z*q*q+t*(4*ts**2*h+lam*q*q)*z,C*t*q**3,k)
                         for z in range(k))
            assert direct == combine_counters(Counter({F(0):M}),fc,fq,fk)
            stats["full_second_sums"] += 1
    return dict(stats)


def gauss_checks():
    """Equality at a primitive root via integer polynomial division."""
    x, stats = sp.symbols('x'), Counter()
    for m in (3,5,7,9,11,13,15,21,25,27,33,35,45,49,51,55,63,65,77,81):
        phi = sp.cyclotomic_poly(m, x, polys=True)
        def is_zero(counts):
            p = sp.Poly.from_list([counts[j] for j in range(m-1,-1,-1)], x, domain=sp.ZZ)
            assert p.rem(phi).is_zero
        squares = [(z*z)%m for z in range(m)]
        sq = Counter((a+b) % m for a in squares for b in squares)
        sq[0] -= jacobi(-1,m)*m
        is_zero(sq)
        stats["gauss_squares"] += 1
        for a in range(1,m):
            if gcd(m,a)>1:
                continue
            for b in (0,1,-3,8,17):
                offset = -b*b*pow(4*a,-1,m)
                values = Counter((a*z*z+b*z) % m for z in range(m))
                for j in squares:
                    values[(j+offset)%m] -= jacobi(a,m)
                is_zero(values)
                stats["gauss_phase_and_symbol"] += 1
    return dict(stats)


def local_mass_checks():
    stats = Counter()
    results = []
    for p in (2,3,5,7,11,13,17,19):
        if p == 2:
            mod = 64
            Ds = [D for D in range(mod) if D % 4 == 1 or D % 16 in (8,12)]
        else:
            mod = p
            Ds = [4*p]+[None]*(p-1)
            for i in range(1,p):
                Ds[i] = next(i+j*p for j in range(4) if (i+j*p) % 4 in (0,1))
        fibres = {}
        for D in Ds:
            K = Quadratic(D)
            norms = Counter(K.norm((x,y)) % mod for x,y in product(range(mod),repeat=2))
            torus = F(norms[1],mod)*F(1,2 if p == 2 else 1)
            good = total = 0
            for a, b, c in product(range(mod),repeat=3):
                if (b*b-4*a*c-D) % mod or gcd(a,b,c,p) == p:
                    continue
                total += 1
                # At an unramified place every unit is a norm. Otherwise
                # b is divisible by p and one of a,c must be a unit.
                if D % p or norms[(a if a%p else c)]:
                    good += 1
            tau = F(good,mod*mod)
            mass = (tau*torus)**2
            assert mass == (1-F(1,p*p))**2
            stats["fundamental_values"] += 1
            stats["primitive_forms"] += total
            stats["norm_admissible_forms"] += good
            fibres[str(D)] = dict(primitive=total,admissible=good,torus=str(torus))
        vol = F(len(Ds),mod) if p==2 else 1-F(1,p*p)
        results.append(dict(p=p,modulus=mod,fibre=str(mass),total=str(vol*mass),
                            fundamental_values=len(Ds),examples=fibres))
    return dict(summary=dict(stats), primes=results)


def symbolic_checks():
    v,w,a,s,r = sp.symbols("v w a s r", nonzero=True)
    b = (a*w*w+s*r)/(v*v)
    u,up = (b*s-a*r)/w,(b*s+a*r)/v
    D = (u*u-4*a*a*b)/(v*v)
    assert sp.cancel(up*up-D*w*w-4*a*b*b) == 0
    jac = sp.cancel(sp.Matrix([b,D]).jacobian([s,r]).det())
    assert sp.cancel(jac+2*u*up/(v**3*w)) == 0
    # Verify both local unit charts by substituting into the two forms.
    F1 = (v,0,b/v,0,a/v,-u/v**2)
    F2 = (w,s/v,(a-s**2/v**2)/w,r/v,a*w/v**2,a*s/v**3)
    def equal(left,right):
        for f1,f2 in zip(left,right):
            assert all(sp.cancel(z-t) == 0 for z,t in zip(f1,f2))
    f = (a,u/v,a*b/v**2)
    g = (b,-u/v,a*a/v**2)
    equal(forms(F1),(f,g))
    equal(forms(F2),(g,conjugate(f)))
    x,y = sp.symbols("x y", positive=True)
    det = sp.Matrix([x*y,sp.log(x/y)/2]).jacobian([x,y]).det()
    assert sp.cancel(det) == -1
    L = sp.Matrix([[2,-1],[1,2]])
    assert L.det() == 5
    image = {(int((2*i-j)%5),int((i+2*j)%5)) for i,j in product(range(5),repeat=2)}
    classes = Counter((2*i+j) % 5 for i,j in product(range(5),repeat=2))
    assert len(image)==5 and all((2*i+j) % 5 == 0 for i,j in image)
    assert len(classes)==5 and set(classes.values()) == {5}
    return dict(marking_index=int(L.det()),archimedean_jacobian="-2*u*u'/(v^3*w)",
                quadrant_jacobian=-1,cube_form_identities=12,real_mass_over_zeta2_squared=5)


def lattice_and_split_checks(seed,trials):
    stats, rng = Counter(), Random(seed)
    for _ in range(trials):
        M0 = 20
        A0,B0 = rng.choice((1,2,4)),rng.choice((1,5,25))
        a0,x,y = [rng.randint(-5000,5000) for _ in range(3)]
        aq = rng.choice((1,3,9,27))
        bt = rng.choice((1,7,49))
        M = M0*aq**3*bt
        while True:
            q,t = rng.randrange(1,60),rng.randrange(1,60)
            k = rng.randrange(1,200)
            if gcd(q*t,M)==gcd(q,t)==gcd(k,M*q*t)==1:
                break
        A,B = A0*aq,B0*bt
        d = rng.choice((1,2,10,25))*(3 if aq>1 else 1)*(7 if bt>1 else 1)
        n = rng.choice((-1,1))*d*k
        def R(q,t,A,B):
            return crt(x*x*pow(A*q,-2,t),t,
                       (A*q*y)**2*pow(B*t,-4,q**3)-x*y*pow(B*t,-2,q**3),q**3)
        N = q**3*t
        N0 = N*aq**3*bt
        orig = R(aq*q,bt*t,A0,B0)
        new = R(q,t,A,B)
        at = crt(a0,M0,orig,aq**3*bt)
        assert crt(a0,M0,orig,N0) == crt(at,M,new,N)
        f0 = modular(n*a0,N0,M0)+modular(n*orig,M0,N0)
        f1 = modular(n*at,N,M)+modular(n*new,M,N)
        assert (f0-f1).denominator == 1
        stats["frequency_splits"] += 1
        stats["nontrivial_splits"] += M!=M0
        m1,m2=x,y
        y1=crt(-n*m2*pow(M*(B*t)**2,-1,q**3),q**3,2*n*m1*pow(M*(A*q)**2,-1,t),t)
        y2=crt(n*(2*(A*q)**2*m2-(B*t)**2*m1)*pow(M*(B*t)**4,-1,q**3),q**3,0,t)
        y1,y2 = y1+N*rng.randint(-3,3), y2+N*rng.randint(-3,3)
        x1,x2,z1,z2 = B*B*m1,A*A*m2,(A*B)**2*M*y1,B**4*M*y2
        G1,G2 = quotient(z2,t),quotient(t*t*z1+n*x2,q**3)
        H3 = quotient(t*t*z2+n*x1+2*q*q*z1,q**3)
        H4 = quotient(5*z1-2*q*H3,t)
        assert H3*q**3-2*H4*q*q*t-5*G1*t**3 == 5*n*x1
        assert -5*G2*q**3+2*H3*q*t*t+H4*t**3 == -5*n*x2
        stats["cubic_lattice_maps"] += 1
    return dict(stats)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--trials",type=int,default=20000)
    parser.add_argument("--seed",type=int,default=20261216)
    parser.add_argument("--output",type=Path,default=Path(__file__).with_name("mean-five-torsion-checks.json"))
    options = parser.parse_args()
    if not __debug__:
        raise RuntimeError("Checks require Python assertions enabled")
    trials,seed = options.trials,options.seed
    out = dict(seed=seed,trials=trials,
               scope="Exact finite identities and local counts only. No asymptotic claim is verified.",
               symbolic=symbolic_checks(),
               generators=generator_checks(seed,trials),
               chart=chart_checks(seed+1,3*trials),
               phases=phase_checks(seed+2,trials),
               complete_sums=fourier_fibres(),
               gauss=gauss_checks(),
               congruences=lattice_and_split_checks(seed+3,trials),
               local=local_mass_checks())
    options.output.write_text(json.dumps(out,indent=2,sort_keys=True)+"\n",encoding="utf-8")
    print(json.dumps({**out,"local":out["local"]["summary"]},indent=2,sort_keys=True))


if __name__=="__main__":
    main()
