# 0 A problem of restriction

**0.1 Observation (Diagonal factorisation).** Let $k$ be a field. For positive integers $a, b$, write $M^a_b(k)$ for the space of matrices over $k$ with $a$ rows and $b$ columns. First take $k = \mathbb{C}$ and fix a positive integer $n$. Define coordinatewise multiplication by
$$\mu_n : \mathbb{C}^n \times \mathbb{C}^n \longrightarrow \mathbb{C}^n, \qquad (x, y) \longmapsto (x_1 y_1, \dots, x_n y_n).$$
Define the diagonal inclusion and diagonal extraction by
$$\Delta_n : \mathbb{C}^n \longrightarrow M^n_n(\mathbb{C}), \qquad (\Delta_n(x))_{ij} = \begin{cases} x_i & i = j, \\ 0 & i \neq j, \end{cases}$$
$$\nabla_n : M^n_n(\mathbb{C}) \longrightarrow \mathbb{C}^n, \qquad (\nabla_n(B))_i = B_{ii}$$
for $x \in \mathbb{C}^n$, $B \in M^n_n(\mathbb{C})$ and $1 \le i, j \le n$. Both maps are linear. The bilinear map $\mu_n$ factors through matrix multiplication, since
$$\mu_n(x, y) = \nabla_n\bigl(\Delta_n(x)\Delta_n(y)\bigr) \qquad (x, y \in \mathbb{C}^n).$$
Indeed, the only possibly nonzero summand in the $(i, i)$ entry of the product is $x_i y_i$.

**0.2 Remark.** The last step in this factorisation, extraction of the diagonal, ignores all but $n$ entries of the product matrix.

It is then natural to wonder whether, by substituting other linear maps for the two occurrences of $\Delta_n$ and for $\nabla_n$, we can obtain an analogous factorisation of $\mu_n$ through multiplication of $d \times d$ matrices with $d < n$. Consider the following example for $n = 4$.

**0.3 Example (Four coordinates in $3 \times 3$ matrices).** Define $P, Q : \mathbb{C}^4 \to M^3_3(\mathbb{C})$ by the following formulas for $x, y \in \mathbb{C}^4$. Multiplication gives
$$\underbrace{\begin{pmatrix} x_1 & x_3 & 0 \\ x_2 & 0 & 0 \\ 0 & 0 & x_4 \end{pmatrix}}_{P(x)} \underbrace{\begin{pmatrix} y_1 & y_2 & 0 \\ 0 & 0 & y_3 \\ y_4 & 0 & 0 \end{pmatrix}}_{Q(y)} = \begin{pmatrix} x_1 y_1 & x_1 y_2 & x_3 y_3 \\ x_2 y_1 & x_2 y_2 & 0 \\ x_4 y_4 & 0 & 0 \end{pmatrix}.$$
Both maps are linear since each entry is a coordinate form or zero. The linear map $R : M^3_3(\mathbb{C}) \to \mathbb{C}^4$ given by $R(B) = (B_{11}, B_{22}, B_{13}, B_{31})$ satisfies $R(P(x)Q(y)) = \mu_4(x, y)$.

**0.4 Problem (How small can the matrices be?).** For every positive integer $r$ the diagonal factorisation gives an example with $d = r$. By well-ordering we may therefore define $s(r)$ as the least positive integer $d$ for which there exist linear maps
$$P, Q : \mathbb{C}^r \longrightarrow M^d_d(\mathbb{C}), \qquad R : M^d_d(\mathbb{C}) \longrightarrow \mathbb{C}^r$$
such that $R(P(x)Q(y)) = \mu_r(x, y)$ for all $x, y \in \mathbb{C}^r$. How fast does $s(r)$ grow?

**0.5 Problem (Fixing the matrix dimensions).** Instead of minimising $d$ for fixed $r$, fix $d$ and maximise $r$. Allow rectangular matrices and fix positive integers $l, m, n$. Let $\mathrm{mult}$ denote the bilinear map $(X, Y) \mapsto XY$ in the bottom row below. Call a positive integer $r$ admissible for $(l, m, n)$ if there exist linear maps
$$P : \mathbb{C}^r \longrightarrow M^m_n(\mathbb{C}), \qquad Q : \mathbb{C}^r \longrightarrow M^n_l(\mathbb{C}), \qquad R : M^m_l(\mathbb{C}) \longrightarrow \mathbb{C}^r$$
making the diagram
$$\begin{array}{ccc} \mathbb{C}^r \times \mathbb{C}^r & \xrightarrow{\ \mu_r\ } & \mathbb{C}^r \\ {\scriptstyle P \times Q}\Big\downarrow & & \Big\downarrow{\scriptstyle R} \\ M^m_n(\mathbb{C}) \times M^n_l(\mathbb{C}) & \xrightarrow[\ \mathrm{mult}\ ]{} & M^m_l(\mathbb{C}) \end{array}$$
commute. The product map $P \times Q$ sends $(x, y)$ to $(P(x), Q(y))$. The required factorisation is
$$\mu_r = R \circ \mathrm{mult} \circ (P \times Q).$$
Equivalently, the same three linear maps must satisfy
$$R\bigl(P(x)Q(y)\bigr) = \mu_r(x, y)$$
for every $x, y \in \mathbb{C}^r$. What is the largest admissible $r$?

**0.6 Proposition.** For all positive integers $l, m, n$, the set of admissible integers contains every integer from $1$ to $\min(l, m, n)$. Every admissible $r$ satisfies $r \le \min(mn, nl, lm)$. In particular, the set has a largest element.

*Proof.* Let $1 \le r \le \min(l, m, n)$. Insert $\Delta_r(x)$ and $\Delta_r(y)$ into the upper left corners of zero matrices of sizes $m \times n$ and $n \times l$, respectively. These inclusions define linear maps $P, Q$. The upper left $r \times r$ block of $P(x)Q(y)$ is $\Delta_r(x)\Delta_r(y)$. Thus $R(B) = (B_{11}, \dots, B_{rr})$ gives the required factorisation.

Now suppose $r$ is admissible for $(l, m, n)$ and choose $P, Q, R$ witnessing admissibility. Put $\mathbf{1} = (1, \dots, 1) \in \mathbb{C}^r$. Taking $y = \mathbf{1}$ gives $R(P(x)Q(\mathbf{1})) = x$ for every $x$. Equal values of $P$ therefore give equal inputs, and every $x$ belongs to the image of $R$. Thus $P$ is injective and $R$ is surjective. An analogous argument shows that $Q$ is injective.

Since $P$ and $Q$ are injective, their images have the same dimension as their common domain $\mathbb{C}^r$. Hence
$$r = \dim \operatorname{im} P \le \dim M^m_n(\mathbb{C}) = mn,$$
$$r = \dim \operatorname{im} Q \le \dim M^n_l(\mathbb{C}) = nl.$$
Since $R$ is surjective, its image is $\mathbb{C}^r$. Its rank cannot exceed the dimension of its domain, so
$$r = \dim \operatorname{im} R \le \dim M^m_l(\mathbb{C}) = ml.$$
Thus $r \le \min(mn, nl, lm)$. $\square$

**0.7 Proposition.** For each positive integer $d$, let $r_d$ be the largest integer admissible for $(d, d, d)$. If $d > 1$, then $r_d < d^2$.

*Proof.* Suppose $d > 1$ and $r = r_d = d^2$. By admissibility there exist maps $P, Q, R$ as in Problem 0.5. By the proof of Proposition 0.6, $P, Q$ are injective and $R$ is surjective. Their domains and codomains all have dimension $d^2$, so each map is an isomorphism. Put $e_1 = (1, 0, \dots, 0) \in \mathbb{C}^r$. For $A \in M^d_d(\mathbb{C})$ define
$$L_A : M^d_d(\mathbb{C}) \longrightarrow M^d_d(\mathbb{C}), \qquad B \longmapsto AB.$$
The map $y \mapsto \mu_r(e_1, y) = y_1 e_1$ has rank one. It equals $R \circ L_{P(e_1)} \circ Q$, so $L_{P(e_1)}$ has rank one.

On the other hand, $\operatorname{im} L_A$ consists precisely of the matrices whose columns belong to $\operatorname{im} A$. Indeed, each column of $AB$ is the image under $A$ of the corresponding column of $B$. Conversely, choosing a preimage of each column constructs $B$. The $d$ columns can be chosen independently in $\operatorname{im} A$. Thus $\operatorname{rank} L_A = d \operatorname{rank} A$, which cannot equal one for $d > 1$. $\square$

**0.8 Remark.** For $d \ge 1$ write $r_d$ for the largest integer admissible for $(d, d, d)$. Example 0.3 gives $s(4) \le 3$. Since $r_1 = 1$ and $r_2 < 4$, we have $s(4) = 3$. In general,
$$s(r) = \min\{ d \in \mathbb{Z} : d \ge 1,\ r \le r_d \}.$$
Indeed, a factorisation for $r_d$ coordinates gives one for any $r \le r_d$ by appending zeros to both inputs and projecting the output onto its first $r$ coordinates. The converse follows from maximality of $r_d$.

Since $r \le r_{s(r)} \le s(r)^2$ and the diagonal construction has size $r$, we obtain $\sqrt{r} \le s(r) \le r$. In §7 we shall prove that $\log s(r) / \log r \to 1/2$ as $r \to \infty$. Throughout, $\log$ denotes the logarithm to base two.

**0.9 Remark.** Fix positive integers $l, m, n, r$. Let $P, Q, R$ be linear maps with the domains and codomains specified in Problem 0.5. Define the bilinear map
$$B : \mathbb{C}^r \times \mathbb{C}^r \longrightarrow M^m_l(\mathbb{C}), \qquad B(x, y) = P(x)Q(y).$$
The equation in that problem is $R \circ B = \mu_r$. We can specify $P$ and $Q$ by giving their values on the standard basis. Each such value is a matrix. Can we also specify $R$ by a family of matrices?

For $1 \le w \le r$, the map $R_w : T \mapsto R(T)_w$ is a linear functional on $M^m_l(\mathbb{C})$. For $T \in M^m_l(\mathbb{C})$ and $Z \in M^l_m(\mathbb{C})$ we have
$$\operatorname{tr}(TZ) = \sum_{j=1}^m \sum_{i=1}^l T_{ji} Z_{ij}.$$
Thus there is a unique $Z_w \in M^l_m(\mathbb{C})$ such that $R_w(T) = \operatorname{tr}(T Z_w)$ for every $T$. Indeed, evaluation on the matrix unit $E_{ji}$ forces $(Z_w)_{ij} = R_w(E_{ji})$. These entries suffice since the matrix units form a basis.

**0.10 Proposition (The trace equation).** For the rest of the book write $[d] = \{1, \dots, d\}$ for each positive integer $d$. For positive integers $l, m, n, r$, the integer $r$ is admissible for $(l, m, n)$ if and only if there are families
$$X_u \in M^m_n(\mathbb{C}), \qquad Y_v \in M^n_l(\mathbb{C}), \qquad Z_w \in M^l_m(\mathbb{C}) \qquad (u, v, w \in [r])$$
such that for all $u, v, w \in [r]$,
$$\operatorname{tr}(X_u Y_v Z_w) = \delta_{uvw} := \begin{cases} 1 & u = v = w, \\ 0 & \text{otherwise}. \end{cases}$$

*Proof.* Let $(e_u)_{u \in [r]}$ be the standard basis of $\mathbb{C}^r$. Given $P, Q, R$ as in Remark 0.9, put
$$X_u = P(e_u), \qquad Y_v = Q(e_v) \qquad (u, v \in [r])$$
and let $Z_w$ represent $R_w$ as in that remark. For each $u, v \in [r]$ the value of $B$ at $(e_u, e_v)$ is the single matrix
$$B(e_u, e_v) = P(e_u)Q(e_v) = X_u Y_v.$$
Substituting $T = B(e_u, e_v)$ in the formula for $R_w$ gives
$$(R \circ B)(e_u, e_v)_w = \operatorname{tr}\bigl(B(e_u, e_v) Z_w\bigr) = \operatorname{tr}\bigl((X_u Y_v) Z_w\bigr).$$
Since $\mu_r(e_u, e_v)_w = \delta_{uvw}$, the identity $R \circ B = \mu_r$ implies the trace equation.

Conversely, given families satisfying the trace equation, define
$$P(x) = \sum_{u=1}^r x_u X_u, \qquad Q(y) = \sum_{v=1}^r y_v Y_v, \qquad R(T) = \bigl(\operatorname{tr}(T Z_w)\bigr)_{w \in [r]}.$$
These maps are linear. With $B(x, y) = P(x)Q(y)$, the same calculation gives $(R \circ B)(e_u, e_v) = \mu_r(e_u, e_v)$ for every pair of basis vectors. Both maps are bilinear, so they agree on $\mathbb{C}^r \times \mathbb{C}^r$. $\square$

**0.11 Remark (Coordinate functions).** Fix positive integers $l, m, n, r$. Given three families $X, Y, Z$ of the sizes in Proposition 0.10, define $P, Q, R$ by the formulas in its converse proof. We do not assume the trace equation. Fix $w \in [r]$. For $x, y \in \mathbb{C}^r$, substituting the expansions of $P(x)$ and $Q(y)$ gives
$$R(P(x)Q(y))_w = \operatorname{tr}\bigl(P(x)Q(y) Z_w\bigr) = \sum_{u=1}^r \sum_{v=1}^r x_u y_v \operatorname{tr}(X_u Y_v Z_w).$$
What is the coefficient of $x_u y_v$ in terms of the matrix entries? Fix $u, v \in [r]$. For $j \in [m]$, the $(j, j)$ entry of $X_u Y_v Z_w$ is
$$\sum_{i=1}^l (X_u Y_v)_{ji} (Z_w)_{ij}.$$
Expanding the first factor in each summand and summing over $j$ gives the desired coefficient,
$$\operatorname{tr}(X_u Y_v Z_w) = \sum_{j=1}^m \sum_{i=1}^l \sum_{k=1}^n (X_u)_{jk} (Y_v)_{ki} (Z_w)_{ij}.$$
For a factorisation of $\mu_r$, the coordinate function above must equal $x_w y_w$. Hence the coefficient must be one for $u = v = w$ and zero otherwise.

**0.12 Remark.** Return to Example 0.3. Of the nine entries of $P(x)Q(y)$ we retained only four. Could we obtain a fifth coordinatewise product simply by putting $x_5$ and $y_5$ in two of the vacant positions?

Define $P', Q' : \mathbb{C}^5 \to M^3_3(\mathbb{C})$ by the formulas
$$P'(x) = \begin{pmatrix} x_1 & x_3 & x_5 \\ x_2 & 0 & 0 \\ 0 & 0 & x_4 \end{pmatrix}, \qquad Q'(y) = \begin{pmatrix} y_1 & y_2 & 0 \\ 0 & 0 & y_3 \\ y_4 & y_5 & 0 \end{pmatrix}.$$
For $x, y \in \mathbb{C}^5$ the term $x_5 y_5$ occurs in position $(1, 2)$, which we previously ignored. But the first row of $P'(x)$ gives
$$(P'(x)Q'(y))_{12} = x_1 y_2 + x_5 y_5, \qquad (P'(x)Q'(y))_{11} = x_1 y_1 + x_5 y_4.$$
Could a different linear map recover $x_5 y_5$ from the product? The pairs $(e_1, e_2)$ and $(e_5, e_5)$ both give the matrix unit $E_{12}$, whereas their coordinatewise products are $0$ and $e_5$. Thus no map of the product matrix alone can recover the fifth coordinate.

**0.13 Remark.** In Example 0.3 both mixed terms occurred in entries we ignored. How many products can we obtain this way, placing each input coordinate once and reading each output coordinate from a single entry?

Fix positive integers $d, r$. Let $x, y \in \mathbb{C}^r$. For $u \in [r]$ and $i, j, k \in [d]$, placing $x_u$ in position $(j, k)$ of the first $d \times d$ matrix and $y_u$ in position $(k, i)$ of the second produces $x_u y_u$ in position $(j, i)$ of the product. Thus a single triple $(i, j, k)$ specifies all three positions. The problem is to choose many such triples without introducing mixed terms in any of the selected output positions. In §7 we shall see that this construction alone attains the exponent $1/2$ in Problem 0.4.

**0.14 Example (Two errors).** In Problem 0.5 we required equality at every pair of inputs. What happens if we relax equality? Even for a $2 \times 2$ matrix two familiar ways of approximating an identity can interact unexpectedly.

A matrix sufficiently close to $I_2$ has nonzero determinant by continuity. An integer matrix congruent to $I_2$ modulo two also has nonzero determinant, since its determinant is odd. Can we still conclude that a matrix has rank two if its difference from $I_2$ is a sum of a small matrix and a highly divisible one?

For a positive integer $q$ put $M = 2^q$ and consider
$$I_2 = \begin{pmatrix} 1 & M^{-1} \\ M & 1 \end{pmatrix} + \begin{pmatrix} 0 & 0 \\ -M & 0 \end{pmatrix} + \begin{pmatrix} 0 & -M^{-1} \\ 0 & 0 \end{pmatrix}.$$
The second row of the first matrix is $M$ times its first row, so this matrix has rank one. Every entry of the second matrix is divisible by $M$, and the third matrix tends to zero as $q \to \infty$. But the entry $M^{-1}$ has denominator $M$. Is this growth of the denominator forced? We return to this question in §8.

**0.15 Remark.** For now we retain exact equality. In Remark 0.11 each coefficient $\operatorname{tr}(X_u Y_v Z_w)$ depends linearly on each of the three matrices when the other two are fixed. Can we take advantage of this separate linearity to treat all the coefficients at once? In §1 we assign a vector space to each index position and construct their tensor product. We return to this question in Definition 1.37 and Proposition 1.39.

**0.16 Remark (Conventions and dependencies).** We assume undergraduate algebra, analysis, elementary probability and Euclidean geometry. All vector spaces assigned to index positions are finite dimensional. We write $\ln$ for the natural logarithm and put $\log 0 = -\infty$. In entropy sums we set $0 \log 0 = 0$. For $g_n > 0$, the assertions $f_n = o(g_n)$ and $f_n = O(g_n)$ mean respectively that $f_n / g_n$ tends to zero and that it is bounded.

Bracketed references identify the sources of external hypotheses. A deduction which invokes one of these hypotheses is conditional on it.
