# 2026-12-16 Open-problem and claim audit

## Conclusion

The requested statement is Gauss's conjecture on real quadratic fields of ordinary class number one. As of 2026-12-16, I found no accepted proof. The project should continue to mark the infinitude problem as open. I cannot responsibly provide the requested proof.

## Published sources confirming the status

- H. Yokoi, “Class number one problem for real quadratic fields (the conjecture of Gauss),” *Proceedings of the Japan Academy, Series A* 64 (1988), 53–55, [doi:10.3792/pjaa.64.53](https://doi.org/10.3792/pjaa.64.53). Its opening formulates the infinitude statement as Gauss's conjecture.
- H. Yokoi, “The fundamental unit and class number one problem of real quadratic fields with prime discriminant,” *Nagoya Mathematical Journal* 120 (1990), 51–59, [doi:10.1017/S0027763000003238](https://doi.org/10.1017/S0027763000003238). The publisher's abstract says the real-quadratic class-number-one problem is still unsolved.
- E. Dubois and C. Levesque, “On determining certain real quadratic fields with class number one and relating this property to continued fractions and primality properties,” *Nagoya Mathematical Journal* 124 (1991), 157–180, [doi:10.1017/S0027763000003822](https://doi.org/10.1017/S0027763000003822). The publisher's abstract explicitly states that Gauss's conjecture that infinitely many such fields exist remains open.
- J. Borwein Nevin, *A survey of results toward the class number problem for real quadratic fields* (M.Sc. thesis, University of British Columbia, 2015), [UBC cIRcle record](http://hdl.handle.net/2429/52861). Its abstract describes the real-quadratic number-field problem as open and surveys the Cohen–Lenstra heuristic work.

These are direct statements about the number-field problem, rather than an inference from a computational bound.

## Similar titles and recent claimed solutions

- T. A. Schmidt's “Infinitely Many Real Quadratic Fields of Class Number One,” *Journal of Number Theory* 54 (1995), 203–205, [doi:10.1006/jnth.1995.1112](https://doi.org/10.1006/jnth.1995.1112), is a title that can be misread in this context. C. Friesen and P. van Wamelen, “Class numbers of real quadratic function fields,” *Acta Arithmetica* 81 (1997), 45–55, [doi:10.4064/aa-81-1-45-55](https://doi.org/10.4064/aa-81-1-45-55), cite Schmidt while explicitly discussing fields of the form \(\mathbb F_p(t,\sqrt{M(t)})\); their introduction says Schmidt constructs degree-six polynomials over \(\mathbb F_p\) giving class-number-one function fields. This is the function-field analogue, not the number-field problem over \(\mathbb Q\).
- I. V. Nikolaev, “Lambert \(W\)-function and Gauss class number one conjecture,” [arXiv:2512.02232](https://arxiv.org/abs/2512.02232). Its claimed infinitude does not follow from the infinitude of units in a fixed real quadratic field. Powers of one unit remain in the same field, and the paper gives no injective construction of distinct fields with class number one from those units.
- I. V. Nikolaev, “Cohen-Lenstra heuristics and class number zeta function,” [arXiv:2612.15733](https://arxiv.org/abs/2612.15733). The argument does not establish the stated local factor or the claimed distribution. In particular, it passes from an asymptotic tail statement as a threshold tends to infinity to a probability at the fixed threshold 2, which is not justified. Its definition also leaves the limit indexed by \(\#h\) unspecified, then identifies counts for imaginary quadratic fields with a statistic over real quadratic prime discriminants without a proved correspondence. This is an unsupported preprint claim, not a verified resolution.

## Standard finite test and the remaining infinitude gap

For a real quadratic field of fundamental discriminant \(\Delta>0\), Minkowski's bound says every ideal class contains an integral ideal of norm at most \(\sqrt{\Delta}/2\). Thus, for each fixed \(\Delta\), class number one can be checked by a finite principality test. The bound grows with \(\Delta\), and this test gives no reason that it succeeds for infinitely many discriminants.

For prime discriminants \(p\equiv1\pmod4\), genus theory makes the narrow class group have odd order, hence the ordinary and narrow class numbers agree. An infinitude theorem even for this subfamily would suffice for the original problem. No such theorem was found. The existing project results on ideal coverage, tensors, continued-fraction matrices, and local norm tests do not supply a uniform construction or an infinite family passing the principality tests.

## Research boundary

The project contains substantial exploratory work, including the ATG notes and finite checks. This audit adds no new proof of their intermediate claims. The result of this work session is a verified status assessment and a record of the missing step, not a solution to Gauss's conjecture.

## Independent source checks on 2026-12-16

The bibliographic records for the Yokoi and Dubois–Levesque papers were checked against Crossref, and their abstracts were read on the Cambridge publisher pages. The 2015 UBC thesis record and abstract were checked through OpenAlex and the repository link. The Schmidt citation was traced to the Friesen–van Wamelen paper itself, whose introduction specifies the finite-field setting. These checks support the status assessment above; they do not independently review every argument in the project's exploratory manuscripts.

The two Nikolaev arXiv manuscripts were also read directly. In arXiv:2512.02232v1, the claimed infinitude is obtained by identifying Lambert-\( W\)-function roots with class-number-one quadratic fields, but the manuscript does not establish that the infinitely many roots give infinitely many distinct real quadratic number fields. In arXiv:2612.15733v1, the class-number count \(\#h\) is defined using imaginary quadratic fields, while conclusions are drawn about real quadratic prime discriminants. Its inference of a probability at the fixed threshold \(2\) from a tail asymptotic as the threshold tends to infinity is also invalid. Neither manuscript supplies a verified proof of the requested statement.
