# Small ideal classes, arithmetic tensors, and a local–global obstruction

**Qian Feng · 15 December 2026 · eight-page English research note**

This note gathers four internally checked results relevant to the real quadratic class-number-one problem.

1. A weighted coverage theorem for primitive ideals of norm at most \(c\sqrt D\), with explicit limiting mass. For \(c=1/7\), the lower bound on the represented proportion is greater than \(0.5104\).
2. Approximate uniformity of the product class of two independently weighted small ideals, and a principality tensor whose flattening ranks equal \(h/|G[m]|\).
3. For prime discriminant \(p\equiv1\pmod4\), the continued-fraction reduction cycles count the narrow classes. Genus theory gives odd narrow class number for a prime discriminant, so it equals the ordinary class number. An ATG-style determinant argument then gives an exact low-rank approximation criterion for \(h=1\).
4. In \(\mathbb Q(\sqrt{229})\), the ideal \(\mathfrak p=(3,(11+\sqrt{229})/2)\) is nonprincipal. Its norm-\(3\) equation has a solution in the local completion of \(\mathfrak p\) at every place, but none globally in \(\mathfrak p\).

The note does **not** prove that infinitely many real quadratic fields have class number one. The matrix criterion has no known construction for infinitely many primes and is not presented as an efficient algorithm. The tensor entries themselves involve global principality. Correctness and literature priority have not been independently reviewed.

The accompanying project script projects/real-quadratic-class-number-one/artifacts/check_class_structure_atg.py checks the exact reduced cycles for \(D=229\), local arithmetic, the displayed class-number-one roundings for sample primes, and the numerical coverage constant. These finite checks do not replace the analytic proofs.

The paper was compiled from main.tex to the archived main.pdf with pdfLaTeX. Metadata lists the author and the internal-verification status. No new cost estimate is recorded.
