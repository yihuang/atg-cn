# 13 Heights and simultaneous comparison

**13.1 Remark.** In §11 we traced an array to obtain divisibility at a single prime. If the required divisor has several prime factors, we must control all the corresponding valuations simultaneously. The trace method treats the denominator and the ordinary absolute value separately. Suppose we changed a rational representative $T$ to $cT$. A common denominator could disappear while the ordinary norm grew. To obtain a quantity independent of this choice we need the changes in the local logarithms to sum to zero.

**13.2 Definition (Absolute values and completions).** An absolute value on a field $F$ is a map $|\cdot| : F \to [0, \infty)$ vanishing exactly at zero, multiplicative and satisfying the triangle inequality. It is non-archimedean if $|x + y| \le \max(|x|, |y|)$ for every $x, y$. A completion of $F$ is a complete valued field containing an isometric dense copy of $F$, for the distance $|x - y|$.

**13.3 Remark.** For a valued field $F$ the completion is characterized by the following property. Every isometric field embedding of $F$ into a complete valued field extends uniquely to an isometric embedding of the completion. Indeed send the limit of a Cauchy sequence in $F$ to the limit of its images. Two sequences with the same limit have differences tending to zero, so this rule is well defined. Continuity of addition, multiplication and distance gives the asserted properties, and density gives uniqueness. Existence follows from the Cauchy sequence construction, with inversion defined on nonzero classes by inverting a tail bounded away from zero.

**13.4 Definition (Rational absolute values).** Let $p$ be prime. For $x \in \mathbf{Q}^{\times}$ let $\operatorname{ord}_p x$ be the unique integer $a$ such that $x = p^a u/v$ with integers $u, v$ prime to $p$. Set $|x|_p = p^{-a}$ and $|0|_p = 0$. Write $|x|_\infty$ for the ordinary absolute value. Put
$$P = \{\infty\} \cup \{p : p \text{ is prime}\}.$$

**13.5 Proposition (Rational product formula).** For each prime $p$, $|\cdot|_p$ is a non-archimedean absolute value. For $x \in \mathbf{Q}^{\times}$,
$$\sum_{v \in P}\log|x|_v = 0.$$

*Proof.* Additivity of $\operatorname{ord}_p$ on products gives multiplicativity. If $x, y, x + y$ are nonzero, factor $p^{\min(\operatorname{ord}_p x,\operatorname{ord}_p y)}$ out of $x + y$. The remaining sum has denominator prime to $p$. Hence $|x + y|_p \le \max(|x|_p, |y|_p)$, and the zero cases follow directly. Finally $|x|_\infty = \prod_p p^{\operatorname{ord}_p x}$ by unique factorization. Only finitely many exponents are nonzero. Taking logarithms proves the formula. $\square$

**13.6 Remark (Notation).** For $u \in P$ write $\mathbf{Q}_u$ for the completion of $\mathbf{Q}$ with respect to $|\cdot|_u$. In particular $\mathbf{Q}_\infty = \mathbf{R}$.

**13.7 Definition (Places, local degrees and height).** Let $K$ be a number field and let $u \in P$. A place $v$ of $K$ over $u$ is an absolute value extending the specified one on $\mathbf{Q}$ at $u$. Write $v \mid u$ for this relation. Call $v$ finite if $u$ is prime, infinite otherwise. Denote its completion by $K_v$ and put $n_v = [K_v:\mathbf{Q}_u]/[K:\mathbf{Q}]$. For a format $V$ over $K$ with fixed bases define $F_v : V^{\otimes} \to [0, \infty)$ and $h : V^{\otimes} \setminus \{0\} \to \mathbf{R}$ by the following formulas for $T \neq 0$:
$$F_v(T) = \begin{cases} \left(\sum_i |T_i|_v^2\right)^{1/2} & v \mid \infty, \\ \max_i |T_i|_v & v \text{ finite}, \end{cases}$$
$$h(T) = \sum_v n_v\log F_v(T).$$
Set $F_v(0) = 0$. Here $h$ has a tensor as argument. In §6 the same letter denotes entropy on probability vectors.

**13.8 Remark.** For a number field $K$, a rational place $u$ and $x \in K^{\times}$, the factors $n_v$ occur because multiplication by a scalar has a determinant over each completion. We use the standard decomposition
$$K \otimes_{\mathbf{Q}} \mathbf{Q}_u \simeq \prod_{v \mid u} K_v$$
and uniqueness of the extended absolute value on finite extensions of complete local fields. Comparing dimensions gives $\sum_{v \mid u} n_v = 1$. Taking determinants of multiplication gives
$$\log|N_{K/\mathbf{Q}}x|_u = [K:\mathbf{Q}]\sum_{v \mid u} n_v\log|x|_v,$$
since each local conjugate has the same modulus. Summing over $u$ and applying the rational product formula to $N_{K/\mathbf{Q}}x$ gives $\sum_v n_v\log|x|_v = 0$ for $x \in K^{\times}$. A nonzero coordinate and its inverse are integral away from finitely many primes by clearing denominators in their monic equations. At such primes an integral element has modulus at most one by the ultrametric inequality. Consequently the height sum is finite and $h(cT) = h(T)$ for $c \in K^{\times}$.

**13.9 Definition (A matrix comparison).** Let $T$ be a nonzero integer matrix of rank $r$ over $\mathbf{Q}$. Its Smith factors are the positive integers $d_1 \mid \cdots \mid d_r$ in its Smith normal form. Thus there exist square integer matrices $U, V$ of determinant $\pm 1$ for which $UTV$ has precisely these nonzero entries along the main diagonal and all other entries zero. We use the Smith normal form theorem for existence and uniqueness.

**13.10 Remark.** For an integer matrix $T$ with Smith factors $d_1, \dots, d_r$ and a prime $p$, the reductions of the two change-of-basis matrices are invertible since their determinants are $\pm 1$. The rank of $T$ modulo $p$ is therefore the number of $d_i$ prime to $p$.

**13.11 Theorem (Integer matrices).** Let $T$ be an integral matrix of positive rank $r$ with positive Smith factors $d_1 \mid \cdots \mid d_r$. For $\lambda > 0$,
$$\sum_p \log\frac{r}{\sum_{j=1}^r |d_j|_p^\lambda} \le \lambda\log\bigl(\|T\|_F/\sqrt r\bigr).$$

*Proof.* By the Smith normal form theorem, invertible integral row and column operations reduce $T$ to a rectangular diagonal with these nonzero entries. Each such operation and its inverse express the new maximal minors as integral combinations of the old. Thus $D = \prod_j d_j$ is their positive greatest common divisor. The arithmetic–geometric mean inequality gives
$$r^{-1}\sum_j |d_j|_p^\lambda \ge |D|_p^{\lambda/r}.$$
Sum negative logarithms to get at most $(\lambda/r)\log D$. A nonzero maximal minor has modulus at least $D$ and at most $(\|T\|_F/\sqrt r)^r$ as in §8. $\square$

**13.12 Remark (Local losses).** As $\lambda \to \infty$ the denominator inside the logarithm tends to the rank modulo $p$. For finite $\lambda$ it distinguishes successive orders of divisibility. To formulate a corresponding inequality for tensors we need a common global function against which all local losses can be compared.

**13.13 Remark.** Fix a number field $K$ with no real embeddings, a complex embedding of $K$, and a finite nonempty set $S \subset \mathbf{R}^2$ of distinct sites. Keep these choices throughout the rest of this section. The word adelic here refers to a comparison involving all places of $K$ at once. A random function on tensors over $K$ at $v$ means that a single probability space at $v$ supplies values for all tensors under consideration. At fixed $v$ a common sample is used in identities involving several tensors. No joint law across distinct places is required.

**13.14 External hypothesis (Adelic comparison, AC, Thm. A.1).** For every such $K$, embedding and $S$, assume there is a compatible family $H$ with the following property for every $\lambda > 0$. At each place $v$ there is a family of random variables $P_v(T)$ indexed by tensors $T$ of all based $K$-formats on $S$, integrable for $T \neq 0$, additive on nonzero products, equal to $-\infty$ at zero, with
$$P_v(T) \le H(T) + \lambda\log F_v(T),$$
$$\sum_v n_v\bigl(\mathbf{E}P_v(T) - H(T)\bigr) \ge 0 \qquad (T \neq 0).$$
Here $H$ is evaluated through a fixed complex embedding. We use the local sum estimate for $U, V$ in the same tensor space,
$$P_v(U + V) \le \max(P_v(U), P_v(V)) + C_v$$
with $C_v$ depending only on the placement, place and scale, uniformly in the dimensions. All inequalities for random functions are understood almost surely, and the displayed sum is assumed convergent.

**13.15 Definition (Local gap).** Fix $\lambda > 0$ and the random functions of Hypothesis 13.14. For $T \neq 0$ define its local gap by
$$g_v(T) = H(T) + \lambda\log F_v(T) - P_v(T).$$

**13.16 Remark.** For every nonzero $T$ in the setting of Hypothesis 13.14, the nonnegativity of $g_v(T)$ follows from the first inequality. Summing the identity
$$n_v\mathbf{E}g_v(T) = \lambda n_v\log F_v(T) - n_v\bigl(\mathbf{E}P_v(T) - H(T)\bigr)$$
and using the second inequality gives
$$0 \le \sum_v n_v\mathbf{E}g_v(T) \le \lambda h(T).$$
For finitely many tensors we may add the inequalities before choosing the local function. This order matters if several conditions are to hold for the same choice.

**13.17 Lemma (Exclusion).** Assume Hypothesis 13.14. Fix a nonzero tensor $X$ over $K$. Let $\Sigma$ be finite, containing all infinite places and all places with $F_v(X) \neq 1$. For each $v \in \Sigma$ fix a real $a_v$. Suppose $\sum_{\Sigma} n_v a_v < 0$ and $\delta > 0$. For all sufficiently large integers $m$ there are no simultaneous decompositions over $K$ at every $v \in \Sigma$ with
$$X^{\otimes m} = E_v + Z_v, \qquad \log F_v(E_v) \le m a_v, \qquad H(Z_v) \le m(H(X) - \delta).$$

*Proof.* Suppose such decompositions exist for an unbounded sequence of $m$. For $v \in \Sigma$ put $B_v = \max(a_v, \log F_v(X))$. The triangle inequality gives $\log F_v(Z_v) \le mB_v + 1$. By Proposition 5.4, $H(E_v) \le mH(X) + \Delta(S)$, also valid at one site. Choose $\lambda > 0$ so small that $\lambda(B_v - a_v) < \delta$ throughout $\Sigma$. Indeed $E_v = X^{\otimes m} - Z_v$, and negation preserves $H$. By the local upper bounds,
$$P_v(E_v) \le m(H(X) + \lambda a_v) + \Delta(S),$$
$$P_v(Z_v) \le m(H(X) - \delta + \lambda B_v) + \lambda.$$
The second coefficient of $m$ is smaller than the first. Additivity on powers and the local sum estimate therefore give
$$mP_v(X) \le m(H(X) + \lambda a_v) + O_v(1).$$
At this value of $\lambda$, Hypothesis 13.14 gives one random function $P_v$ at $v$ for all powers, with the same constant $C_v$. Taking expectations, dividing by $m$ and passing to the limit gives $\mathbf{E}P_v(X) - H(X) \le \lambda a_v$ on $\Sigma$. Outside $\Sigma$, $F_v(X) = 1$, so the difference is nonpositive. Consequently
$$\sum_v n_v\bigl(\mathbf{E}P_v(X) - H(X)\bigr) \le \lambda\sum_{v \in \Sigma} n_v a_v < 0,$$
contrary to Hypothesis 13.14. $\square$

**13.18 Theorem (Placewise choice).** Assume Hypothesis 13.14. Fix a tensor $X$ over $K$. Fix a finite list of decompositions $X = E + Y$ in the tensor space of $X$ over $K$, with $X, E \neq 0$. At each place $v$ choose one pair $(E_v, Y_v)$ from this list. In particular the values $H(Y_v)$ have a maximum. Put $w = \Delta(S) > 0$, $\log^+ x = \max(0, \log x)$. Suppose $\sigma > 0$, $h_0 > 2/\sigma$ and
$$\sum_v n_v\log F_v(E_v) \le -\sigma h_0,$$
$$\sum_v n_v\bigl(\log^+ F_v(E_v) + \log^+ F_v(Y_v)\bigr) \le 20h_0.$$
For $\gamma = \sigma/(2(\sigma + 20))$ one has
$$H(X) \le \max_v H(Y_v) + w\log\frac{3}{2^\gamma - 1}.$$

*Proof.* Let $\Sigma$ consist of all infinite places and all finite places where some nonzero array $T$ in the list, including $X$, has $F_v(T) \neq 1$. This is a finite union of finite sets. Outside it the terms in both sums vanish. Write $e_v = \log F_v(E_v)$, $y_v = \log^+ F_v(Y_v)$. In $(E_v + Y_v)^{\otimes m}$ collect the terms with at most $\gamma m$ factors of $Y_v$ into $E'_v$. Their sum has log norm at most $m a_v$, where
$$a_v = (1 - \gamma)e_v + \gamma\max(e_v, y_v) + \mathbf{1}_{v \mid \infty}.$$
Indeed each product satisfies the bound before the last term. At infinite places there are at most $2^m$ summands, and at finite places the maximum suffices. Thus
$$\sum_{\Sigma} n_v a_v \le -(1 - \gamma)\sigma h_0 + 20\gamma h_0 + 1 = 1 - \sigma h_0/2 < 0.$$
Put $u = 2^{(\max_v H(Y_v) - H(X))/w}$. Since $H(-Y_v) = H(Y_v)$, Proposition 5.4 applied to $E_v = X - Y_v$ gives
$$2^{(H(E_v) - H(X))/w} \le 1 + u.$$
For the complementary sum $Z'_v$ the exponential form of Proposition 5.4 gives
$$2^{(H(Z'_v) - mH(X))/w} \le \sum_{j > \gamma m}\binom{m}{j}(1 + u)^{m-j}u^j \le 2^{-\gamma m}(1 + 3u)^m,$$
by inserting $2^{j - \gamma m}$. If $1 + 3u < 2^\gamma$, Lemma 13.17 applies with $\delta = w(\gamma - \log(1 + 3u)) > 0$. Hence $u \ge (2^\gamma - 1)/3$, as required. $\square$
