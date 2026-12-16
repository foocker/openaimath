# 2026-12-16 ArXiv sweep and regulator barrier

## Literature search

An additional arXiv API search on 2026-12-16 used the phrases “Gauss conjecture,” “real quadratic fields” with “class number,” and “Gauss class number one.” It found the two direct claims already discussed in the open-problem audit, along with papers on real quadratic function fields, explicit parameter families, class-number divisibility, and class-number bounds. No accepted number-field proof appeared in this search.

- arXiv:2512.02232v1, *Lambert \(W\)-function and Gauss class number one conjecture*, directly claims a solution. The prior audit explains why its passage from infinitely many roots to infinitely many distinct class-number-one fields is not established.
- arXiv:2612.15733v1, *Cohen–Lenstra heuristics and class number zeta function*, claims a distribution and a 3/4 proportion. The prior audit identifies a mismatch between the fields used to define its count and the real quadratic fields in its conclusion, as well as an invalid fixed-threshold inference.
- arXiv:2506.21301v2 proves that at least \(X^{1/2-\varepsilon}\) real quadratic fields have class number \(\ll \sqrt D/(\log D)^2\log\log D\). This upper bound grows with \(D\), so it does not imply class number one.
- arXiv:2612.21176 concerns effective reduction and finite class-number computation. Its abstract does not claim an infinitude theorem for class number one.
- arXiv:2412.06351v2 studies an explicit discriminant family with regulator asymptotic to a constant multiple of \((\log D)^2\), and gives criteria for class number greater than one. It does not claim to prove the requested infinitude.

These searches are a literature check, not a proof that no result exists outside the indexed sources.

## Necessary regulator size

For every positive fundamental discriminant \(D\), the analytic class number formula is
\[
  2h_D R_D=\sqrt D\,L(1,\chi_D),
\]
where \(R_D=\log\epsilon_D\) is the regulator. Siegel's lower bound gives \(L(1,\chi_D)\gg_\varepsilon D^{-\varepsilon}\) for each fixed \(\varepsilon>0\), with an ineffective constant. Hence a field with \(h_D=1\) must have
\[
  R_D\gg_\varepsilon D^{1/2-\varepsilon}.
\]
In particular, a family with \(R_D=O((\log D)^A)\) for any fixed \(A\) can contain only finitely many class-number-one fields. Fixed-period continued-fraction families have logarithmic-size regulators, so they cannot directly provide the desired infinite family. This observation does not rule out the general conjecture because regulators outside such families can be much larger.

The regulator barrier clarifies why infinitely many units in one fixed field, or a logarithmic lower bound for regulators across varying fields, is insufficient. A proof still needs infinitely many distinct discriminants with nearly square-root-size regulators and enough control of \(L(1,\chi_D)\) to force \(h_D=1\). No such construction was found in the sources checked or the project notes.
