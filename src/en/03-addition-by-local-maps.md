# 3 Addition by local maps

**3.1 Remark.** In §2 we proved that a single cut can give a lower bound on tensor rank. When is that bound attained? We shall construct a decomposition attaining it for the addition table on two intervals. A feature of the construction will also help with the mixed terms of §0.

Let $k$ be a field. We number bases from zero in this section. Consider the array of the relation $i + j = h$ on two finite intervals of integers and their sumset. Expansion in the canonical basis gives one simple tensor for each pair $(i, j)$. The third flattening suggests a smaller number, namely the cardinality of the sumset. To attain it we must separate the variables while preserving the sum. The identity $t^{i+j} = t^i t^j$ does precisely this.

**3.2 Definition.** For a $k$-space $V$, a polynomial with coefficients in $V$ is a finite formal sum $F(t) = \sum_{j \ge 0} v_j t^j$, with $v_j \in V$. Write $[t^a]F = v_a$ for its coefficient, understood as zero beyond its degree. Evaluation at $x \in k$ means $\sum_j x^j v_j$.

**3.3 Lemma (Coefficient extraction).** Let $D \ge 0$ be an integer and suppose $|k| \ge D + 1$. Choose distinct $t_0, \dots, t_D \in k$. For every vector polynomial $F$ over $k$ of degree at most $D$ and every integer $a \ge 0$,
$$[t^a]F(t) = \sum_{i=0}^D c_i F(t_i), \qquad c_i = [t^a] \prod_{j \neq i} \frac{t - t_j}{t_i - t_j}.$$

*Proof.* Write $\ell_i(t)$ for the product in the formula for $c_i$. Since $\ell_i(t_j) = \delta_{ij}$, the polynomial $F(t) - \sum_{i=0}^D \ell_i(t) F(t_i)$ vanishes at every node. In a basis of the span of the coefficients, each component has degree at most $D$ and $D + 1$ distinct roots, so is identically zero. Equate coefficients of $t^a$. $\square$

**3.4 Theorem.** Let $m, n$ be positive integers, put $d = m + n - 1$ and let $k$ be a field with $|k| \ge d$. In $k^m \otimes k^n \otimes k^d$ the tensor
$$A_{m,n} = \sum_{0 \le i < m,\ 0 \le j < n} e_i \otimes e_j \otimes e_{i+j}$$
has rank $d$.

*Proof.* For $0 \le h < d$ take $i = \min(h, m - 1)$ and $j = h - i$. Then $0 \le j < n$ and $i + j = h$. Contracting the last leg by its coordinate forms gives $d$ nonzero arrays of pairwise disjoint support. They are linearly independent, so the cut rank is $d$.

For the opposite inequality choose distinct $t_0, \dots, t_{d-1} \in k$ and apply Lemma 3.3 to
$$F(t) = \left(\sum_{i < m} t^i e_i\right) \otimes \left(\sum_{j < n} t^j e_j\right),$$
with indices starting at zero. For $0 \le j < d$ let $L_j$ be the unique scalar polynomial of degree at most $d - 1$ equal to one at $t_j$ and zero at the other $d - 1$ nodes. Its formula is the product in Lemma 3.3. The coefficient of $t^h$ in $F$ is exactly $\sum_{i+j=h} e_i \otimes e_j$ with $0 \le i < m$, $0 \le j < n$. Since $F$ has degree at most $d - 1$,
$$A_{m,n} = \sum_{h=0}^{d-1} ([t^h]F) \otimes e_h = \sum_{j=0}^{d-1} F(t_j) \otimes \left(\sum_{h=0}^{d-1} ([t^h]L_j) e_h\right).$$
Each $F(t_j)$ is simple by its displayed factorisation. The last sum gives the required $d$ terms. $\square$

**3.5 Example.** For $m = n = 2$ over $\mathbf{Q}$, the defining sum for $A_{2,2}$ has four terms. What are the three terms in the proof? Take nodes $0, 1, -1$. The polynomials $1 - t^2$, $(t^2 + t)/2$ and $(t^2 - t)/2$ respectively have value one at their own node and zero at the others. Substitution gives
$$A_{2,2} = e_0 \otimes e_0 \otimes (e_0 - e_2) + \frac{1}{2}(e_0 + e_1) \otimes (e_0 + e_1) \otimes (e_2 + e_1) + \frac{1}{2}(e_0 - e_1) \otimes (e_0 - e_1) \otimes (e_2 - e_1).$$
Contraction at the last site by $e_1^*$ gives half the difference of $(e_0 + e_1)^{\otimes 2}$ and $(e_0 - e_1)^{\otimes 2}$. The terms with equal indices cancel, leaving $e_0 \otimes e_1 + e_1 \otimes e_0$.

**3.6 Remark (Equations on the indices).** Choose local bases for a tensor $T$ on three sites numbered $1, 2, 3$. Suppose we want to retain just the coefficients $T_i$ satisfying an equation such as $i_1 + i_2 = i_3$. At site $1$ a linear map can multiply the basis vector $e_j$ by $t^j$, but its definition cannot depend on $i_2$ or $i_3$. The three local multipliers $t^{i_1}$, $t^{i_2}$, $t^{D - i_3}$, with $D$ an upper bound on $i_3$, give total degree $D$ precisely at the desired indices. How do we implement the linear combination of evaluations in Lemma 3.3 by a single restriction? A shared label supplies the same evaluation index at every site.

**3.7 Proposition.** Let $V$ be a $k$-format on $S$. Choose an ordered basis of each $V_s$ and let $T \in V^{\otimes}$. For each $s \in S$ fix a nonnegative integer $D_s$ and a map $a_s$ from the local index set to $\{0, \dots, D_s\}$. Put $D = \sum_s D_s$ and suppose $k$ contains $D + 1$ distinct elements. For an integer $0 \le b \le D$ define $T' \in V^{\otimes}$ by its coefficients
$$T'_i = T_i \, \mathbf{1}_{\sum_s a_s(i_s) = b}.$$
Then $T' \preceq T D_S(D + 1)$.

*Proof.* Choose distinct nodes $t_0, \dots, t_D \in k$. Index the basis of the added diagonal by $0, \dots, D$ and take the weights $c_j$ of Lemma 3.3 at degree $b$. Write $e_{s,i_s}$ for the chosen basis vectors of $V_s$. At each site define the linear map $V_s \otimes k^{D+1} \to V_s$ on basis vectors by
$$e_{s,i_s} \otimes e_j \longmapsto t_j^{a_s(i_s)} e_{s,i_s},$$
with $t^0 = 1$ even at zero. Choose one site at which to multiply the displayed image by the additional scalar $c_j$. The coefficient after applying these maps to $T D_S(D + 1)$ is
$$T_i \sum_{j=0}^D c_j t_j^{\sum_s a_s(i_s)}.$$
The sum extracts degree $b$ from one monomial and is therefore the required indicator. $\square$

**3.8 Remark.** In Proposition 3.7, if $a_s = 0$ outside a nonempty $I \subseteq S$, then $T' \preceq T D_I(D + 1)$. Indeed take identity maps off $I$ and put the scalar weights at a site of $I$. In §6 the exponents will first impose one equation. Its solutions will then allow a second, quadratic condition to be written as a sum of local functions.
