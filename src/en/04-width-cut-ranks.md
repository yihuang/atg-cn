# 4 Width and the integral of cut ranks

**4.1 Remark.** For a network $Y = \prod_{\nu=1}^m D_{I_\nu}(d_\nu)$ on $S$ and a cut $A \mid (S \setminus A)$ the cut formula of Proposition 2.7 is a product. Taking logarithms separates the contributions of its labels,
$$\log r_A(Y) = \sum_{\substack{1 \le \nu \le m \\ I_\nu \cap A \neq \emptyset,\ I_\nu \cap (S \setminus A) \neq \emptyset}} \log d_\nu.$$
Suppose the sites lie on a line. Consider every cut obtained by placing a threshold on that line. A wire of size $d$ contributes $\log d$ exactly when the threshold lies between its endpoints. Integrating over thresholds therefore gives its length times $\log d$.

Can we obtain the Euclidean length when the sites lie in the plane? In the plane we may perform this calculation on every orthogonal projection. We need only determine a normalizing constant.

**4.2 Definition (Placement and projected width).** Let $S$ be a nonempty finite set. A placement is a map $x : S \to \mathbf{R}^2$, written $s \mapsto x_s$. For $t \in \mathbf{R}$ put $u_t = (\cos t, \sin t)$, $p_t(s) = u_t \cdot x_s$. For $\emptyset \neq I \subseteq S$ the projected width in direction $u_t$ is
$$b_I(t) = \max_{s \in I} p_t(s) - \min_{s \in I} p_t(s).$$
The normalized mean width of $I$ at $x$ is
$$\Delta_x(I) = \frac{1}{2} \int_0^{\pi} b_I(t)\,dt.$$
Set $\Delta_x(\emptyset) = 0$. We omit $x$ when fixed and use the same notation for a finite set of points with the inclusion placement.

**4.3 Remark.** The extrema of finitely many continuous functions are continuous. A segment of length one parallel to the first axis has width $|\cos t|$, whose integral over a half-turn is two. This accounts for the factor $1/2$.

**4.4 Proposition.** Let $x : S \to \mathbf{R}^2$ be a placement and $\emptyset \neq I \subseteq S$. If the convex hull of $x(I)$ is a point, then $\Delta_x(I) = 0$. If it is a segment, $\Delta_x(I)$ is its length. Otherwise $\Delta_x(I)$ is half the perimeter of the hull.

*Proof.* Linear extrema are unchanged by taking the convex hull. For a segment of vector $v$, rotation gives
$$\int_0^{\pi} |u_t \cdot v|\,dt = 2|v|.$$
For a convex polygon, the two boundary chains between the extreme supporting lines project monotonically between the extrema, since every intermediate transverse line intersects the boundary twice. Thus the sum of absolute projected edge lengths equals twice the width. For an edge vector $v$ the integral of $|u_t \cdot v|$ is $2|v|$. Summing over the edges gives
$$2\int_0^{\pi} b_I(t)\,dt = 2\sum_v |v|,$$
as required. $\square$

**4.5 Definition (Integrated cut rank and network weight).** Fix a placement $x : S \to \mathbf{R}^2$. For $t \in [0, \pi]$ and $b \in \mathbf{R}$ set $A(t, b) = \{s \in S : u_t \cdot x_s \le b\}$. For a format $V$ over $k$ on $S$, define $J : V^{\otimes} \setminus \{0\} \to \mathbf{R}$ by
$$J(T) = \frac{1}{2} \int_0^{\pi} \int_{\mathbf{R}} \log r_{A(t,b)}(T)\,db\,dt,$$
where $r_{\emptyset}(T) = r_S(T) = 1$ for $T \neq 0$. We call $J$ the integrated cut rank. For a network $Y = \prod_{\nu=1}^m D_{I_\nu}(d_\nu)$ define its weight by
$$w(Y) = \sum_\nu \Delta(I_\nu) \log d_\nu.$$

**4.6 Remark.** For every $A \subseteq S$ the region where $A(t, b) = A$ is specified by finitely many continuous inequalities. The integrand is bounded because $S$ has finitely many subsets, and vanishes for $|b| > \max_s |x_s|$. The integral therefore exists.

**4.7 Corollary.** Fix a placement of $S$. For nonzero tensors $X, Y$ over the same field on $S$, $X \preceq Y$ implies $J(X) \le J(Y)$ and $J(XY) = J(X) + J(Y)$ holds without the restriction hypothesis. For each network $Y$ one has $J(Y) = w(Y)$.

*Proof.* By Proposition 2.7, for each cut the logarithm of the rank is monotone under restriction and additive on products. Integration preserves both properties. For fixed $t$, the label on $I_\nu$ crosses $A(t, b)$ precisely for
$$\min_{s \in I_\nu} p_t(s) \le b < \max_{s \in I_\nu} p_t(s).$$
The integral in $b$ of its contribution is therefore $b_{I_\nu}(t) \log d_\nu$. Integration in $t$ and summation over the finitely many labels give the weight formula. $\square$

**4.8 Definition (Width in a Euclidean space).** Fix an integer $k \ge 1$. Let $G$ be a random vector in $\mathbf{R}^k$ with density $(2\pi)^{-k/2}\exp(-|x|^2/2)$. For a finite nonempty $I \subset \mathbf{R}^k$ define its Gaussian width with segment normalization by
$$W(I) = \sqrt{\pi/2}\, \mathbf{E}\left(\max_{x \in I} G \cdot x - \min_{x \in I} G \cdot x\right).$$

**4.9 Remark.** For two points the difference is the absolute value of a centred normal variable with standard deviation equal to their distance. Since
$$\mathbf{E}|G_1| = 2(2\pi)^{-1/2} \int_0^{\infty} t e^{-t^2/2}\,dt = \sqrt{2/\pi},$$
the normalization gives the length. Orthogonal invariance and integration over the unused coordinates show that $W$ is unchanged by isometric inclusion into a larger space.

**4.10 Proposition.** Let $I, J$ be nonempty finite subsets of $\mathbf{R}^k$ and put $I + J = \{x + y : x \in I,\ y \in J\}$. Then $W(I + J) = W(I) + W(J)$ and $I \subseteq J$ implies $W(I) \le W(J)$. For $k = 2$ one has $W(I) = \Delta(I)$.

*Proof.* In the plane write $G = R u_t$. The polar density factors as $r e^{-r^2/2}\,dr\,dt/(2\pi)$, so $t$ is uniform and independent of $R$. Integration by parts gives
$$\mathbf{E}R = \int_0^{\infty} e^{-r^2/2}\,dr = \sqrt{\pi/2}.$$
Since the width is $\pi$-periodic the total multiplier of its integral over $[0, \pi]$ is $(\pi/2)/\pi = 1/2$. The other assertions follow because projected extrema are monotone in the appropriate directions and
$$\max_{x \in I,\ y \in J} G \cdot (x + y) = \max_{x \in I} G \cdot x + \max_{y \in J} G \cdot y,$$
with the same identity for minima. $\square$

**4.11 Remark.** Replacing the angular integration in $J$ by $\sqrt{\pi/2}$ times expectation over $G$ and using the threshold $G \cdot x \le b$ gives the same crossing formula with $W$ in place of $\Delta$. This extension concerns integrated cuts only. The existence assertion of §6 will be used in the plane.

**4.12 Example (The obstruction to averaging).** For positive ranks $p, q$ on a single cut the inequality $p + q \le 2\max(p, q)$ bounds the logarithm of a sum of ranks by the larger logarithm plus one. Does integration preserve such a bound? The difficulty is that the larger summand can depend on the cut.

Place three sites at $0, 1, 2$ on a line and fix an integer $d > 1$. Let $U, V$ be size-$d$ wires on the two successive intervals, with the unused site filled by $1$. Each nontrivial threshold cut separates the endpoints of exactly one wire. Its two ranks are therefore $d$ and $1$. Proposition 2.7 gives rank $d + 1$ for the direct sum on each such cut. The width of the set of three sites is two. Hence
$$J(U) = J(V) = \log d, \qquad J(U \oplus V) = 2\log(d + 1).$$
An estimate of $J(U \oplus V)$ by $\max(J(U), J(V)) + \Delta(S)$ would bound the last quantity by $\log d + 2$. It exceeds this for $d > 1$, since $(d + 1)^2 > 4d$. The larger cut rank belongs to a different summand on each interval. Thus integration of the logarithm loses the direct sum estimate even on a line.
