# Zarankiewicz’s conjecture

**Problem.** Prove or disprove that for all positive integers $m,n$,

$$
\operatorname{cr}(K_{m,n}) =
\left\lfloor\frac m2\right\rfloor
\left\lfloor\frac{m-1}2\right\rfloor
\left\lfloor\frac n2\right\rfloor
\left\lfloor\frac{n-1}2\right\rfloor.
$$

Here $\operatorname{cr}(G)$ is the ordinary crossing number in the plane.
Edges may be simple continuous arcs. Their interiors avoid vertices and meet
only in finitely many proper crossings, with no triple crossings. We count
each crossing point, including repeated crossings of the same pair of edges.

**Answer.** The conjecture is true. The proof below follows OpenAI,
[*The crossing number of complete bipartite graphs*](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/The-crossing-number-of-complete-bipartite-graphs-September-23-2026/paper.pdf)
(September 23, 2026), Theorem 1.1. We give the argument here, using winding
numbers to derive the signed intersection identity in Section 3 of the paper.

Write the two vertex classes as $a_1,\ldots,a_m$ and $b_1,\ldots,b_n$, and set

$$
d_r=\left\lfloor\frac r2\right\rfloor
    \left\lfloor\frac{r-1}2\right\rfloor
   =\binom{\lfloor r/2\rfloor}{2}+\binom{\lceil r/2\rceil}{2}.
$$

Our goal is to prove $\operatorname{cr}(K_{m,n})=d_m d_n$.

## 1. A drawing with exactly $d_m d_n$ crossings

Place the $a_i$ on the vertical axis and the $b_p$ on the horizontal axis,
splitting each class as evenly as possible between its two rays. Keep the
vertices distinct and away from the origin. Draw all edges as straight
segments. Choose the distances to the origin generically so no three edge
interiors meet. Indeed, a concurrent triple would have six distinct endpoints,
and moving one endpoint of the third segment avoids the intersection of the
first two. There are only finitely many such conditions to avoid.

Each edge interior stays in one open quadrant. If the bounding rays of a
quadrant carry $u$ and $v$ vertices, choosing two vertices on each gives a
convex quadrilateral. Its diagonals are the unique crossing pair on these
four vertices. Thus the quadrant contributes $\binom u2\binom v2$ crossings.
Summing over the four quadrants gives $d_m d_n$. This also proves equality
when either class has size at most two, since then the product is zero.

## 2. From a drawing to matrices

Assume $m,n\ge 3$. Choose a drawing $D$ with the minimum number $c(D)$ of
crossings. We may take the edges polygonal, straight near vertices and
crossings, with no crossings between edges sharing an endpoint. The reduction
for continuous arcs is given at the end.

The **star** at $a_i$ consists of the $n$ edges from $a_i$. For $i\ne k$ let
$c_{ik}$ count the crossings between the stars at $a_i$ and $a_k$. Every
crossing occurs in two ordered pairs of stars, so $\sum_{i\ne k}c_{ik}=2c(D)$.

For odd $n$ we will construct square matrices $R_{ik}$ of size $d_n$ such that

$$
R_{ik}=X_i-Y_k,\qquad
\operatorname{rank}R_{ii}=d_n,\qquad
\operatorname{rank}R_{ik}\le c_{ik}\quad(i\ne k).
$$

The point of the difference form is that it forces a lower bound on the
**sum** of the off-diagonal ranks. This lets us count crossings without
requiring any particular two stars to cross.

### Signed crossings and the order at a vertex

Orient each edge $ip$ from $a_i$ to $b_p$. For edges $e,f$ let $I(e,f)$
be the sum of the signs of their interior crossings, positive when the
ordered directions of $e,f$ give the positive orientation of the plane.
Set $I(e,e)=0$.

At each vertex $v$, choose a gap and list the incident edges in
counterclockwise order starting there, using the rays pointing away from $v$.
Let $T_v(e,f)$ be $1$ if $e$ precedes $f$, $-1$ if it follows $f$, and $0$
if $e=f$ or either edge is absent at $v$. Define

$$
J(e,f)=I(e,f)+\frac12\sum_v T_v(e,f),\qquad
J^{ik}_{pq}=J(ip,kq).
$$

Call a matrix **additive** if its $(p,q)$ entry has the form $r_p+t_q$.
We claim that for all $i,k$ the matrix

$$
H^{ik}=J^{ik}-J^{i1}-J^{1k}+J^{11}
\tag{1}
$$

is additive. The half in the definition of $J$ is what makes this true even
when the cycles used below share edges with the stars.

### Why the endpoint correction works

Traverse an oriented graph cycle $C$, writing $z_e=1$ or $-1$ according as
the traversal uses edge $e$ forward or backward, and $z_e=0$ otherwise.
Let $w(v)$ be the winding number of the drawn cycle at a point in the chosen
gap very close to $v$. The winding number is locally constant off the cycle
and jumps by $+1$ on crossing an oriented strand from right to left. These
facts also hold for a self-intersecting polygonal cycle. For instance, cone
its successive segments to a generic point and sum the signed indicator
functions of the resulting oriented triangles. The auxiliary sides cancel,
leaving exactly the stated jumps across the cycle.

For an edge $f$ incident to $v$, let $W_v(f)$ be the mean of the winding
numbers immediately on the two sides of its ray near $v$. Put $\sigma_v=1$
at an $a$-vertex and $\sigma_v=-1$ at a $b$-vertex. Moving counterclockwise
from the gap across ray $e$ changes the winding number by $\sigma_v z_e$.
Thus we count all rays before $f$ and half the jump at $f$. Since the signed
flow at $v$ is zero, $\sum_{e\ni v}\sigma_v z_e=0$, this gives

$$
W_v(f)=w(v)+\sigma_v\left(\sum_{e\text{ before }f}z_e+\frac{z_f}{2}\right)
      =w(v)+\frac{\sigma_v}{2}\sum_e z_e T_v(e,f).
$$

Now travel along $f=kq$ from $a_k$ to $b_q$. The mean of the two side
values stays constant between crossings, even around a bend. At a crossing
with $e$ both side values change by the same signed jump, weighted by $z_e$.
If $C$ itself uses $f$, its own strand contributes a constant difference
between the two sides and no jump along the strand. Consequently

$$
W_{b_q}(f)-W_{a_k}(f)=\sum_e z_e I(e,f).
$$

Substitution, using the opposite signs of $\sigma$ at the two ends, yields

$$
\sum_e z_e J(e,kq)=w(b_q)-w(a_k).
\tag{2}
$$

For $i\ne1$ and $p\ne p'$, take the cycle
$a_i,b_p,a_1,b_{p'},a_i$. Subtract (2) for $1q$ from (2) for $kq$. We get

$$
H^{ik}_{pq}-H^{ik}_{p'q}=w(a_1)-w(a_k),
$$

which is independent of $q$. Hence every row differs from the first by a
constant, so $H^{ik}_{pq}=H^{ik}_{p1}+H^{ik}_{1q}-H^{ik}_{11}$. This proves
(1), including the trivial case $i=1$ when $H^{ik}=0$.

## 3. A matrix for each pair of stars

Suppose $n=2s+1$ and put $d=s^2=d_n$. We need a linear map $\Phi$ from
$n\times n$ matrices to $d\times d$ matrices that kills additive matrices,
so that (1) becomes an exact equality after applying $\Phi$.

Choose distinct real numbers $x_1,\ldots,x_n$ once for all stars. Define

$$
F(t)=\prod_{p=1}^n(t-x_p),\qquad
h_{pq}=(x_p^a x_q^b)_{0\le a,b<s}\in\mathbb R^d,
$$

where $h_{pq}$ is a column vector. Set

$$
B_{pq}=\frac{x_p-x_q}{F'(x_p)F'(x_q)}h_{pq}h_{pq}^{\mathsf T},
\qquad
\Phi(M)=\sum_{p,q=1}^n M_{pq}B_{pq}.
\tag{3}
$$

Each $B_{pp}$ is zero, and every other $B_{pq}$ has rank one. Moreover,
for every polynomial $A$ of degree at most $n-2$,

$$
\sum_{p=1}^n\frac{A(x_p)}{F'(x_p)}=0.
$$

Indeed, compare the coefficients of $t^{n-1}$ in the Lagrange formula
$A(t)=\sum_p A(x_p)F(t)/((t-x_p)F'(x_p))$. Each entry of the numerator
$(x_p-x_q)h_{pq}h_{pq}^{\mathsf T}$ has degree at most $2s-1=n-2$ in
either variable separately. Applying the identity with the other variable
fixed gives $\sum_p B_{pq}=0$ for each $q$ and $\sum_q B_{pq}=0$ for
each $p$. This proves that
$\Phi$ kills every additive matrix as well as every diagonal matrix.

### The image of every vertex order is invertible

Let $S$ have entries $1/2$ above the diagonal, $-1/2$ below it, and zero
on it. Subtract $1/2$ from each entry in the first $s+1$ rows and add
$1/2$ to each entry in the remaining rows. These row operations add an
additive matrix. We can also discard the new diagonal without changing
$\Phi(S)$. The only entries left are

$$
\begin{array}{c|c}
\text{positions }(p,q)&\text{value}\\ \hline
1\le q<p\le s+1&-1\\
s+1<p<q\le 2s+1&+1
\end{array}
$$

Call the union of these two triangles $Q_s$. It contains
$\binom{s+1}{2}+\binom{s}{2}=s^2$ positions.

**Interpolation claim.** The columns $h_{pq}$ with $(p,q)\in Q_s$ form a
basis of $\mathbb R^{s^2}$.

To prove this, suppose a polynomial $P(u,v)$ of degree at most $s-1$ in
each variable vanishes at all $(x_p,x_q)$ indexed by $Q_s$. We show $P=0$
by induction. For $s=1$ a constant vanishes at one point. For $s>1$, row
$p=s+1$ gives $s$ roots of $P(x_{s+1},v)$, so $u-x_{s+1}$ divides $P$.
After division, column $q=1$ gives $s-1$ roots in $u$ at $x_2,\ldots,x_s$
for a polynomial of degree at most $s-2$. Hence

$$
P(u,v)=(u-x_{s+1})(v-x_1)G(u,v),
$$

where $G$ has degree at most $s-2$ in each variable. Neither factor vanishes
on the remaining positions $2\le q<p\le s$ and $s+2\le p<q\le 2s+1$.
These are precisely the two triangles for $s-1$ after swapping coordinates
and listing the nodes in the order

$$
x_{s+2},\ldots,x_{2s+1},x_2,\ldots,x_s.
$$

Induction applied to $G(v,u)$ gives $G=0$. Thus the only coefficient vector
orthogonal to all the indicated columns is zero, proving the claim.

Let $A$ be the square matrix of those columns. Equation (3) now writes
$\Phi(S)=A\Lambda A^{\mathsf T}$, where the diagonal entries of $\Lambda$
are the nonzero weights $(x_p-x_q)/(F'(x_p)F'(x_q))$ multiplied by the
signs in the table. Hence $\Phi(S)$ is invertible. For an arbitrary vertex
order $\pi(1),\ldots,\pi(n)$, reindex the same sum using the nodes
$x_{\pi(1)},\ldots,x_{\pi(n)}$. The interpolation argument only required
distinct nodes, so the **same map** works for every order.

### Applying the map to the drawing

Put $R_{ik}=\Phi(J^{ik})$. By (1),

$$
R_{ik}=R_{i1}+R_{1k}-R_{11}=X_i-Y_k,\qquad
X_i=R_{i1},\quad Y_k=R_{11}-R_{1k}.
$$

Edges at $a_i$ do not cross one another. Thus $J^{ii}$ is precisely the
half-sign matrix of their order, so $\operatorname{rank}R_{ii}=d$.

For $i\ne k$ any endpoint contribution at $b_p$ lies on the diagonal of
$J^{ik}$ and disappears under $\Phi$. Each interior crossing between the
two stars contributes a single signed rank-one matrix $\pm B_{pq}$.
By rank subadditivity, $\operatorname{rank}R_{ik}\le c_{ik}$. This remains
valid if some contributions cancel.

## 4. The rank inequality

**Lemma.** Let $X_1,\ldots,X_m,Y_1,\ldots,Y_m$ be real $d\times d$
matrices. If every $X_i-Y_i$ is invertible, then

$$
\sum_{i\ne j}\operatorname{rank}(X_i-Y_j)\ \ge\ 2d_m d.
\tag{4}
$$

**Proof.** We first prove a statement about subspaces. Let $W$ have
dimension $N$ over $\mathbb R$, and suppose that subspaces $U_i,V_i$ of
$W$ satisfy $U_i\cap V_i=\{0\}$ for $1\le i\le m$. We claim

$$
\sum_{i,j=1}^m\dim(U_i\cap V_j)
\ \le\ \left\lfloor\frac{m^2}{4}\right\rfloor N.
\tag{5}
$$

### Encoding intersections by interpolation

Choose distinct real numbers $t_1,\ldots,t_m$. For a subspace $Z\subseteq W$
let $\mathcal P_h(Z)$ be the space of polynomials $P$ of degree at most $h$
with coefficients in $Z$ satisfying $P(t_i)\in U_i$ for every $i$. Put
$\mathcal P_{-1}(Z)=\{0\}$ and write

$$
k_h(Z)=\dim\mathcal P_h(Z)-\dim\mathcal P_{h-1}(Z),\qquad
E_h(Z,t)=\{P(t)\mid P\in\mathcal P_h(Z)\}.
$$

At any $t$ outside the nodes, evaluation has kernel
$(\xi-t)\mathcal P_{h-1}(Z)$, where $\xi$ is the polynomial variable.
Indeed, division by $\xi-t$ preserves the constraints since $t_i-t\ne0$.
It follows that $\dim E_h(Z,t)=k_h(Z)$ there.

At all $m$ nodes together, interpolation identifies $\mathcal P_{m-1}(Z)$
with $\bigoplus_i(U_i\cap Z)$. Each tuple of allowed values has a unique
interpolating polynomial of degree below $m$, obtained coordinate by
coordinate in $Z$. Telescoping gives

$$
\sum_{h=0}^{m-1} k_h(Z)=\sum_{i=1}^m \dim(U_i\cap Z).
\tag{6}
$$

### Counting zeros of a determinant

Fix a point $t_*$ outside the nodes. The spaces $E_h(W,t_*)$ are nested.
Starting with no columns, at each stage $h=0,\ldots,m-1$ choose polynomials
in $\mathcal P_h(W)$ whose values at $t_*$ extend the previous basis to a
basis of $E_h(W,t_*)$. The number added is
$\ell_h=k_h(W)-k_{h-1}(W)$, with $k_{-1}(W)=0$.

Through stage $h$ the resulting polynomial matrix has $k_h(W)$ columns
independent at $t_*$. Choose a square minor $\Delta_h$ using all these
columns that is nonzero at $t_*$, using $1$ for the empty minor.
A column added at stage $e$ has degree at most $e$, so

$$
\deg\Delta_h\le\sum_{e=0}^h e\ell_e.
\tag{7}
$$

Fix $j$ and project by $\pi_j\colon W\to W/V_j$. Away from the nodes,
$E_h(V_j,t)$ is a $k_h(V_j)$-dimensional subspace of $E_h(W,t)$ killed
by the projection. Therefore

$$
\dim\pi_j E_h(W,t)\le k_h(W)-k_h(V_j).
$$

This upper bound persists at $t_j$. To see this, evaluate a fixed basis
of $\mathcal P_h(W)$ at the variable $t$ and project its columns. Every
minor larger than the bound vanishes for infinitely many $t$, hence
vanishes identically. At $t_j$ all the values lie in $U_j$, on which
$\pi_j$ is injective by $U_j\cap V_j=\{0\}$. The selected columns at
$t_j$ thus span a space of dimension at most $k_h(W)-k_h(V_j)$, and
restricting to the rows of the minor cannot increase that dimension.
The square matrix defining $\Delta_h$ has nullity at least $k_h(V_j)$ at $t_j$.

A square polynomial matrix with nullity at least $q$ at $t_j$ has
determinant divisible by $(\xi-t_j)^q$. Use $q$ independent kernel vectors
as the first columns of a constant invertible change of basis. The first
$q$ transformed columns vanish at $t_j$, each contributing one factor,
and the determinant changes only by a nonzero constant. Since the nodes
are distinct, (7) now gives

$$
\sum_{j=1}^m k_h(V_j)\le\deg\Delta_h\le\sum_{e=0}^h e\ell_e.
$$

Sum over $h=0,\ldots,m-1$ and use (6) with $Z=V_j$. A column added at
stage $e$ is counted at $m-e$ stages, so

$$
\begin{aligned}
\sum_{i,j}\dim(U_i\cap V_j)
&\le \sum_{e=0}^{m-1}e(m-e)\ell_e\\
&\le \left\lfloor\frac{m^2}{4}\right\rfloor
     \sum_{e=0}^{m-1}\ell_e
\le \left\lfloor\frac{m^2}{4}\right\rfloor N.
\end{aligned}
$$

The last step uses $\sum_e\ell_e=\dim E_{m-1}(W,t_*)\le N$. This proves (5).

### Returning to matrices

In $W=\mathbb R^d\oplus\mathbb R^d$ take $U_i$ and $V_j$ to be the graphs
of $X_i$ and $Y_j$. A vector $(v,X_i v)$ lies in $V_j$ exactly when
$(X_i-Y_j)v=0$. Hence $\dim(U_i\cap V_j)=d-\operatorname{rank}(X_i-Y_j)$,
and the diagonal intersections are zero by hypothesis. Applying (5) with
$N=2d$ and removing the $m$ diagonal ranks, each equal to $d$, gives

$$
\sum_{i\ne j}\operatorname{rank}(X_i-Y_j)
\ge \left(m^2-m-2\left\lfloor\frac{m^2}{4}\right\rfloor\right)d
=2d_m d.
$$

The coefficient is $2r(r-1)$ for $m=2r$ and $2r^2$ for $m=2r+1$.
This proves (4).

## 5. The lower bound and equality

For odd $n\ge3$, apply (4) to the matrices in Section 3 with $d=d_n$.
Counting ordered pairs of stars gives

$$
2d_m d_n\le \sum_{i\ne k}\operatorname{rank}R_{ik}
\le\sum_{i\ne k}c_{ik}=2c(D).
$$

For even $n=2s\ge4$, delete each $b_p$ in turn. Every resulting drawing
of $K_{m,n-1}$ has at least $d_m d_{n-1}$ crossings by the odd case.
Each original crossing involves two distinct $b$-vertices, so it survives
exactly $n-2$ deletions. Consequently

$$
(n-2)c(D)\ge n d_m d_{n-1}=(n-2)d_m d_n,
$$

since $d_{2s-1}=(s-1)^2$ and $d_{2s}=s(s-1)$. Thus both parities give
$c(D)\ge d_m d_n$. Together with the drawing and zero cases in Section 1,
this proves

$$
\boxed{\operatorname{cr}(K_{m,n})=d_m d_n\quad\text{for all }m,n\ge1.}
$$

## Appendix. Why the drawing reductions preserve the minimum

**Polygonal edges.** Mark every vertex and crossing. Around the parameter
of each mark on each incident arc choose a small interval, with disjoint
closures along each arc. The rest of that arc is compact and avoids the
mark. Hence we can choose disjoint closed round disks centered at the marks
so small that each visit to a disk is in the prescribed interval and no
unrelated arc enters it.

On each incident arc remove the portion from its first to its last visit
to the disk, including any excursions in between. At a vertex this means
cutting off the initial or terminal portion. The remaining pieces are
disjoint compact arcs with distinct boundary endpoints and interiors
outside all disks. Give them disjoint open neighborhoods. Within each
neighborhood we can replace its arc by a simple polygonal path that meets
the disks only at the original endpoints. To see this, draw a short radial
segment outward from each endpoint. A small open sector just outside the
circle contains both the tip of this segment and nearby points of the
arc, so we can connect them within the sector. This gives a path between
the tips in the open region outside the disks and inside the neighborhood.
Replace it by a polygonal path by subdividing it into pieces lying in open
balls contained in that region and joining successive endpoints by segments.
Attach the radial segments, subdivide at intersections and overlap endpoints,
and take a simple path in the resulting finite graph to erase any loops.

Inside a vertex disk join the boundary endpoints to the center by radii.
Inside a crossing disk reconnect each pair by a chord. The two chords
cross at most once, so this creates no extra crossings. The resulting
drawing is polygonal and straight near every vertex and crossing.

**Adjacent edges.** If two edges from $v$ cross, swap their initial
portions from $v$ up to a small disk around that crossing. Connect the
swapped portions to the original tails inside the disk. The new pairs
of boundary points are adjacent, so disjoint chords remove the crossing.
Each exterior track is still used exactly once between the two walks.
Erase loops in either walk by deleting the portion between repeated visits
to a point. Any new turn occurs at a self-intersection of that walk,
where there is no third strand. Other retained crossings stay transverse.
The two edges now have their original endpoints and the crossing count
has strictly decreased. A minimum drawing therefore admits the form used
in Section 2.
