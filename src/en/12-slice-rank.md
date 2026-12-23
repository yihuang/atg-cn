# 12 Slice rank

**12.1 Remark.** For a tensor on three sites each cut gives a possibly different decomposition into simple terms across that cut. Suppose one permits the cut itself to depend on the term. The resulting minimum can be strictly smaller than every cut rank. For example the three groups in Example 2.10 give at most three terms for $U_d$, whatever the value of $d$.

**12.2 Definition (Slice and slice rank).** Let $F$ be a complex format on $\{A, B, C\}$ with $F_A = U$, $F_B = V$, $F_C = W$. A slice in $F^{\otimes} = U \otimes V \otimes W$ is a tensor of one of the forms
$$u \otimes M, \qquad v \otimes N, \qquad w \otimes R,$$
where $u \in U$, $v \in V$, $w \in W$, $M \in V \otimes W$, $N \in U \otimes W$, $R \in U \otimes V$. In the last two expressions restore the original order of factors. The singled-out factor is called the orientation of the expression. Writing $\mathcal{L} \subseteq F^{\otimes}$ for the set of slices, define the slice rank by
$$\operatorname{sr} : F^{\otimes} \to \mathbf{Z}_{\ge 0}, \qquad T \longmapsto \min\left\{r \ge 0 : T = \sum_{j=1}^r X_j,\ X_j \in \mathcal{L}\right\}.$$
The empty sum is zero. The minimum exists since every simple tensor is a slice and simple tensors span $F^{\otimes}$.

**12.3 Lemma (Subspace criterion).** Let $U, V, W$ be finite-dimensional complex spaces and let $T \in U \otimes V \otimes W$. Its slice rank is the minimum of $\dim U_0 + \dim V_0 + \dim W_0$ over triples of subspaces $U_0 \subseteq U$, $V_0 \subseteq V$, $W_0 \subseteq W$ for which the image of $T$ in
$$(U/U_0) \otimes (V/V_0) \otimes (W/W_0)$$
under the tensor product of the three quotient maps is zero. The triple $(U, V, W)$ is admissible, so the minimum exists.

*Proof.* Recall that a linear map from $U$ vanishing on $U_0$ factors uniquely through the quotient map $q_U : U \to U/U_0$, since its value on a coset must be its value on any representative. Consequently a trilinear map vanishing whenever one argument lies in the corresponding subspace descends uniquely to the three quotients. Applying the universal property of the tensor product gives the induced map on their product.

For a decomposition into slices take the spans of the singled-out vectors in each orientation. Each term is killed by $q_U \otimes q_V \otimes q_W$ and the dimension sum is at most the number of terms. Conversely extend bases of the three subspaces to bases of the respective spaces. The products with no index in a subspace project to a basis in the quotient. If the image is zero, all their coefficients vanish. Assign each remaining term to the first of its indices in a subspace, in the order $U, V, W$. Grouping by this chosen basis vector gives at most the stated dimension sum of slices. $\square$

**12.4 Proposition.** On $S = \{A, B, C\}$ over $\mathbf{C}$, for every integer $d \ge 1$,
$$\operatorname{sr}(D_{ABC}(d)) = d.$$

*Proof.* The coordinate expansion suffices for the upper bound. Suppose a decomposition uses $a, b, c$ slices with singleton factors respectively at $A, B, C$. The annihilator of the $a$ vectors at $A$ has dimension at least $d - a$. If $a < d$, choose a form there with at least $d - a$ nonzero coordinates. Indeed, if the annihilator has dimension $h$, form the $d \times h$ matrix of a basis of it. A nonsingular $h \times h$ row minor gives $h$ coordinates on which the projection is onto $\mathbf{C}^h$. Prescribe ones in these coordinates. Contracting gives a diagonal matrix of rank at least $d - a$, while the remaining slices give rank at most $b + c$. If $a \ge d$ there is nothing to prove. $\square$

**12.5 Remark.** The form in this proof depends on the proposed decomposition. Its denominators need not be bounded. For the arithmetic problem we require an upper estimate on $P$ independent of the coefficients of the slices.

**12.6 Lemma.** Assume Hypothesis 6.3. Place $A, B, C$ at the vertices of an equilateral triangle of side one. Let $Z \in U \otimes V \otimes W$ for complex spaces of common dimension $d$. If $r = \operatorname{sr}(Z) > 0$, then
$$P(Z) \le \log d + \log r + \frac{3}{2}\log 3.$$

*Proof.* Choose a decomposition of $Z$ into $r$ slices and group them by orientation. Fix bases so that each two-site tensor is represented by its coefficient matrix. Consider any nonempty group, say the $s$ terms with singled-out site $A$. Write
$$\sum_{\ell=1}^s u_\ell \otimes M_\ell = \sum_{\ell=1}^s \sum_{j=1}^d u_\ell \otimes (M_\ell e_j) \otimes e_j.$$
Indeed the network $D_{AB}(s)D_{BC}(d)$ has a term $e_\ell \otimes (e_\ell \otimes e_j) \otimes e_j$ for every pair $(\ell, j)$. The local rules $e_\ell \mapsto u_\ell$, $e_\ell \otimes e_j \mapsto M_\ell e_j$ and $e_j \mapsto e_j$ therefore give the desired group. Its weight bound is $\log s + \log d \le \log r + \log d$. Bound the other groups by permuting the factors and apply Proposition 5.4 to at most three groups. $\square$

**12.7 Theorem.** Fix an integer $d \ge 1$ and let $D_{ABC}(d) = Z + G + L$ be a decomposition as in Definition 8.6. For its parameters $(b, q, \varepsilon)$ suppose
$$t = \log(1 + 3\varepsilon) + \frac{b}{q + b} < 1.$$
Under Hypotheses 6.3 and 9.7,
$$\operatorname{sr}(Z) \ge \frac{1}{27} d^{1/2 - 9t/2}.$$

*Proof.* Place the three sites at the vertices of a unit equilateral triangle. Here $N = d^3$, $D = 1$, $\Delta(S) = 3/2$. Theorem 9.8 gives
$$P(Z) \ge (3/2 - 9t/2)\log d - (3/2)\log 3.$$
By the lemma,
$$\log\operatorname{sr}(Z) \ge (1/2 - 9t/2)\log d - 3\log 3.$$
Exponentiating gives the result. $\square$

**12.8 Remark.** For each $d \ge 2$ let $Z_d$ be the approximant in a decomposition satisfying the hypotheses of the preceding theorem, with error parameter $t_d$. If $t_d \to 0$, then
$$\liminf_{d \to \infty} \frac{\log\operatorname{sr}(Z_d)}{\log d} \ge \frac{1}{2}.$$
The same conclusion applies to the integral approximant at the second quadratic embedding in §11 when the two errors sum to $o(\sqrt d)$ for target $D_{ABC}(d)$.

**12.9 Remark (Which norm determines the approximation?).** One might ask whether the second error can instead be required to be small relative to the second image. Multiplication by a unit in a quadratic field changes the two absolute values in opposite directions. This permits a simple component to dominate just one of the images.

**12.10 Proposition.** For each integer $d \ge 1$ one can choose arrays in $(\mathbf{C}^d)^{\otimes 3}$, conjugate over $\mathbf{Q}$, of the form $T_d^{\pm} = A_d \pm \sqrt{2}\,B_d$ with integral $A_d, B_d$ and integral arrays $V_d$ of slice rank one such that, for $Y_d = D_{ABC}(d)$,
$$\frac{\|T_d^+ - Y_d\|_F}{\sqrt d} \to 0, \qquad \frac{\|T_d^- - V_d\|_F}{\|T_d^-\|_F} \to 0, \qquad \frac{\|T_d^- - V_d\|_F}{\sqrt d} \to 1.$$

*Proof.* For fixed $d$ put $E = e_1^{\otimes 3}$. We want the coefficient of $E$ to grow faster than $d$ at one embedding and to tend to zero at the other. The identity $(3 + 2\sqrt2)(3 - 2\sqrt2) = 1$ suggests taking powers. Choose an integer $k \ge 1$ with $K = (3 + 2\sqrt2)^k > d^2$ and write $K = a + b\sqrt2$ with $a, b \in \mathbf{Z}$. Then $K^{-1} = a - b\sqrt2$. Set $A_d = Y_d + aE$, $B_d = -bE$. Thus
$$T_d^+ = Y_d + K^{-1}E, \qquad T_d^- = Y_d + KE$$
are conjugate. Choose a nearest integer $m$ to $K$ and set $V_d = mE$. Since $m > 0$ this is a nonzero simple tensor, hence has slice rank one. The first error has norm $K^{-1}$. The second has squared norm $d - 1 + (1 + K - m)^2 = d + O(1)$, while $\|T_d^-\|_F \ge K$. The error divided by $\sqrt d$ therefore tends to one, whereas division by $\|T_d^-\|_F$ gives at most $\sqrt{d + O(1)}/d^2$, which tends to zero. $\square$
