# Proof and revision status

Qian Feng is listed as manuscript author.  
The current version is dated 18 December 2026.  
This is a polished English draft, with mathematical arguments awaiting independent verification.

## Scope

- Square classes are taken from $|c|$, and $A,B$ range over arbitrary polynomials in $\mathbb Q[x]$.
- The main theorem bounds $\dim_{\mathbb F_2} W_D$ by two except when $D=dx^{2r}$. In that exceptional case the rank is infinite, while every nonzero rational specialization defines $\mathbb Q(\sqrt d)$.
- The theorem concerns polynomial identities. It does not establish a distribution result for specialized fields or a class-number-one infinitude result.

## Revision and checks

- Revised the abstract and opening section to state the contribution, exceptional family, and relation to Reiter's results more precisely.
- Corrected the description of Reiter's $B_i=1$ result and cited the 1984 dissertation to which the 1985 paper refers.
- Read Reiter's 1988 article in full. It presents sparse-polynomial APL operations and a quartic constant-norm example found through coefficient elimination. It contains no general square-class rank bound or three-independent-constants theorem.
- Compiled `main.tex` with `latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex`. The resulting PDF has seven pages and no unresolved references or LaTeX layout warnings.

The mathematical proof has not been independently certified. In particular, the divisor-lattice identification, conductor congruence, exceptional-family construction, and fixed-curve proposition should receive expert review. The priority search beyond the references documented in `INNOVATION-AUDIT.md` is also incomplete.
