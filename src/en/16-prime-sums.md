# 16 Prime sums and residue classes

**16.1 Remark.** A residue class calculation can give an exact rank without saying how often the relevant primes occur. To separate these questions we first recall the analytic statement at issue, then compute what one extra base-$q$ digit contributes to a rank.

Let $s$ be complex. For a positive integer $n$ set $n^{-s} = \exp(-s\ln n)$. For $\Re s > 1$ put $\zeta(s) = \sum_{n \ge 1} n^{-s}$. For a finite set of primes the product of their geometric series sums $n^{-s}$ over exactly the integers whose prime factors lie in that set, by unique factorisation. Absolute convergence for $\Re s > 1$ therefore gives
$$\zeta(s) = \prod_p (1 - p^{-s})^{-1}.$$

**16.2 Definition (Dedekind zeta function).** For a number field $K$ and a nonzero ideal $\mathfrak{a} \subseteq \mathcal{O}_K$ put $N\mathfrak{a} = |\mathcal{O}_K/\mathfrak{a}|$. The Dedekind zeta function is given on $\Re s > 1$ by
$$\zeta_K(s) = \sum_{0 \neq \mathfrak{a} \subseteq \mathcal{O}_K} (N\mathfrak{a})^{-s},$$
the sum being over integral ideals. For $K = \mathbf{Q}$ the ideals are $n\mathbf{Z}$ with $n \ge 1$ and $N(n\mathbf{Z}) = n$, giving the preceding series.

**16.3 Remark.** We use the classical theorems on absolute convergence in this half-plane and meromorphic continuation to $\mathbf{C}$. The continuation is unique by the identity theorem. The classical functional equation gives the symmetry $s \mapsto 1 - s$ of zeros in the strip $0 < \Re s < 1$.

**16.4 Conjecture (Extended Riemann hypothesis).** For every number field $K$, every zero $s$ of the meromorphic continuation of $\zeta_K$ with $0 < \Re s < 1$ satisfies $\Re s = 1/2$.

**16.5 Remark (A finite rank calculation).** Suppose a list of residues modulo $q^m$ has been specified, where $q$ is prime and $m \ge 1$. How many distinct refinements arise when we record one more digit of an entry $y$? If the other entries already determine this digit, there is only one. Otherwise there may be as many as $q$. To express the count as a rank, we shall associate a basis vector to each distinct list.

**16.6 Definition (Increment of logarithmic rank).** Let $\Omega, B, C$ be finite nonempty sets. For $f : \Omega \to B$ write $k^{\Omega}$ and $k^{B}$ for the respective coordinate spaces over a fixed field $k$, with bases indexed by the displayed sets. For the two-site format $V = (k^{\Omega}, k^{B})$ define
$$T_f = \sum_{x \in \Omega} e_x \otimes e_{f(x)} \in V^{\otimes}.$$
For $g : \Omega \to C$ define $(f, g) : \Omega \to B \times C$ by $(f, g)(x) = (f(x), g(x))$ and define
$$I(g \mid f) = \log\operatorname{rank} T_{(f,g)} - \log\operatorname{rank} T_f.$$

**16.7 Remark.** For maps $f : \Omega \to B$ and $g : \Omega \to C$ between finite nonempty sets, contracting $T_f$ with $e_x^*$ at $x \in \Omega$ gives $e_{f(x)}$, so the image of the flattening is precisely the span of the basis vectors indexed by $f(\Omega)$. Distinct basis vectors are independent over every field. Therefore
$$2^{I(g \mid f)} = \frac{|(f, g)(\Omega)|}{|f(\Omega)|} = \frac{1}{|f(\Omega)|}\sum_{b \in f(\Omega)}|g(f^{-1}(b))|.$$
Thus $I(g \mid f)$ is the logarithm of the mean number of distinct $g$-values on a fibre, with uniform weight on the distinct $f$-values.

**16.8 Proposition.** Fix a prime $q$ and a positive integer $m$. Put
$$\Omega = \{0, \dots, q^m - 1\} \times \{0, \dots, q - 1\}^2$$
and let $u, v, b$ be the three coordinate projections on $\Omega$, in that order. Define $y, c_1, c_2 : \Omega \to \{0, \dots, q^{m+1} - 1\}$ by $y = u + q^m v$, $c_1 = v$ and $c_2 = (v - b) \bmod q$, taking the least nonnegative residue. Then
$$I(y \mid (u, c_1)) = 0, \qquad I(y \mid (u, c_2)) = \log q.$$

*Proof.* On each fibre of $(u, c_1)$ the function $y = u + q^m c_1$ is constant. Fix $(s, t)$ in the image of $(u, c_2)$. Its fibre consists of the points $(s, j, (j - t) \bmod q)$ for $0 \le j < q$. Their images $s + q^m j$ under $y$ are pairwise distinct. The two assertions follow from the fibre formula. $\square$

**16.9 Remark.** Retain the notation of the preceding proposition and suppose $m = q^j$ for an integer $j \ge 0$. In $\mathbf{F}_q$ the map $x \mapsto x^q$ fixes every element by Fermat's little theorem. Iterating it when $m$ is a power of $q$ gives $b^m \equiv b \pmod q$. Thus
$$y = u + q^m(v - b^m) + (qb)^m$$
exhibits an $m$th power while retaining $v - b^m \equiv c_2 \pmod q$. In the array of exact values, each integer in the image labels a distinct basis vector. Reducing coefficients modulo $q$ preserves the distinction between $e_0$ and $e_q$, whereas reducing the integer index itself identifies them.

**16.10 Remark (The analytic estimate that would be needed).** In the preceding calculation one new digit contributes at most $\log q$. Thus $m$ such contributions give at most $m\log q$. How much larger must a competing lower bound be if we allow a further $\lfloor\sqrt{\log m}\rfloor$ digits?

Let $q$ be a fixed prime, $X, t > 0$, and $E$ a finite union of intervals in $[a, b]$ for some $0 < a < b$. Define
$$S(X, t; E) = \sum_{\substack{p\text{ prime}\\ t^p/X \in E}} \frac{p - 1}{p^2}\log p.$$
The logarithmic length $\int_E dx/(x\ln 2)$ is unchanged by dilation and equals $\log q$ on $(1, q]$. Fix an unbounded set $J$ of positive integers. For each $m \in J$ choose $X_m > 0$, an interval union $E_m$ as above and a nonempty set $D_m \subset (0, \infty)$. Suppose there are constants $c, \xi > 0$ such that
$$mS(X_m, t; E_m) \ge m\log q + c m^\xi$$
for every such $m$ and every $t \in D_m$. Write $S = S(X_m, t; E_m)$. For $A = \lfloor\sqrt{\log m}\rfloor$ and any integer $y$ with $0 < |y| < q^{m+A}$ it follows that
$$mS - \log|y| > c m^\xi - A\log q \to \infty.$$
Here the lower bound tends to infinity uniformly in $t$ and $y$, since $\sqrt{\log m} = o(m^\xi)$. The uniform estimate is an input in the argument described in [RH]. It does not follow by expanding the Euler product in the strip.

**16.11 Remark.** The prime sum would give a lower bound. To state what it would have to contradict, suppose a construction adds output indices to an integral array and also copies labels. Theorem 6.10 bounds the cost of those copies over $\mathbf{C}$. We now isolate the further comparison needed when the output coefficients are reduced modulo a prime.

**16.12 Definition (Normalized excess).** Fix a prime $q$, a compatible family $H$ and a real-valued function $J_q$ on nonzero placed coordinate arrays over $\mathbf{F}_q$. Here $J_q$ is distinct from the function $J$ of §4.

Let $D$ denote a tuple
$$\bigl(T, T^+, n, (d_j, A_j, B_j)_{j=1}^l\bigr)$$
where $T, T^+$ are integral arrays at specified planar placements, $T \neq 0$, $T^+ \bmod q \neq 0$, $n \ge 1$, $l \ge 0$ and $d_j \ge 1$ are integers, and $A_j, B_j$ are finite planar sets with $A_j \neq \emptyset$. Put
$$B(D) = \sum_{j=1}^l \bigl(\Delta(A_j \cup B_j) - \Delta(A_j)\bigr)\log d_j,$$
$$e(D) = \frac{J_q(T^+ \bmod q) - H(T) - B(D)}{n}.$$
We call $e(D)$ the normalized excess. The superscript in $T^+$ is a name for the second array. The definition imposes no copying relation between the two arrays. In the intended application $n$ counts additional output indices, and $B(D)$ sums the upper bounds of Theorem 6.10 for the auxiliary copies.

**16.13 Lemma.** Fix $q, H, J_q$ as in Definition 16.12. For each integer $m \ge 2$ let $\mathcal{A}_m$ be a nonempty set of tuples of that definition. Put
$$A_m = \lfloor\sqrt{\log m}\rfloor.$$
If
$$\limsup_{m \to \infty}\sup_{D \in \mathcal{A}_m} e(D) \le 0,$$
then no choice $D_m \in \mathcal{A}_m$ satisfies
$$\liminf_{m \to \infty}\frac{e(D_m)}{A_m} > 0.$$

*Proof.* Divide $e(D_m) \le \sup_{\mathcal{A}_m} e$ by $A_m$ and take upper limits. For all sufficiently large $m$ the right side is bounded above by $1/A_m$, which tends to zero. $\square$

**16.14 Remark.** Why take the supremum before the limit? Consider a two-element class at each level, with excesses $0$ and $A_m$. The first choice satisfies an upper bound of zero at every level, and the second has excess divided by $A_m$ equal to one. There is no contradiction. The supremum is $A_m$, so the hypothesis of the lemma fails.

The application described in [RH, Thms. 5.5–5.6] requires the same classes $\mathcal{A}_m$ for both bounds. The upper estimate must apply to every admissible tuple, including the one constructed for the lower estimate. The one-digit calculation proves neither the uniform bound nor its dependence on a hypothetical zero off the critical line.
