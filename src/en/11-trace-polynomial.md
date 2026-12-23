# 11 Trace and polynomial parametrization

**11.1 Remark.** Suppose that $K$ is a finite extension of $\mathbf{Q}$. An array over $K$ may have very different sizes when viewed in $\mathbf{C}$ through different embeddings. To use an estimate for integral arrays, we seek an operation which combines these images into a rational array and preserves suitable divisibility.

**11.2 Definition (Trace and norm).** A number field is a finite extension $K$ of $\mathbf{Q}$. Write $d = [K:\mathbf{Q}]$ for its dimension over $\mathbf{Q}$ and $\Sigma_K$ for the set of field embeddings $K \to \mathbf{C}$ fixing $\mathbf{Q}$. For $x \in K$ let $m_x : K \to K$ be multiplication by $x$, viewed as a rational linear operator. Define
$$\operatorname{Tr}_{K/\mathbf{Q}} x = \operatorname{tr}(m_x), \qquad N_{K/\mathbf{Q}} x = \det(m_x).$$
The ring of integers $\mathcal{O}_K$ consists of the elements satisfying a monic polynomial over $\mathbf{Z}$. We apply embeddings and trace to arrays coordinatewise.

**11.3 Proposition.** For each element $x$ of a number field $K$,
$$\operatorname{Tr}_{K/\mathbf{Q}} x = \sum_{\sigma \in \Sigma_K} \sigma(x), \qquad N_{K/\mathbf{Q}} x = \prod_{\sigma \in \Sigma_K} \sigma(x).$$
If $x \in \mathcal{O}_K$ both numbers are integers.

*Proof.* By the primitive element theorem write $K = \mathbf{Q}[t]/(f)$ with $f$ irreducible of degree $d$. Each embedding is determined by one of its $d$ distinct complex roots. Evaluation at them gives an isomorphism $\mathbf{C}[t]/(f) \to \mathbf{C}^d$ by interpolation. Equivalently the map
$$K \otimes_{\mathbf{Q}} \mathbf{C} \longrightarrow \mathbf{C}^d, \qquad y \otimes z \longmapsto (\sigma(y)z)_\sigma$$
is an isomorphism. The rule is rationally bilinear, so defines a unique linear map on the tensor product. It is complex linear for scalar multiplication on the second factor. In these coordinates $m_x$ extended to $\mathbf{C}$ is diagonal with entries $\sigma(x)$. Scalar extension preserves the trace and determinant of its rational matrix.

For integral $x$ each conjugate satisfies the same monic equation. Sums and products of algebraic integers are integral, by the usual finite module criterion for integrality. Since the two expressions are rational, the rational root theorem puts them in $\mathbf{Z}$. $\square$

**11.4 Remark.** For a number field $K$ and an integer $q \ge 0$ we have
$$\operatorname{Tr}_{K/\mathbf{Q}}(2^q\mathcal{O}_K) \subseteq 2^q\mathbf{Z}$$
by linearity. For a quadratic field there is a more specific source of the factor two.

**11.5 Remark (The source of the two errors).** Suppose the image of a tensor under one embedding approximates a prescribed diagonal and its image under a second embedding has a short expression. The two approximations concern different complex tensors. A trace can put them in the same equation. For this to be informative the trace must have a known divisor. In the following estimates involving the planar supremum $P$ here and in §12 we assume Hypothesis 6.3.

**11.6 Theorem.** Assume Hypotheses 6.3 and 9.7. Let $d > 1$ be a square-free integer. Fix a finite nonempty set $S \subset \mathbf{R}^2$, a complex format $W$ on $S$ and a network $Y \in W^{\otimes}$ in its defining bases and put $Y_n = Y^{\otimes n}$. For each $n$ take $A_n, B_n, V_n \in (W^{\otimes n})^{\otimes}$ integral in the induced bases. Put
$$T_n^{\pm} = A_n \pm \sqrt{d}\,B_n.$$
If these tensors satisfy
$$\|Y_n - T_n^+\|_F + \|V_n - T_n^-\|_F = o(\|Y_n\|_F),$$
then one has
$$\liminf_{n \to \infty} \frac{P(V_n)}{n} \ge w(Y).$$

*Proof.* The equality $T_n^+ + T_n^- = 2A_n$ gives
$$Y_n = -V_n + 2A_n + (Y_n - T_n^+) + (V_n - T_n^-).$$
Here the approximant is $-V_n$, the divisible term is $2A_n$, and the norm of the sum of the last two terms is $o(\|Y_n\|_F)$ by the triangle inequality. Corollary 9.9 applies with $q = 1$, $b = 0$. Finally $P(-V_n) = P(V_n)$ since negating one local factor is invertible. $\square$

**11.7 Remark (Why uniformity is needed).** Suppose a short expression for an approximant uses real parameters that must be replaced by dyadic rationals. Small perturbations can increase matrix rank. A bound obtained solely from cancellations at the original point may therefore disappear. We require the bound to hold throughout the parametrization.

**11.8 Definition (Uniform polynomial certificate).** Fix a complex format $V$ on a finite nonempty set $S \subset \mathbf{R}^2$ with bases $B$ and coordinate set $I$. Let $T \in V^{\otimes}$ and $u \in \mathbf{R}$. A polynomial certificate for $T$ of bound $u$ consists of an integer $s \ge 1$, a map $\Phi : \mathbf{C}^s \to V^{\otimes}$ and a point $z \in \mathbf{C}^s$ such that
$$\Phi(z) = T, \qquad P(\Phi(t)) \le u \quad (t \in \mathbf{C}^s)$$
and every coordinate function $t \mapsto c_B(\Phi(t))_i$ is a polynomial with integer coefficients. We identify $\Phi$ with this array of $|I|$ polynomials.

**11.9 Example.** Suppose $T \in V^{\otimes}$ is a restriction of a network $Y \in W^{\otimes}$ on a finite nonempty set $S \subset \mathbf{R}^2$. For each $s \in S$ let $A_s$ be a matrix of independent variables of size $\dim V_s \times \dim W_s$. The map $\Phi : A \mapsto A^{\otimes}(Y)$ has coordinates
$$\Phi(A)_i = \sum_j Y_j \prod_{s \in S}(A_s)_{i_s j_s}.$$
These are integer polynomials in the matrix entries. Every evaluation gives a restriction of $Y$, hence has $P$ at most $w(Y)$, and the witnessing matrices give $T$. If there are no entries, adjoin one dummy variable.

**11.10 Proposition (Rounding).** Fix positive integers $N, s$. Let $\Phi$ be an array of $N$ polynomials in $s$ variables with integer coefficients. For $z \in \mathbf{C}^s$ put $\|z\|_\infty = \max_i |z_i|$. Suppose the total degrees are at most $D \ge 1$ and the sum of absolute coefficients of each coordinate is at most $B$. For $z, t \in \mathbf{C}^s$ with $\|z\|_\infty, \|t\|_\infty \le R$, $R \ge 1$, then
$$\|\Phi(z) - \Phi(t)\|_F \le \sqrt{N}\,B\,D\,R^{D-1}\|z - t\|_\infty.$$
For $t \in (2^{-h}\mathbf{Z})^s$, $h \ge 0$ integral, each coordinate of $\Phi(t)$ belongs to $2^{-hD}\mathbf{Z}$.

*Proof.* Replace one factor at a time in each monomial of degree $j$. The $j$ differences are each bounded by $R^{j-1}\|z - t\|_\infty$. Sum with the coefficients and take the Euclidean norm. Clearing denominators termwise gives the second assertion. $\square$

**11.11 Remark.** For complex parameters one may round real and imaginary parts separately, obtaining Gaussian dyadics. The real dyadic theorem of §9 then requires an additional reduction. For example adding conjugate arrays gives twice their real part with the asserted real denominator.

**11.12 Remark (Several embeddings).** Fix a number field $K$ and a network $Y$ in its defining bases. Let $T$ be an array of the same shape with entries in $K$ and choose $\xi \in K$ with $\xi T_i \in 2^q\mathcal{O}_K$, where $q \ge 1$ is integral. Fix one embedding $\iota$ and a set $E$ of other embeddings. Put $U_\sigma = \sigma(\xi T)$, and choose approximants $V_\sigma$ for $\sigma \in E$. Then
$$Y = -\sum_{\sigma \in E} V_\sigma + \operatorname{Tr}_{K/\mathbf{Q}}(\xi T) + L,$$
$$L = Y - U_\iota + \sum_{\sigma \in E}(V_\sigma - U_\sigma) - \sum_{\sigma \notin E \cup \{\iota\}} U_\sigma.$$
The trace supplies divisibility. The other two requirements are a dyadic sum of approximants and small total error. One sufficient strategy is to choose $\xi$ close to one at $\iota$ if $\iota(T)$ already approximates $Y$, and small at omitted embeddings. At selected embeddings it may be large if the approximation is correspondingly accurate. Existence with prescribed simultaneous bounds is a separate approximation problem [AT, §16].
