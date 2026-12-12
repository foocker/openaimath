# Proof status, December 12, 2026

The note gives an unconditional argument for the requested logarithmic upper bound for ordinary maximal-order class groups, including even positive fundamental discriminants. I found no unresolved proof gap on rederiving the estimates. This is a draft, not an independent referee verdict, a priority claim or a publication recommendation. It gives neither a bounded mean nor an asymptotic, and does not resolve the class-number-one conjecture.

The sources within this project are `baf37c5e54a76d86`, `2cb7e2f0b7ae4fc2` and `d77c9bd00449c79c` (unshifted case only). The manuscript proves the estimates rather than citing those records as authority.

- The two lattice choices are made before taking traces. The common ramified prime calculation works at 2; rational generators are counted separately. Recovering the ideal suffices, with no count of units.
- The divisor lemma removes content explicitly, discards only finitely many small primes at logarithmic cost, and uses a primitive line restriction for each remaining prime. Interpolation bounds distinct root classes, not the number of roots modulo the full prime power. Only short divisors are averaged over the box.
- The earlier invalid extension of the differenced count is not used. Both dyadic lower bounds remain in force through division by the reduced coordinates. Only the resulting vector count is enlarged. The zero frequency pays the full summed kernel bound.
- Degenerate pairs use a nonzero cubic with controlled content. In the other case the direct weight is averaged over frequencies, the reciprocal over primitive ratios, then the resultant over vectors. The second moment of the coordinate gcd uses the missing sides for support two. Short boxes instead use the first moment and a power loss smaller than the available saving.
- Chan and Koymans, Theorem 1.2, is the real-field benchmark checked here. Pagano's December 3 manuscript, Theorem 1.1 and Appendix C, was consulted in the project copy. Its imaginary-field mean is not used as a theorem in the proof. The literature check does not establish priority or validate that manuscript independently.

Build from this directory with `pdflatex -halt-on-error main.tex` twice. References are included from `references.tex`.
