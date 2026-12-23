# 15 Radicals and a distinguished position

**15.1 Remark.** If a positive integer $n$ contains a prime factor $p$ to a high power, the set of its prime divisors gives little information about its size. Suppose, however, that three such integers satisfy one additive relation and are relatively prime. Can the three sets of prime divisors together bound the largest integer?

**15.2 Definition (Radical and height of a triple).** For a positive integer $n$ its radical is $\operatorname{rad}(n) = \prod_{p \mid n} p$, the product over distinct prime divisors. Put $\operatorname{rad}(1) = 1$. In this section a triple means positive integers $a \le b$, $c = a + b$, $\gcd(a, b) = 1$. Write $H_0 = \log c$ for its logarithmic height and $R = \log\operatorname{rad}(abc)$.

**15.3 Conjecture (abc).** For every real $\varepsilon > 0$ there exists $K_\varepsilon > 0$ such that for every triple
$$c \le K_\varepsilon\operatorname{rad}(abc)^{1+\varepsilon}.$$
The constant is allowed to depend on $\varepsilon$ alone.

**15.4 Remark.** Fix $\varepsilon > 0$. Increasing $K_\varepsilon$ to the largest of its present value and finitely many exceptional ratios $c/\operatorname{rad}(abc)^{1+\varepsilon}$ eliminates those exceptions. Thus a failure must persist along triples of unbounded height.

**15.5 Proposition.** The following conditions are equivalent.
1. Conjecture 15.3 fails.
2. There are a real number $\eta \in (0, 1)$ and a sequence of triples $(a_j, b_j, c_j)$ such that $\log c_j \to \infty$ and
$$\log\operatorname{rad}(a_jb_jc_j) \le (1 - \eta)\log c_j \qquad (j \ge 1).$$

*Proof.* If the conjecture fails, choose $\varepsilon > 0$ and triples with $c/\operatorname{rad}(abc)^{1+\varepsilon} \to \infty$. Their heights tend to infinity because this ratio is at most $c$. Once the ratio exceeds one we have $H_0 > (1 + \varepsilon)R$, which gives the claim with $\eta = \varepsilon/(1 + \varepsilon)$. Conversely choose $\varepsilon > 0$ with $(1 + \varepsilon)(1 - \eta) < 1$. Then
$$H_0 - (1 + \varepsilon)R \ge [1 - (1 + \varepsilon)(1 - \eta)]H_0 \to \infty.$$
No fixed $K_\varepsilon$ suffices. $\square$

**15.6 Remark (Repeated factors).** For an integer $n > 0$ the excess $\log n - \log\operatorname{rad}(n)$ is $\sum_{p \mid n}(\operatorname{ord}_p n - 1)\log p$. No prime occurs in two members of our triple. Thus if we may choose a member separately at each prime we can sum all three excesses. What must this saving exceed? On a sequence as in the proposition we have $b \ge c/2$, so $\log b - R \ge \eta H_0 - 1$. To write this difference in terms of the three excesses, subtract their sum from $\log a + \log c$ and divide by two. This gives
$$\frac{H_0 + \log a}{2} - \frac{\log a + \log b + \log c - R}{2} = \frac{R - \log b}{2} \le \frac{1 - \eta H_0}{2},$$
since $b \ge c/2$. Theorem 13.18 gives an upper estimate if we can realise this deficit by a sum of local log norms and also bound their positive parts. For a contradiction we need an array whose value exceeds that estimate.

**15.7 Proposition (Position test).** Fix a compatible planar family $H$, a positive integer $m$ and a finite-dimensional complex vector space $V$ with linearly independent vectors $u, c$. Here $c$ denotes a vector, unrelated to the integer in a triple. For $k \in [m]$ put
$$v_k = u^{\otimes(k-1)} \otimes c \otimes u^{\otimes(m-k)},$$
omitting factors of exponent zero. At the vertices $A, B, C$ of a unit equilateral triangle define a format $F$ by $F_A = \mathbf{C}^m$, $F_B = V^{\otimes m}$, $F_C = \mathbf{C}$. Define $X_m \in F^{\otimes}$ by
$$X_m = \sum_{k=1}^m e_k \otimes v_k \otimes 1.$$
Then $D_{ABC}(m) \preceq X_m D_{BC}(m)$, and
$$H(X_m) \ge \frac{1}{2}\log m.$$

*Proof.* Extend $(u, c)$ to a basis of $V$ and take its first two dual forms $f, g$, so that $(f(u), f(c)) = (1, 0)$ and $(g(u), g(c)) = (0, 1)$. For each $j$ let $\ell_j$ be the tensor product of $f$ except for $g$ at $j$. At $B$ apply $v \otimes e_j \mapsto \ell_j(v)e_j$. Since $\ell_j(v_k) = \mathbf{1}_{j=k}$ the result is the diagonal. Monotonicity and additivity give
$$\frac{3}{2}\log m \le H(X_m) + \log m.$$
Subtract $\log m$. $\square$

**15.8 Remark.** In Proposition 15.7 the identities $\ell_j(v_k) = \delta_{jk}$ imply that the $v_k$ are independent. At $B$ the maps $e_k \mapsto v_k$ and $v \mapsto (\ell_j(v))_{j=1}^m$ therefore give $X_m \sim D_{AB}(m)$. Hence $H(X_m) = \log m$. The interest of the weaker proof is that it only uses the displayed restriction. It applies without identifying a two-site flattening.

**15.9 Corollary.** Fix a field, embedding, site set $S$ and family $H$ as in Hypothesis 13.14, with $w = \Delta(S) > 0$. Let $\sigma, \delta > 0$ and $B, C \in \mathbf{R}$. Only finitely many positive integers $m$ admit both of the following for the same nonzero tensor $X_m$:
1. decompositions satisfying Theorem 13.18 with the specified $\sigma$ and $\max_v H(Y_v) \le B$;
2. a tensor $U_m$ on $S$ such that $D_S(m) \preceq X_m U_m$ over $\mathbf{C}$ and $H(U_m) \le (w - \delta)\log m + C$.

*Proof.* Suppose both conditions hold for an unbounded sequence of $m$. The restriction gives $w\log m \le H(X_m) + H(U_m)$, hence $\delta\log m - C \le H(X_m)$. But Theorem 13.18 gives
$$H(X_m) \le B + w\log\frac{3}{2^\gamma - 1}, \qquad \gamma = \frac{\sigma}{2(\sigma + 20)}.$$
The right side is fixed while the lower bound tends to infinity. $\square$

**15.10 Remark.** We can now specify what the argument in [ABC] must supply. Failure of the radical inequality would give triples with $\log b - R \ge \eta H_0 - 1$. It would still be necessary to associate to these triples arrays and decompositions satisfying both estimates in Theorem 13.18, with a common positive $\sigma$ and unbounded $m$. The estimate at one place alone gives no bound on the sum of the positive parts.

Why is the position test relevant? If an array admits the restriction of Proposition 15.7 with auxiliary factor of value $\log m$, then its own value is at least $\frac{1}{2}\log m$. A uniform bound on all $H(Y_v)$ would contradict this for large $m$. Both arguments must concern the same array. The position must remain detectable after reduction and the errors of incorrect positions must be bounded uniformly. Neither property follows from the scalar inequality above. This is where the arithmetic construction enters.
