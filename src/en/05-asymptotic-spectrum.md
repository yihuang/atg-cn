# 5 The asymptotic spectrum

**5.1 Remark.** For tensors in one tensor space, Proposition 1.30 realises their sum as a restriction of their direct sum by applying the map $(u, v) \mapsto u + v$ at each site. Thus a monotone invariant with an exact direct sum law would bound the value of an ordinary sum. The example in §4 suggests imposing the law before attempting to incorporate distances. Matrix rank supplies the model.

**5.2 Definition (Spectral point).** Fix a field $k$ and a finite set $S$ with $|S| \ge 2$. A spectral point on $S$ over $k$ is a family of functions
$$\phi_V : V^{\otimes} \longrightarrow [0, \infty)$$
indexed by the formats $V$ over $k$ on $S$. Write $\phi(T) = \phi_V(T)$ when $T \in V^{\otimes}$ is given with its format. For all formats $V, W$ and all $X \in V^{\otimes}$, $Y \in W^{\otimes}$ we require
$$\phi(0) = 0, \qquad \phi(1) = 1,$$
$$\phi(X \oplus Y) = \phi(X) + \phi(Y), \qquad \phi(XY) = \phi(X)\phi(Y),$$
$$X \preceq Y \ \Longrightarrow\ \phi(X) \le \phi(Y).$$
Here $0$ denotes the zero tensor in any format and $1$ is the unit of §1. The set of all spectral points is the asymptotic spectrum. One may restrict to coordinate spaces $k^{d_s}$, since mutual restriction forces equal values.

**5.3 Remark.** For any fixed cut, Proposition 2.7 and the ranks of the zero and unit tensors give a spectral point. For any spectral point $\phi$, since $1 \preceq T$ for $T \neq 0$, one has $\phi(T) \ge 1$. Also $\phi(D_S(d)) = d$ for $d \ge 1$, since the direct sum of $d$ unit tensors is $D_S(d)$ in the coordinate bases. On two sites these conditions determine $\phi$, since row and column reduction identify a matrix of rank $r$ up to mutual restriction with $I_r$.

**5.4 Proposition.** Fix a spectral point $\phi$ on $S$ over $k$, a positive real $a$ and a $k$-format $V$ on $S$. For tensors $T$ of any $k$-format on $S$ put $H(T) = a \log \phi(T)$, with $H(0) = -\infty$ and $2^{-\infty} = 0$. For $m \ge 1$ and $T_1, \dots, T_m \in V^{\otimes}$ one has
$$H\left(\sum_{i=1}^m T_i\right) \le H\left(\bigoplus_{i=1}^m T_i\right) = a \log \sum_{i=1}^m 2^{H(T_i)/a} \le \max_i H(T_i) + a \log m.$$

*Proof.* For each $s$ use the linear map $F_s : \bigoplus_{i=1}^m V_s \to V_s$ given by $(v_1, \dots, v_m) \mapsto \sum_i v_i$. Then $F^{\otimes}(\bigoplus_i T_i) = \sum_i T_i$ by the argument of Proposition 1.30. Monotonicity gives the first inequality. The equality is the addition axiom and the last bound follows by replacing each term by the maximum. $\square$

**5.5 Remark.** For $\phi, a, H$ as in Proposition 5.4 take nonzero tensors $X, Y$ over $k$ on $S$. Suppose $X^{\otimes n}$ is a sum of $m_n$ restrictions of $Y^{\otimes n}$. Applying the last proposition and dividing by $n$ gives
$$H(X) \le H(Y) + \frac{a \log m_n}{n}.$$
Thus even a growing number of summands has no effect on the limiting inequality provided $\log m_n = o(n)$. By Proposition 1.30 we can express the entire construction as one restriction.

**5.6 Definition (Asymptotic restriction).** For formats $V, W$ over $k$ on $S$ and $X \in V^{\otimes}$, $Y \in W^{\otimes}$ write $X \lesssim Y$ if there is a sequence of positive integers $m_n$ such that
$$X^{\otimes n} \preceq \bigoplus_{i=1}^{m_n} Y^{\otimes n} \qquad (n \ge 1), \qquad \lim_{n \to \infty} \frac{\log m_n}{n} = 0.$$
We then say that $X$ is an asymptotic restriction of $Y$.

**5.7 Remark.** Suppose $X \lesssim Y$ with witnesses $(m_n)_{n \ge 1}$. Applying any spectral point $\phi$ gives $\phi(X)^n \le m_n \phi(Y)^n$. Taking $n$th roots gives $\phi(X) \le \phi(Y)$ since $m_n^{1/n} \to 1$. To reverse the implication we use the following input.

**5.8 External hypothesis (Strict comparison, AT, Prop. 3.1).** Let $S$ be finite with $|S| \ge 2$. Suppose that $X, Y$ are nonzero complex tensors on $S$ and that $\phi(X) < \phi(Y)$ for every spectral point over $\mathbf{C}$. Assume that in this case there is an integer $C \ge 1$ such that
$$X^{\otimes n} \preceq \bigoplus_{i=1}^{C} Y^{\otimes n}$$
for every $n \ge 1$.

**5.9 Corollary.** Assume Hypothesis 5.8. Let $X, Y$ be complex tensors on a finite set $S$ with $|S| \ge 2$. If $\phi(X) \le \phi(Y)$ for every spectral point on $S$ over $\mathbf{C}$, then $X \lesssim Y$.

*Proof.* If $X = 0$, zero maps suffice. If $Y = 0$, any cut rank forces $X = 0$. Assume both tensors nonzero. Expand a shortest simple decomposition of $X$ in each of $n$ factors. The result is a sum of $(\operatorname{rank} X)^n$ simple tensors. Each is a restriction of the unit, hence of $Y^{\otimes n}$. Taking direct sums and applying the addition map gives a restriction of $X^{\otimes n}$ from that many copies of $Y^{\otimes n}$. Let $m_n$ be the least positive number of copies for which this restriction holds.

Fix an integer $k \ge 1$. For every spectral point,
$$\phi(X^{\otimes k}) \le \phi(Y)^k < 2\phi(Y)^k = \phi(Y^{\otimes k} \oplus Y^{\otimes k}).$$
Strict comparison applied to this pair gives a constant $C_k$ independent of the power $q$. At each site the map $(u_1, u_2) \otimes v \mapsto (u_1 \otimes v, u_2 \otimes v)$ is an isomorphism by Theorem 1.9. It carries each summand into its corresponding block. Distributing in this way at all $q$ factors gives $m_{qk} \le C_k 2^q$ for $q \ge 1$. Multiplying two witnessing restrictions and distributing again gives $m_{i+j} \le m_i m_j$. Hence for $n = qk + r$ with $q \ge 1$ and $0 \le r < k$,
$$1 \le m_n \le C_k 2^q (\operatorname{rank} X)^r.$$
Taking logarithms and dividing by $n$ gives $\limsup_n (\log m_n)/n \le 1/k$. This holds for every $k$, so the limit is zero. $\square$

**5.10 Lemma (Degeneration).** Let $V, W$ be formats on $S$ over an infinite field, $U \in W^{\otimes}$ and $F(t) = \sum_{j=b}^D t^j X_j$ with $X_j \in V^{\otimes}$ and $0 \le b \le D$. Put $X = X_b$. If $F(t) \preceq U$ for every nonzero $t$, then $X \lesssim U$.

*Proof.* The constant coefficient of $(t^{-b} F(t))^{\otimes n}$ is $X^{\otimes n}$. Lemma 3.3 expresses it as a sum of at most $n(D - b) + 1$ evaluations at nonzero points. Each evaluation is a restriction of $U^{\otimes n}$, since the scalar coefficient and the factor $t^{-bn}$ may be incorporated at one site. Apply Proposition 1.30 to the sum. The number of evaluations suffices because $\log(n(D - b) + 1)/n \to 0$. $\square$

**5.11 Example.** Over an infinite field $k$ take $S = \{1, 2, 3\}$ and $V_s = k^2$ at each site. Put $W = 100 + 010 + 001$ in the word notation of Example 2.10. The polynomial
$$F(t) = (e_0 + t e_1)^{\otimes 3} - e_0^{\otimes 3}$$
has rank at most two at every $t$. Its constant coefficient is zero and its coefficient of $t$ is $W$. Hence $W \lesssim D_S(2)$ by Lemma 5.10.

The image of the first flattening, viewed as a space of matrices, is
$$\left\{ \begin{pmatrix} a & b \\ b & 0 \end{pmatrix} : a, b \in k \right\}.$$
The determinant is $-b^2$. Consequently its singular members form a line. If $W$ were a sum of two simple tensors, the two corresponding matrices of rank at most one would span a space containing the image. Since the image has dimension two they would form a basis of it. Both would belong to its single line of singular matrices, a contradiction. The three displayed terms give the opposite inequality. Thus $W$ has rank three.

**5.12 Remark (Selection by local weights).** Lemma 5.10 also allows us to remove terms of a basis expansion. One may need to impose an equation that involves indices at several sites, although each local map acts on a single factor. If the equation can be expressed as the vanishing of a sum of local weights that is nonnegative on the support, we may select the desired terms as a constant coefficient.

**5.13 Corollary.** Let $V$ be a format on $S$ over an infinite field. Choose local bases as in Theorem 1.9 and take $U \in V^{\otimes}$ with coefficients $U_i$. At each site assign an integer $a_s(i_s)$ to each local basis index. Assume that $a(i) = \sum_s a_s(i_s) \ge 0$ whenever $U_i \neq 0$. The tensor $X \in V^{\otimes}$ with entries $X_i = U_i \mathbf{1}_{a(i)=0}$ satisfies $X \lesssim U$.

*Proof.* For $t \neq 0$ multiply the basis vector at $i_s$ by $t^{a_s(i_s)}$. The resulting array has polynomial entries since each nonzero coefficient is multiplied by $t^{a(i)}$ with $a(i) \ge 0$. Its constant coefficient is $X$. If this is zero the assertion is immediate. Otherwise use Lemma 5.10 with $b = 0$. $\square$
