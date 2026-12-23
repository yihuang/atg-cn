# 17 Periods and polynomial relations

**17.1 Remark.** Let $m \ge 1$ and $z_1, \dots, z_m \in \mathbf{C}$. We shall distinguish two questions. Does a polynomial vanish at this particular tuple? Does it vanish also at all tuples obtained by changing the branches of the logarithms of $e^{z_j}$? The second question is a problem about polynomials on a set of translates. The implication from the first to the second requires arithmetic information.

**17.2 Conjecture (Schanuel).** For an integer $m \ge 1$, if $z_1, \dots, z_m \in \mathbf{C}$ are linearly independent over $\mathbf{Q}$, then among
$$z_1, \dots, z_m, e^{z_1}, \dots, e^{z_m}$$
there are $m$ algebraically independent numbers over $\mathbf{Q}$, in the sense of §14. If all the exponentials are algebraic, no algebraically independent subfamily can contain any of them. In that case the conjecture asserts algebraic independence of the $z_j$ themselves.

**17.3 Definition (Germ and continuation).** Let $a \in \mathbf{C}$. A holomorphic germ at $a$ is an equivalence class of holomorphic functions defined on neighbourhoods of $a$, two functions being equivalent if they agree on some neighbourhood of $a$. A continuation of a germ along a continuous path $\gamma : [0, 1] \to \mathbf{C}$ with $\gamma(0) = a$ is a family of germs at $\gamma(t)$ starting with the given germ and represented locally in $t$ by one holomorphic function. Explicitly, each $t$ has a relative neighbourhood $I$ in $[0, 1]$ and a function holomorphic on a neighbourhood of $\gamma(I)$ whose germ at $\gamma(s)$ is the specified germ for every $s \in I$. For a loop $\gamma$ at $a$, the rule taking a germ at $a$ admitting continuation along $\gamma$ to the final germ at $a$ is called monodromy along $\gamma$.

**17.4 Lemma.** Any two continuations of a given germ along a fixed path agree at every parameter value.

*Proof.* The times of agreement form an open subset of $[0, 1]$ by local representation. If such times approach $t$, choose representatives for both continuations on a common disc about $\gamma(t)$ valid for all sufficiently close times. They agree on a neighbourhood of one of the nearby path points, hence on the disc by the identity theorem. Thus the set is closed. It contains zero, so is all of $[0, 1]$. $\square$

**17.5 Remark (Variation of the path).** For $z \in \mathbf{C}$, $a = e^z$ and an integer $n$, let $\gamma_n(t) = \exp(t(z + 2\pi in))$ for $0 \le t \le 1$. Then
$$\int_{\gamma_n}\frac{dw}{w} = \int_0^1 \frac{\gamma_n'(t)}{\gamma_n(t)}\,dt = z + 2\pi in.$$
On each disc avoiding zero the holomorphic function $1/w$ has a primitive. Starting at $1$ with value zero, choose the additive constants on successive discs to agree on their overlaps along the path. This continues the logarithm and gives the displayed integral as its value at $a$. For every $n \in \mathbf{Z}$ we have $\gamma_n(0) = 1$ and $\gamma_n(1) = a$. In particular one positive circuit of zero adds $2\pi i$.

Fix $m \ge 1$, $z \in \mathbf{C}^m$ and a polynomial $P$ in $m$ variables with algebraic coefficients. Suppose $P(z) = 0$. If this equality were preserved under independent changes of the paths, one would get infinitely many equations. Precisely which translations suffice?

**17.6 Proposition.** Fix integers $m, r \ge 1$ and $z, v_1, \dots, v_r \in \mathbf{C}^m$. The complex polynomials in $m$ variables vanishing on $z + \sum_j \mathbf{Z}v_j$ are exactly those vanishing on $z + \sum_j \mathbf{C}v_j$.

*Proof.* Substitute $z + \sum_j t_j v_j$ in the polynomial. A polynomial zero on $\mathbf{Z}^r$ is identically zero. For fixed integral values of the last $r - 1$ coordinates it has infinitely many roots in the first variable, so each coefficient vanishes on $\mathbf{Z}^{r-1}$. Induct from the constant case. The converse is inclusion. $\square$

**17.7 Remark.** In particular, if a polynomial $P$ vanishes at $z + 2\pi in$ for every $n \in \mathbf{Z}^m$, Proposition 17.6 with $v_j = 2\pi i e_j$ gives $P = 0$ since these vectors span $\mathbf{C}^m$. The assumption of propagation is substantial. For instance $P(X) = X$ vanishes at the integral along the constant path from $1$ to $1$ and fails to vanish after one circuit.

**17.8 Remark (From vanishing to a subspace problem).** Fix a finite-dimensional subspace $V \subseteq \mathbf{C}[X_1, \dots, X_m]$. Evaluation at one point gives a linear functional on $V$. For a subset $E \subseteq \mathbf{C}^m$, the subspace of polynomials in $V$ vanishing on $E$ is $\bigcap_{z \in E}\ker(\operatorname{ev}_z)$, where $\operatorname{ev}_z(P) = P(z)$. There is a related test for a polynomial restricted to a curve. Instead of evaluating at more points we can require successively more Taylor coefficients to vanish at one point.

**17.9 Definition (Filtration and order).** Let $V$ be a vector space of dimension $r > 0$ over a field $k$. A decreasing filtration of $V$ is a sequence of subspaces $V = F^0 \supseteq F^1 \supseteq \cdots$. Fix such a filtration $F$. For $v \in V$ and an integer $N \ge 1$, define the order through level $N$ and the mean order by
$$o_N(v) = \max\{j : 0 \le j \le N,\ v \in F^j\}, \qquad \mu_N(F) = \frac{1}{r}\sum_{j=1}^N \dim F^j.$$
A basis $B$ is adapted through $N$ if $B \cap F^j$ spans $F^j$ for each $0 \le j \le N$.

**17.10 Definition.** For a holomorphic germ $f$ at zero write $\operatorname{ord}_0 f$ for the least degree with nonzero Taylor coefficient, and set $\operatorname{ord}_0 0 = +\infty$. The identity theorem makes this well defined. On any finite-dimensional space of such germs, $F^j = \{f : \operatorname{ord}_0 f \ge j\}$ is a subspace, being the common kernel of the first $j$ coefficient forms. Here $o_N(f) = \min(N, \operatorname{ord}_0 f)$.

**17.11 Proposition.** For a decreasing filtration $F$ of a space $V$ of dimension $r > 0$ and each integer $N \ge 1$, there exists a basis adapted through $N$. For any such basis
$$\mu_N(F) = \frac{1}{r}\sum_{v \in B}o_N(v).$$
If $\mu_N(F) \le C$ and $N > rC$, then $F^N = 0$.

*Proof.* Extend a basis of $F^N$ successively to the preceding spaces. A basis vector $v$ with $o_N(v) = a$ belongs to exactly $a$ positive levels through $N$. Counting the pairs $(v, j)$ with $v \in B \cap F^j$ and $1 \le j \le N$ first by vector and then by level gives $\sum_{v \in B}o_N(v) = \sum_{j=1}^N \dim F^j$. If $F^N \neq 0$, each of the $N$ subspaces $F^1, \dots, F^N$ has dimension at least one, giving $rC \ge r\mu_N(F) \ge N$, a contradiction. $\square$

**17.12 Remark (Simultaneous tests).** Let $V \subset \mathbf{C}[X_1, \dots, X_m]$ be finite dimensional and nonzero. Fix holomorphic maps $\gamma_1, \dots, \gamma_l$ from neighbourhoods of zero into $\mathbf{C}^m$. For every integer $j \ge 1$ the first $j$ coefficients can be retained simultaneously by the linear map
$$V \longrightarrow \bigoplus_{i=1}^l \mathbf{C}[t]/(t^j), \qquad P \longmapsto \bigl((P \circ \gamma_i)(t) \bmod t^j\bigr)_i.$$
Here reducing a germ modulo $t^j$ means taking its Taylor polynomial of degree less than $j$. This is the unique residue class with that expansion, because two representatives have equal lower coefficients exactly when their difference is divisible by $t^j$.

Let $F^j$ be the kernel of this map, with $F^0 = V$. A polynomial vanishes identically along all the curve germs exactly when it belongs to $\bigcap_j F^j$. If $\mu_N(F) \le C$ for all $N$, take $N > C\dim V$. The preceding proposition gives $F^N = 0$, so no nonzero $P \in V$ vanishes identically on all the curves. The dimension $r = \dim V$ must be kept fixed, or the bound must ensure $r\mu_N(F) < N$ at the chosen level. Likewise the tests must apply to the same polynomial. Two coordinate forms on $\mathbf{C}^2$ each have a one-dimensional kernel, whereas their joint kernel is zero.

**17.13 Definition (Periods).** Let $a, b$ be positive integers. For differential forms $\omega_i = f_i(w)\,dw$ ($1 \le i \le a$) and piecewise smooth paths $\gamma_j$ ($1 \le j \le b$) on which all integrals exist, define the period matrix $\Pi \in M^a_b(\mathbf{C})$ by
$$\Pi_{ij} = \int_{\gamma_j}\omega_i.$$
If a group $G$ acts on $M^a_b(\mathbf{C})$, the orbit of $\Pi$ is the set $\{g \cdot \Pi : g \in G\}$.

**17.14 Remark.** The arithmetic input described in [MO] concerns propagation of equations on much more general period matrices to an orbit. In our translation model Proposition 17.6 determines exactly what such propagation would imply. For transcendental endpoints the variation of the endpoints is a further issue [SC].

**17.15 Remark (Odd zeta values).** The assertion considered in [OZ] is algebraic independence of $\pi, \zeta(3), \zeta(5), \dots$ over $\mathbf{Q}$, meaning independence of every finite subfamily. To understand how periods enter this question, we can begin with the series of §16 and derive an integral representation in which the exponent $k$ counts integrations.

**17.16 Proposition.** For every integer $k \ge 2$ one has
$$\zeta(k) = \int_{0 < t < x_1 < \cdots < x_{k-1} < 1} \frac{dt}{1 - t}\frac{dx_1}{x_1}\cdots\frac{dx_{k-1}}{x_{k-1}}.$$

*Proof.* Fix $0 < t < 1$. Partition the cube $(t, 1)^{k-1}$ by the order of its coordinates. The coincidence sets have measure zero. Permutation symmetry of the integrand gives
$$\int_{t < x_1 < \cdots < x_{k-1} < 1} \prod_{j=1}^{k-1}\frac{dx_j}{x_j} = \frac{1}{(k-1)!}\left(\int_t^1 \frac{dx}{x}\right)^{k-1} = \frac{(-\ln t)^{k-1}}{(k-1)!}.$$
Expand $1/(1 - t) = \sum_{n \ge 1}t^{n-1}$. All terms are nonnegative, so monotone convergence permits integration term by term. With $u = -\ln t$,
$$\int_0^1 t^{n-1}(-\ln t)^{k-1}\,dt = \int_0^\infty e^{-nu}u^{k-1}\,du = \frac{(k-1)!}{n^k}.$$
For the last equality integrate by parts, reducing each positive exponent $j$ to $j - 1$ with multiplier $j/n$. The boundary terms vanish and the integral at exponent zero equals $1/n$. Summing gives the convergent series for $\zeta(k)$. $\square$

**17.17 Remark.** This representation applies equally to even and odd integers. Thus an argument distinguishing the odd values must use additional structure. In the approach described by [OZ] one must identify the group acting on these integrals and establish propagation of their algebraic relations.

One can see the obstruction already for two integrals. Replacing an integrand by twice itself gives a second integral satisfying a rational linear relation with the first, regardless of the dimension of the domain of integration. What the formula supplies is a representation of the numbers. Proving independence would require a reason why no nonzero rational polynomial can vanish on the resulting tuple.
