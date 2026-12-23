# 9 The planar inequality

**9.1 Remark.** Throughout this section we assume Hypothesis 6.3. Fix a nonempty finite set $S \subset \mathbf{R}^2$ of distinct points. Every tensor is placed at these points, inserting unused sites as necessary. Theorem 8.8 requires no assumption about spectral points. Why introduce them here? An estimate for $J(Z)$ derived from cuts would still encounter the direct sum obstruction of §4. For an upper estimate on a sum of restrictions we need a quantity to which Proposition 5.4 applies uniformly.

**9.2 Definition (Planar supremum).** For each complex format $V$ on $S$, define the planar supremum $P : V^{\otimes} \to \mathbf{R} \cup \{-\infty\}$ by
$$P(T) = \sup_H H(T),$$
where $H$ ranges over all compatible planar families of §6. Put $P(0) = -\infty$. Write $D = \operatorname{diam} S = \max_{s,t \in S}|s-t|$ and $N = \prod_s \dim V_s$ for the number of entries of the given format.

**9.3 Proposition.** Let $V$ be a complex format on $S$ and $0 \neq T \in V^{\otimes}$. With $N = \prod_s \dim V_s$ one has $0 \le P(T) \le D\log N$. For any nonzero tensors $U, W$ on $S$ and positive integers $n$,
$$P(UW) \le P(U) + P(W), \qquad P(T^{\otimes n}) = nP(T).$$
For a network $Y$, $P(Y) = w(Y)$. For $m \ge 1$ and $Z_1, \dots, Z_m \in V^{\otimes}$, put $Z = \sum_{i=1}^m Z_i$. If $Z_i \preceq Y_i$ for networks $Y_i$ of weight at most $c$, then
$$P(Z) \le c + \Delta(S)\log m.$$

*Proof.* Every spectral point is at least one on a nonzero tensor. Moving all factors to a single point of $S$ gives value zero and changes $H$ by at most $D\sum_s\log\dim V_s$ by Proposition 6.5. This bound is independent of $H$. For products take the supremum of $H(U) + H(W)$, bounding the two terms separately. For a power the expression is $nH(T)$, so the supremum is exactly $nP(T)$. All families give the same value on $Y$. Finally each $H(Z_i) \le H(Y_i) \le c$. Apply Proposition 5.4 before taking the supremum. If $S$ is a singleton the assertion follows from the one-point rule. $\square$

**9.4 Remark (The arithmetic input).** Take a decomposition $Y = Z + G + L$ as in Definition 8.6 with a network target in its defining bases. We want a lower bound on $P(Z)$. The sum inequality applied to the decomposition bounds only the maximum of the three values. In particular a small nonzero scalar multiple of $Y$ still has value $w(Y)$, by mutual restriction. Some use of the arithmetic hypotheses is therefore indispensable.

**9.5 Definition (Error parameters).** Let $V$ be a complex format on $S$. Given a two-error decomposition $(Z, G, L)$ of a network $Y \in V^{\otimes}$ with parameters $(b, q, \varepsilon)$ in its defining bases, put
$$\alpha = \log(1 + 3\varepsilon), \qquad \beta = \frac{b}{b + q}, \qquad \theta = 1 - \alpha - \beta, \qquad w = w(Y).$$
For $U \in V^{\otimes}$ put $K_U = \max(0, P(U) - w)$, in particular $K_0 = 0$.

**9.6 Remark.** When $\theta > 0$, the triple $(\theta, \alpha, \beta)$ is a probability vector. The entropy below is the function defined in §6. The thresholds $\alpha$ for norm decay and $\beta$ for growth of divisibility will be derived from elementary estimates in §10. Those estimates do not suffice to prove the following input.

**9.7 External hypothesis (Refined comparison, AT, Thm. 8.1).** For every network $Y$ on $S$ and two-error decomposition $(Z, G, L)$ with $\theta > 0$ in Definition 9.5, assume
$$\theta\bigl(w - P(Z)\bigr) \le \alpha K_L + \beta K_G + \Delta(S)h(\theta, \alpha, \beta).$$

**9.8 Theorem (Planar two-error bound).** Assume Hypothesis 9.7. Let $Y$ be a network with $N$ coordinates in its defining bases. For every two-error decomposition $(Z, G, L)$ with $\theta > 0$ in Definition 9.5, we have $Z \neq 0$ and
$$P(Z) \ge \theta w - (\alpha + \beta)D\log N - \Delta(S)\log 3.$$

*Proof.* Since $\theta > 0$, we have $\log(1 + 3\varepsilon) < 1$, hence $\varepsilon < 1/3$. If $Z = 0$, each unit entry of $Y$ differs from the corresponding even entry of $G$ by at least one. Summing squares gives $\|L\|_F^2 \ge \|Y\|_F^2$, a contradiction.

By Proposition 9.3, $P(Z) \ge 0$ and $K_L, K_G \le D\log N$. Comparing with the uniform distribution as in §6 gives $h(\theta, \alpha, \beta) \le \log 3$. Rearranging Hypothesis 9.7 now gives
$$P(Z) \ge \theta P(Z) \ge \theta w - \alpha K_L - \beta K_G - \Delta(S)\log 3.$$
Substitution proves the claim. $\square$

**9.9 Corollary.** Assume Hypothesis 9.7. Fix a network $Y$ on $S$. For each $n \ge 1$ suppose $Y^{\otimes n} = Z_n + G_n + L_n$ is a decomposition as in Definition 8.6 with $\varepsilon_n \to 0$ and $b_n/q_n \to 0$. Then
$$\liminf_{n \to \infty} n^{-1}P(Z_n) \ge w(Y).$$
If $Z_n$ is a sum of $2^{o(n)}$ network restrictions of weights at most $c_n$, then
$$\liminf_{n \to \infty} \frac{c_n}{n} \ge w(Y).$$

*Proof.* The hypotheses imply $\alpha_n, \beta_n \to 0$, so $\theta_n > 0$ eventually. The power has weight $nw(Y)$ and $N^n$ entries. Dividing Theorem 9.8 by $n$ gives
$$\frac{P(Z_n)}{n} \ge \theta_n w(Y) - (\alpha_n + \beta_n)D\log N - \frac{\Delta(S)\log 3}{n}.$$
The right side tends to $w(Y)$. For $m_n$ summands Proposition 9.3 gives $P(Z_n) \le c_n + \Delta(S)\log m_n$. The last term is $o(n)$. $\square$

**9.10 Remark.** Assume Hypothesis 9.7. Let $Y$ be a network in its defining bases and $Z$ an integral tensor in the same space with $Z \equiv Y \pmod 2$ entrywise. Each coefficient of a power is a product of coefficients, so $Y^{\otimes n} - Z^{\otimes n}$ has even entries. Take this difference as $G_n$ and set $L_n = 0$, $b_n = 0$, $q_n = 1$. By Corollary 9.9 and $P(Z^{\otimes n}) = nP(Z)$ we obtain $P(Z) \ge w(Y)$. A fixed relative norm error need not persist under powers. For $Z = (1 + \eta)Y$, $\eta > 0$, it becomes $(1 + \eta)^n - 1$.

**9.11 Remark (Finite multiplicities).** Retain the hypotheses on $S, Y$ and the decompositions of Corollary 9.9, but drop both limiting assumptions. Suppose that $Z_n$ is the sum of $m_n \ge 1$ restrictions of networks each of weight at most $c_n$. How do the errors and the number of summands affect the bound at a given $n$? For $t_n = \alpha_n + \beta_n < 1$, the proof gives
$$\frac{c_n}{n} \ge w(Y) - t_n\bigl(w(Y) + D\log N\bigr) - \frac{\Delta(S)\log(3m_n)}{n}.$$
Thus if $\limsup t_n \le t < 1$ and $\limsup n^{-1}\log m_n \le \rho$, the lower limit is at least $w(Y) - t(w(Y) + D\log N) - \rho\Delta(S)$. For a single binary diagonal on a unit equilateral triangle the expression becomes
$$\frac{3}{2} - \frac{9}{2}t - \frac{3}{2}\rho.$$
The coefficient of $t$ involves the log dimension of the entire ambient tensor space, whereas the coefficient of $\rho$ involves only the width. In particular the two losses cannot be interchanged.

**9.12 Example.** In Remark 9.11 fix the sites $S$ and the network $Y$ and take $m_n = n^3$, $b_n = n$, $q_n = n^2$ and $\varepsilon_n = 1/n$. Then $t_n = O(1/n)$, so multiplying the finite estimate by $n$ bounds the total loss by $3\Delta(S)\log n + O(1)$. If instead $Z_n$ is integral and congruent to $Y^{\otimes n}$ modulo two, apply the congruence argument for each fixed $n$. It gives $P(Z_n) \ge nw(Y)$, so $nw(Y) - c_n \le 3\Delta(S)\log n$ by Proposition 9.3.
