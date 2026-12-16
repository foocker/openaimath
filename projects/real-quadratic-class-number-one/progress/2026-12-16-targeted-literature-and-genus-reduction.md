# 2026-12-16 Targeted literature check and genus-theory reduction

## Status

The requested assertion is Gauss's conjecture for real quadratic number fields. I found no accepted proof. The existing status assessment is supported by direct statements in H. Yokoi's 1990 paper (the publisher abstract says the problem is still unsolved), Dubois--Levesque's 1991 paper (the publisher abstract says Gauss's infinitude conjecture remains open), and the introduction of Hoque--Kotyada, arXiv:2008.03505, which states that the conjecture is still unresolved.

## Similar titles checked

- A. Biró, *Class number one problem for a family of real quadratic fields*, Mathematika (2022), [doi:10.1112/mtk.12164](https://doi.org/10.1112/mtk.12164). The paper studies an infinite family of discriminants (D_{n,b,c}). Its Theorem 1.1 says that if the class number is one and the fixed integer (N_0=5^2\cdot7\cdot41\cdot61\cdot1861) divides (b), then (b=0) and (c\in\{1,3,5,7,13,17\}). The paper explicitly says it cannot prove the analogous statement for (N_0=1), which is the class-number-one problem for the entire family. Thus the infinitude of the family itself is not an infinitude result for class number one.
- K. Lapkova, *Class number one problem for real quadratic fields of a certain type*, Acta Arith. 153 (2012), [doi:10.4064/aa153-3-4](https://doi.org/10.4064/aa153-3-4). The main theorem proves (h(d)>1) for a specified subfamily.
- V. J. Ramírez, *Prime producing quadratic polynomials associated with real quadratic fields of class-number one*, Period. Math. Hung. 86 (2022), [doi:10.1007/s10998-022-00487-1](https://doi.org/10.1007/s10998-022-00487-1). The paper gives a sufficient criterion involving prime values of a quadratic polynomial throughout an interval. It does not prove that infinitely many discriminants meet that prime-value hypothesis.
- A. Hoque and S. Kotyada, *Class number one problem for the real quadratic fields \(\mathbb Q(\sqrt{m^2+2r})\)*, [arXiv:2008.03505](https://arxiv.org/abs/2008.03505). Its introduction states the general conjecture remains unresolved, and its results concern particular parameterized families.

These checks address several potentially misleading titles. They do not constitute a proof that no result exists outside the sources searched.

## Genus-theory restriction on possible discriminants

Let \(D>0\) be a fundamental discriminant, and write it as a product of pairwise coprime prime discriminants
\[
 D=\delta_1\cdots\delta_t.
\]
Gauss genus theory gives
\[
 \mathrm{Cl}^+(\mathbb Q(\sqrt D))/\mathrm{Cl}^+(\mathbb Q(\sqrt D))^2
 \cong (\mathbb Z/2\mathbb Z)^{t-1},
\]
where \(\mathrm{Cl}^+\) is the narrow ideal class group. If the ordinary class number is one, then the narrow class number is either one or two, since the narrow-to-ordinary class number ratio is one or two. Therefore \(2^{t-1}\le2\), so \(t\le2\). Every real quadratic field of ordinary class number one consequently has a fundamental discriminant with at most two prime-discriminant factors.

This is only a restriction on candidates. It does not establish that any unbounded sequence of these candidates has class number one.

## Infinite partial result

There are infinitely many square-free \(d>1\) for which \(\mathbb Q(\sqrt d)\) has odd class number. Take primes \(p\equiv1\pmod4\), which are infinite by Dirichlet's theorem, and set \(d=p\). Then \(p\) is the fundamental discriminant and has one prime-discriminant factor. Genus theory gives
\[
 \mathrm{Cl}^+(\mathbb Q(\sqrt p))/\mathrm{Cl}^+(\mathbb Q(\sqrt p))^2=1.
\]
A finite abelian group with trivial quotient by its subgroup of squares has odd order. Hence the narrow class number is odd. Since it is either \(h\) or \(2h\), the ordinary class number \(h\) must also be odd.

Oddness does not force class number one. This partial theorem therefore leaves the original infinitude assertion unresolved.

## Analytic barrier retained

For fundamental \(D>0\), the class number formula is
\[
 2h_D R_D=\sqrt D\,L(1,\chi_D).
\]
Siegel's lower bound implies that \(h_D=1\) forces \(R_D\gg_\varepsilon D^{1/2-\varepsilon}\) for every fixed \(\varepsilon>0\), with an ineffective constant. Thus families with regulator \(O((\log D)^A)\) for fixed \(A\) cannot directly produce infinitely many solutions. The project has no construction controlling all ideal classes for infinitely many discriminants with the requisite regulator size.
