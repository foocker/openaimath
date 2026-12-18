# Independent constants in Reiter's monomial norm equation

By Qian Feng  
Version dated 18 December 2026  
Length of the current draft is 7 pages

## Main result

For a fixed nonzero polynomial $D\in\mathbb Q[x]$, consider identities

$$
A^2-DB^2=cx^e,\qquad A,B\in\mathbb Q[x],\quad c\in\mathbb Q^\times,\quad e\ge0.
$$

Let $W_D$ be the span of the rational square classes of $|c|$ arising from these identities. The main theorem proves that $\dim_{\mathbb F_2}W_D\le2$, except when $D=dx^{2r}$. In the exceptional case, $W_D$ has infinite dimension, while every nonzero rational specialization defines the same quadratic field $\mathbb Q(\sqrt d)$. Squarefree quadratic examples attain rank two. Substitution gives examples in every genus and realizes any prescribed pair of independent positive rational square classes.

The proof uses the divisor lattice on the normalization and a congruence modulo the conductor to account for repeated factors. The final section gives a separate rank bound for fixed functions on a fixed base curve.

## Relation to Reiter's work

Reiter's 1985 paper poses the question of three independent constants for one nonconstant $D$ and gives degree-dependent bounds. It cites his 1984 doctoral dissertation for the case $B_i=1$. Reiter's 1988 note, *Multivariable Polynomial Operations and the Monomial Norm Equation*, presents APL routines for sparse-polynomial arithmetic and an example of a quartic constant-norm equation obtained by coefficient elimination. It does not state a general square-class rank bound or a theorem on three independent constants. The main theorem here appears new relative to these checked sources. Broader literature review and independent proof verification remain outstanding.

## Compile

Run the following command in this directory with TeX Live installed.

```sh
latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex
```

All definitions, proofs, and references are contained in `main.tex`.
