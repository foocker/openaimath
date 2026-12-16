# Independent source audit and rigorous partial result

## Outcome

The requested statement is Gauss's conjecture for real quadratic number fields. The source checks below give no proof of it. I verified that several superficially relevant results concern restricted families or contain a gap when used to infer infinitely many fields.

## Primary-source checks

- Azizul Hoque and Srinivas Kotyada, *Class number one problem for the real quadratic fields* \(\mathbb Q(\sqrt{m^2+2r})\), arXiv:2008.03505 (2020). The introduction states that Gauss's infinitude conjecture is unresolved. The theorem proves nonprincipality of a specified split prime ideal for a restricted parameter family.
- Andr\'as Bir\'o, *Class number one problem for a family of real quadratic fields*, *Mathematika* 68 (2022), 1221--1232, DOI [10.1112/mtk.12164](https://doi.org/10.1112/mtk.12164). The theorem treats discriminants \(D_{n,b,c}\) under the extra condition \(N_0\mid b\), with fixed \(N_0=5^2\cdot7\cdot41\cdot61\cdot1861\). The paper explicitly says it cannot establish the analogous assertion for \(N_0=1\), which is the full class-number-one problem in that family. The fact that the family of discriminants is infinite does not imply infinitely many members have class number one.
- H. Yokoi, *The fundamental unit and class number one problem of real quadratic fields with prime discriminant*, *Nagoya Math. J.* 120 (1990), 51--59, DOI [10.1017/S0027763000003238](https://doi.org/10.1017/S0027763000003238). The publisher abstract says the real-quadratic problem is still unsolved. This is a direct status statement for the prime-discriminant subproblem.

## Review of two recent claimed solutions

- I. V. Nikolaev, *Lambert \(W\)-function and Gauss class number one conjecture*, arXiv:2512.02232v1. In the proof of Corollary 1.2, infinitely many units in a real quadratic field are mapped to infinitely many values of an analytic expression involving Lambert \(W\). The argument then identifies this with infinitely many class-number-one fields. It does not prove that those values are algebraic generators of real quadratic fields, or that they yield infinitely many distinct quadratic fields. The displayed unit-to-root injectivity alone gives no such conclusion. The corollary therefore does not establish the claimed infinitude.
- I. V. Nikolaev, *Cohen--Lenstra heuristics and class number zeta function*, arXiv:2612.15733v1. The paper defines \(\#h\) using imaginary quadratic fields, then draws conclusions about real quadratic fields \(\mathbb Q(\sqrt p)\). Its asserted class-number-one proportion also uses a tail asymptotic as a variable tends to infinity to infer the probability at the fixed value \(2\). Such a tail asymptotic does not determine the mass at a fixed small value. Neither inference is justified in the manuscript.

These checks are a targeted audit, not a claim that every proof in those manuscripts has been reviewed.

## Genus-theory restriction

Let \(D>0\) be a fundamental discriminant, and factor it into pairwise coprime prime discriminants as
\[
D=\delta_1\cdots\delta_t.
\]
Gauss genus theory for the narrow class group gives
\[
\left|\mathrm{Cl}^+(\mathbb Q(\sqrt D))/\mathrm{Cl}^+(\mathbb Q(\sqrt D))^2\right|=2^{t-1}.
\]
The narrow class number is either the ordinary class number \(h(D)\) or \(2h(D)\). Thus, if \(h(D)=1\), then \(|\mathrm{Cl}^+|\le 2\), so \(2^{t-1}\le 2\) and \(t\le2\). This is a necessary restriction on a solution, not an infinitude argument.

## An infinite partial result

There are infinitely many square-free \(d>1\) for which the ordinary class number of \(\mathbb Q(\sqrt d)\) is odd. Take primes \(p\equiv1\pmod4\). There are infinitely many by Dirichlet's theorem, and \(p\) is the fundamental discriminant of \(\mathbb Q(\sqrt p)\). Here \(t=1\), so genus theory says
\[
\mathrm{Cl}^+(\mathbb Q(\sqrt p))/\mathrm{Cl}^+(\mathbb Q(\sqrt p))^2=1.
\]
For a finite abelian group, surjectivity of the squaring map is equivalent to odd order. Hence the narrow class number is odd. Since it is either \(h(p)\) or \(2h(p)\), the ordinary class number is odd as well.

Oddness does not imply class number one. No argument here gives an unbounded sequence with \(h(p)=1\).

## Analytic obstruction for small-regulator families

For a positive fundamental discriminant, the real quadratic class number formula is
\[
2h(D)R_D=\sqrt D\,L(1,\chi_D),
\]
where \(R_D\) is the regulator. Siegel's lower bound implies that, for each fixed \(\varepsilon>0\), a class-number-one field must satisfy
\[
R_D\gg_\varepsilon D^{1/2-\varepsilon}.
\]
The implied constant is ineffective. In particular, any family with \(R_D=O((\log D)^A)\), for fixed \(A\), contains only finitely many class-number-one fields. This rules out some elementary Pell-unit families as direct solutions, while leaving the general conjecture open.

## Remaining gap

The project has finite class-number tests, necessary genus restrictions, and several conditional or family-specific results. None supplies infinitely many distinct fundamental discriminants whose every ideal class is principal. That is precisely the unresolved step in the requested statement.
