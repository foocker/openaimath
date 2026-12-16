# 2026-12-16 Follow-up status and proof audit

## Conclusion

The requested statement is Gauss's conjecture that infinitely many real quadratic number fields have ordinary class number one. I found no accepted proof. The research task's target remains open, so I cannot supply a proof of the requested infinitude.

## Current and historical status evidence

- Harold M. Stark, “The Gauss class-number problems,” *Clay Mathematics Proceedings* 7 (2007), 247–256, Zbl 1130.11062. The zbMATH review by Franz Lemmermeyer explicitly lists proving the infinitude of real quadratic fields with class number one as an open problem and says Stark sketches ideas that might lead to a solution.
- H. Yokoi, “The fundamental unit and class number one problem of real quadratic fields with prime discriminant,” *Nagoya Mathematical Journal* 120 (1990), 51–59, DOI [10.1017/S0027763000003238](https://doi.org/10.1017/S0027763000003238). The publisher abstract states that the real-quadratic problem remains unsolved. This addresses the prime-discriminant subproblem.
- E. Dubois and C. Levesque, “On determining certain real quadratic fields with class number one and relating this property to continued fractions and primality properties,” *Nagoya Mathematical Journal* 124 (1991), 157–180, DOI [10.1017/S0027763000003822](https://doi.org/10.1017/S0027763000003822). The publisher abstract explicitly says Gauss's infinitude conjecture remains open.
- A. Biró, “Class number one problem for a family of real quadratic fields,” *Mathematika* 68 (2022), 1221–1232, DOI [10.1112/mtk.12164](https://doi.org/10.1112/mtk.12164). Its zbMATH review calls the general infinitude problem fundamentally deep and proves a result for a restricted parameter family with an extra divisibility hypothesis. It does not prove the general conjecture.

The 2026 zbMATH search found no later accepted general solution. A search of arXiv and zbMATH is evidence about the current status, not an exhaustive proof that no unpublished argument exists.

## Audit of recent direct claims

- I. V. Nikolaev, “Lambert W-function and Gauss class number one conjecture,” arXiv:2512.02232v1. In the proof of Corollary 1.2, infinitely many units in a real quadratic field are converted into infinitely many analytic roots. The argument does not prove that these roots generate infinitely many pairwise nonisomorphic quadratic fields. The roots arising from units of one fixed field can all correspond to that same field, so counting roots does not establish a count of distinct class-number-one fields.
- I. V. Nikolaev, “Cohen–Lenstra heuristics and class number zeta function,” arXiv:2612.15733v1. The manuscript defines its class-number counts using imaginary quadratic fields and then states conclusions about real quadratic prime-discriminant fields without a proved correspondence. It also infers a probability at the fixed threshold 2 from a tail asymptotic as the threshold tends to infinity. That inference is invalid. These manuscripts do not provide a verified solution.
- The 2026 paper “The classification of real quadratic fields which satisfy Hammarhjelm's condition,” arXiv:2606.31544, classifies fields satisfying an additional geometric condition. It does not classify all fields of class number one.
- Recent work on unit-generated orders, prime-producing polynomials, principal well-rounded ideals, and sparse equidistribution concerns special orders, families, or geometric statistics. None of the sources checked yields infinitely many distinct maximal real quadratic orders whose entire ideal class group is trivial.

## Rigorous partial results

Let \(\Delta>0\) be a fundamental discriminant. Factor it into pairwise coprime prime discriminants as \(\Delta=\delta_1\cdots\delta_t\). Gauss genus theory gives

\[
\left|\mathrm{Cl}^+(\mathbb Q(\sqrt\Delta))/\mathrm{Cl}^+(\mathbb Q(\sqrt\Delta))^2\right|=2^{t-1},
\]

where \(\mathrm{Cl}^+\) is the narrow class group. If the ordinary class number is one, the narrow class number is either one or two. Consequently \(2^{t-1}\leq 2\), so \(t\leq2\). This is a necessary restriction on candidate discriminants.

There are infinitely many square-free \(d>1\) for which the ordinary class number is odd. Indeed, there are infinitely many primes \(p\equiv1\pmod4\) by Dirichlet's theorem. Each is a positive fundamental discriminant with \(t=1\). Genus theory gives \(\mathrm{Cl}^+/\mathrm{Cl}^{+2}=1\), so the finite group \(\mathrm{Cl}^+\) has odd order. Since the narrow class number is either \(h\) or \(2h\), the ordinary class number \(h\) is odd. This does not imply \(h=1\).

For each fixed \(\Delta\), Minkowski's bound gives a finite class-number-one test because every ideal class contains an integral ideal of norm at most \(\sqrt\Delta/2\). The bound grows with \(\Delta\), so these individual tests do not establish an infinite family.

## Regulator barrier

The class number formula is

\[
2h_\Delta R_\Delta=\sqrt\Delta\,L(1,\chi_\Delta),
\]

where \(R_\Delta=\log\varepsilon_\Delta\). Siegel's lower bound implies that if \(h_\Delta=1\), then for each fixed \(\epsilon>0\), \(R_\Delta\gg_\epsilon \Delta^{1/2-\epsilon}\), with an ineffective constant. Thus any family whose regulators are \(O((\log\Delta)^A)\), for fixed \(A\), contains only finitely many class-number-one fields.

The zbMATH review of S. I. Katayama and S. Katayama, “On bounds for fundamental units of real quadratic fields,” *Journal of Number Theory* 46 (1994), 385–390, DOI [10.1006/jnth.1994.1020](https://doi.org/10.1006/jnth.1994.1020), says their theorem makes Gauss's infinitude conjecture equivalent to a sufficiently strong large-fundamental-unit condition among the class-number-one fields. The review leaves the exact threshold in a function \(f(M,\Delta)\). I have not recovered the primary paper, so no sharper statement is asserted here.

## Remaining gap

The odd-class-number theorem does not force class number one. Genus theory only restricts a class-number-one discriminant to at most two prime-discriminant factors. Neither the regulator formula, the finite Minkowski test, nor the restricted-family results provide infinitely many discriminants for which every ideal class is principal. That is the unresolved step in the prompt.
