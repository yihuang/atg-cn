# Exercises

Exercise $i.j$ follows the conventions of §$i$. Unless a field is specified, tensor constructions may be carried out over an arbitrary field. In the geometric problems assume Hypothesis 6.3 and fix a compatible family $H$. The two-error estimates for planar measurements use Hypothesis 9.7. Exercises on local gaps use Hypothesis 13.14. In the complete volume each bold number links to its solution, and the solution number links back.

## Restriction and dimension

**0.1** Let $q \ge 1$ be an integer. Let $Z$ be a $2 \times 2$ matrix of rank one with entries in $\mathbf{Z}[1/2] = \{a/2^j : a \in \mathbf{Z},\ j \ge 0\}$. Suppose $Z_{11} = Z_{22} = 1$ and $Z_{21} \in 2^q\mathbf{Z}$. Find the least possible positive denominator of $Z_{12}$ in lowest terms.

**0.2** Suppose $x, y, z, s \ge 0$ satisfy $y + z \ge s$, $z + x \ge s$ and $x + y \ge s$, as do the logarithms of $l, m, n, r$ in Proposition 0.6. For positive side lengths $a, b, c$ of a possibly degenerate triangle, prove $ax + by + cz \ge (a + b + c)s/2$. Determine all equality cases.

**0.3** Let $A, B$ be the endpoints of the hypotenuse of a right triangle with legs of lengths three and four. Count the half-perimeter of the segment $AB$ as its length. How much does the half-perimeter increase on adjoining the third vertex? What if we adjoin the midpoint of $AB$ instead?

**0.4** Do there exist $a, b \in \mathbf{Z}$ and an even integer $m$ such that $|a + b\sqrt2 - 1| < 1/4$ and $|a - b\sqrt2 - m| < 1/4$? What if $m$ must be odd?

**1.1** On $S = \{A, B, C\}$ apply to the last factor of $D_S(4)$ the linear form with coordinate row $(1, 0, -1, 2)$. For each of $k = \mathbf{Q}$ and $k = \mathbf{F}_2$, find the largest $r$ for which the resulting two-site tensor admits $D_{AB}(r)$ as a restriction.

**1.2** Let $S$ be a nonempty finite set and $\emptyset \neq I \subseteq S$. Construct local isomorphisms taking $D_I(3)D_I(5)$ to $D_I(15)$. Now take $S = \{A, B, C\}$. Can $D_{AB}(3)D_{BC}(5)$ yield $D_{ABC}(15)$ by restriction?

**1.3** For which dimensions of a finite-dimensional $\mathbf{F}_2$-space $U$ is the map $U \to U \otimes U$, $v \mapsto v \otimes v$, linear?

**1.4** Let $V$ be a format over $k$ on $S$ and let $T \in V^{\otimes}$. Show that the rank of $T$ equals the least size of a diagonal $D_S(r)$ for which $T \preceq D_S(r)$, including the zero case.

**1.5** On $S = \{A, B, C\}$ contract the middle factor of $D_{AB}(3)D_{BC}(3)$ by a linear form so that the matrix on $AC$ has entries $\mathbf{1}_{i \neq j}$ for $i, j \in [3]$. Is the original product a restriction of $D_{ABC}(3)$?

**1.6** Let $V, W$ be formats on $S$ with all local dimensions positive. For $J_{V,W}, L_{V,W}$ of Definition 1.24, describe $\ker L_{V,W}$ in the basis of Proposition 1.28. Compute its dimension and determine when $J_{V,W}$ is surjective. What changes if zero local dimensions are permitted?

## Measurements and placement

**2.1** Let $S = \{A, B, C, D\}$. Are there positive integers $m, n$ with $D_{AC}(2) \preceq D_{AB}(m)D_{CD}(n)$?

**2.2** For $S = \{A, B, C\}$ and positive integers $d, x, y, z$, compute the three singleton cut ranks of $Y = D_{AB}(x)D_{BC}(y)D_{CA}(z)$. If $D_{ABC}(d) \preceq Y$, deduce a lower bound on $xyz$ in terms of $d$.

**2.3** Fix a positive integer $d$. Label the vertices of a square $A, B, C, D$ in cyclic order. For each edge $e$ choose a positive integer $d_e$. If $D_{ABCD}(d) \preceq \prod_e D_e(d_e)$, prove $\sum_e \log d_e \ge 2\log d$.

**2.4** For a complex network in its defining bases, suppose a cut has two labels confined to the first side of sizes $3, 4$, one confined to the second of size $7$, and two crossing labels of sizes $2, 5$. Find the number of blocks in Remark 2.9, the cut rank and the sum of squared moduli of the entries.

**2.5** Construct a product of wires of size two on $A, B, C$ with the same singleton cut ranks as $D_{ABC}(4)$. Compare the two network weights of §4 on a unit equilateral triangle.

**3.1** Let $(e_0, e_1)$ be the standard basis of $\mathbf{Q}^2$. Determine the tensor rank over $\mathbf{Q}$ of $\sum_{i,j=0}^1 e_i \otimes e_j \otimes e_{i+j \bmod 2}$.

**3.2** Let $p : \mathbf{Q}^3 \to \mathbf{Q}^2$ be the linear map sending $e_0, e_1$ to the corresponding basis vectors and $e_2$ to zero. Find the rank of $(1 \otimes 1 \otimes p)A_{2,2}$.

**3.3** Let $X$ be a nonempty finite set, $m \ge 1$ and $f : X \to [m]$ a surjection. Construct $\sum_{x \in X} e_x \otimes e_{f(x)} \otimes e_{f(x)}$ as a restriction of $D_{AB}(|X|)D_{BC}(m)$. Show that even increasing the first size cannot permit a smaller second size.

**3.4** For $d \ge 1$ determine the tensor rank over $\mathbf{Q}$ of $\sum_{i,j,k=0}^{d-1} e_i \otimes e_j \otimes e_k \otimes e_{i+j+k}$ in $(\mathbf{Q}^d)^{\otimes3} \otimes \mathbf{Q}^{3d-2}$.

**4.1** To an equilateral triangle of side two adjoin its centre, or the reflection of a vertex across the opposite side. Find both widths.

**4.2** Place $A, B, C$ at the vertices of a triangle with $|AB| = 3$, $|BC| = 4$ and $|CA| = 5$. Compute $w(D_{ABC}(8)D_{AB}(4))$. Repeat after dilating the placement by two.

**4.3** For integers $k, d \ge 1$ place site $j$ at $(j, 0)$ for $0 \le j \le k$. Compute $J(\bigoplus_{j=1}^k D_{\{j-1,j\}}(d))$.

**4.4** For integer $d \ge 2$, bound above and below the least weight of a product of wires on the four vertices of a unit square admitting the full size-$d$ diagonal as a restriction. Justify the existence of the minimum.

**4.5** Find two networks on a segment with a third interior site, of equal weight but unequal singleton rank there.

**5.1** Prove uniqueness of the spectral point on two sites, allowing rectangular matrices.

**5.2** Fix a $k$-format $V$ on $S$, $|S| \ge 2$, and $T \in V^{\otimes}$. For an integer $m \ge 1$ construct local isomorphisms taking $D_S(m)T$ to $\bigoplus_{i=1}^m T$. Deduce transitivity of $\lesssim$.

**5.3** Let $V$ be a complex format on two sites, $X, Y \in V^{\otimes}$ and $H = 3\log\operatorname{rank}$. If $H(X) = 6$ and $H(Y) = 9$, determine $H(X \oplus Y)$. Give two examples satisfying these hypotheses with distinct values of $H(X + Y)$. The common format of $X$ and $Y$ may be chosen separately for each example.

**5.4** Over $\mathbf{Q}$ exhibit local isomorphisms taking the tensor of Exercise 3.2 to $W = 100 + 010 + 001$. Compute the supremum of all spectral values of $W$ and compare it with $\operatorname{rank} W$.

**5.5** Let $a, b$ be linearly independent vectors in a finite-dimensional complex vector space $U$. Construct a polynomial $F(t)$ in $U^{\otimes4}$ such that $\operatorname{rank} F(t) \le 3$ for all $t \in \mathbf{C}$ and its first nonzero coefficient is the sum of the six simple tensors with two copies each of $a$ and $b$.

**6.1** Let $A, B, C$ be as in Exercise 0.3, with $C$ the right angle. Compare $H(D_{ABC}(2)) - H(D_{AB}(2))$ with $\min(|AC|, |BC|)$. Is the copying bound attained?

**6.2** Show sharpness of the transport estimate for a factor of dimension $16$ displaced by $1/10$.

**6.3** Determine all probability vectors maximising the right side of Theorem 6.14 for both zero and positive width of $A$.

**6.4** Let $P$ be the planar supremum defined in §9. For a nonzero complex tensor $T$ and a network $Y$ on the same finite planar set, show $P(TY) = P(T) + w(Y)$. Where does the network hypothesis enter?

**6.5** Place $A, B, C$ at the vertices of a unit equilateral triangle. With standard bases $(e_j)_{j=1}^8$ and $(f_0, f_1)$, evaluate $H(\sum_{j=1}^8 e_j \otimes e_j \otimes f_{j \bmod 2})$.

**7.1** For side lengths $x, y, z$ of a triangle of half-perimeter one minimize $\max(ax, y, z)$ for $a \ge 1$.

**7.2** For $a \ge 1$ minimize $\max(ax, ay, z)$ over the normalized triangles of Exercise 7.1. For which $a$ is a minimizing triangle degenerate?

**7.3** On the domain of Exercise 7.1 maximize $1 + x - \max(2x, y, z)$. For $d > 1$, interpret the extra $x$ as the weight of $D_{BC}(d)$ in units of $\log d$, with $x = |BC|$.

**7.4** For $A = (-1, 0)$ and $B = (1, 0)$ find the maximum of $\Delta(\{A, B, C\}) - \max(|AC|, |BC|)$ over $C = (x, y)$ satisfying $x^2 + y^2 = 1$, $y > 0$.

## Arithmetic estimates

**8.1** Show that an integral square matrix congruent to the identity modulo two is nonsingular.

**8.2** For a decomposition $I_{100} = Z + G + L$ of Definition 8.6 with $b = 1$, $q = 9$ and $\varepsilon = 1/10$, what integer lower bounds on $\operatorname{rank}(I_{100} - L)$ and $\operatorname{rank} Z$ follow from the proof of Theorem 8.8?

**8.3** Fix $r \ge 2$. In the rank-one example of §8 with $Z_{ij} = 2^{q(i-j)}$, put $b = (r - 1)q$ and $\varepsilon = (2^{2q} - 1)^{-1/2}$. Compute the limit of the lower bound in Theorem 8.8 as $q \to \infty$.

**8.4** In a block diagonal matrix with one hundred copies of $I_r$, $r \ge 1$, replace one block by zero. Compare the relative Frobenius errors on the whole matrix and on that block.

**8.5** Let $q \ge 1$ be integral and put $M = 2^q$. A rational $4 \times 4$ matrix $Z$ of rank one has diagonal entries one and $(Z_{21}, Z_{32}, Z_{43}) = (M, M^3, M^2)$. Determine $Z$ and the least $b \ge 0$ for which $2^b Z$ is integral, with $b$ an integer.

**9.1** Fix an integer $n \ge 1$. On a unit equilateral triangle express $D_{ABC}(2^n)$ as a sum of at most $2^{n/10}$ restrictions of networks. Give a lower bound on $c_n/n$, where $c_n$ is the largest weight among these networks.

**9.2** In Corollary 9.9 take $q_n = n^2$, $b_n = n$, $\varepsilon_n = 1/n$ and $n^3$ summands. Bound $nw(Y) - c_n$.

**9.3** Let $Y$ be a nonzero integral tensor, $\eta > 0$, and $q, n$ positive integers. Compute the relative Frobenius error of $((1 + \eta)Y)^{\otimes n}$ as an approximation to $Y^{\otimes n}$. For integral $Z \equiv Y \pmod{2^q}$, prove $Z^{\otimes n} \equiv Y^{\otimes n} \pmod{2^q}$.

**9.4** In Definition 8.6 take scalar $Y = 1$, $Z = 65 + 1/8$, $b = 3$ and $q = 5$. Find $\min_{G \in 32\mathbf{Z}}|Y - Z - G|$.

**9.5** In Exercise 9.1 suppose instead that the sum of restrictions is $Z$ in a two-error decomposition of the diagonal. For which fixed $t = \alpha + \beta < 1$ does combining Proposition 9.3 with Theorem 9.8 rule out $c_n \le n$ for all sufficiently large $n$?

**10.1** In the first tail estimate of §10 use $a^{j-\ell n}$ with $a > 1$ in place of $2^{j-\ell n}$. Find a sufficient condition for relative exponential decay.

**10.2** For $b = 2$, $q = 6$ in the second tail estimate of §10, for which proportions $j/n$ of factors $G$ does the estimate give a positive divisibility exponent?

**10.3** Average the Gram matrix of $\begin{pmatrix}2&1\\0&1\end{pmatrix}$ under signed column permutations.

**10.4** Modulo five impose $z = -u - v$, $s = -z - w$. Count solutions and recover $(z, s)$ for $(u, v, w) = (1, 3, 4)$. Exhibit three coordinates other than the triple $(u, v, w)$ whose values determine the remaining two.

**10.5** For each integer $k \ge 1$ construct a decomposition $1 = Z_k + G_k + L$ as in Definition 8.6 with $q = 4$, $b = 10$, $\varepsilon = 2^{-10}$ and fixed $L \neq 0$ such that $|Z_k| + |G_k| \to \infty$.

**11.1** For integers $k \ge 1$ compute the field norm of $(1 + \sqrt2)^{2k}$ from $\mathbf{Q}(\sqrt2)$ to $\mathbf{Q}$ and the limits of the absolute values of its two conjugates as $k \to \infty$.

**11.2** In the quadratic theorem of §11 suppose $T_n^+ = Y_n$ and $T_n^- = V_n$ for every $n$. Show $V_n \equiv -Y_n \pmod 2$ and give a lower bound on $P(V_n)$ for each $n$.

**11.3** For an integer $h \ge 0$ and an integral polynomial of degree $D \ge 1$ with coefficient absolute sum $B$, give the error and denominator bounds on rounding a real argument to mesh $2^{-h}$ in $[-R, R]$, $R \ge 1$.

**11.4** For integers $n \ge 1$ prove $\sum_{0 \le j \le \rho n}\binom nj \le 2^{n h(\rho, 1-\rho)}$ for $0 < \rho < 1/2$. Estimate the entropy at $\rho = 2g^2$ as $g \downarrow 0$.

**11.5** Let $A, B, C$ be integral arrays of the same shape and $q \ge 1$ an integer. Sum $A + xB + x^2C$ over the three complex cube roots of two. When is every entry of this trace divisible by $2^q$?

**12.1** Evaluate the slice rank estimate for $d = 2^{40}$ and $t = 1/18$ or $1/8$.

**12.2** For each positive integer $d$ let $D_{ABC}(d) = Z + G + L$ satisfy Definition 8.6. Suppose $Z$ is a sum of $r$ slices with singleton at $A$. If $\varepsilon \to 0$ and $b/q \to 0$ as $d \to \infty$, show $r \ge (1 - o(1))d$. Why can a single slice with singleton elsewhere invalidate the rank argument?

**12.3** For each $d \ge 2$ let $A, B, 2V$ be integral $d \times d \times d$ arrays. Set $T^{\pm} = A \pm \sqrt3 B$ and suppose $\|T^+ - D_{ABC}(d)\|_F + \|T^- - V\|_F = o(\sqrt d)$. Give a sufficient divisibility condition on $A$ for $\liminf_{d \to \infty}\log\operatorname{sr}(V)/\log d \ge 1/2$.

**12.4** For $d \ge 2$ construct a decomposition $D_{ABC}(d) = Z_d + G_d + L_d$ of Definition 8.6 with $Z_d$ simple, $\varepsilon_d \to 0$ and $q_d \to \infty$. No restriction is placed on the growth of $b_d$.

**13.1** List the nonzero terms of the rational product formula for $-45/28$.

**13.2** Over $\mathbf{Q}$ compute the height of $(6/7, 9/7, 12/7)$ both directly and by scaling to a primitive integer vector.

**13.3** For $\operatorname{diag}(1, 4)$ use local values $\log(1 + |4|_v)$ at finite places and $\frac32\log(1 + 4^{2/3})$ at infinity, with $H = 1$, $\lambda = 1$. Check the comparison and gap bounds over $\mathbf{Q}(i)$.

**13.4** For nonzero tensors $T_1, \dots, T_m$ in Hypothesis 13.14, define the weight of a set of places $E$ by $\sum_{v \in E} n_v$. Bound the weight of $\{v : \max_i \mathbf{E}g_v(T_i) > a\}$ for $a > 0$.

**13.5** Given distinct primes $p_1, \dots, p_m$, find nonzero integers $a, b$ with $\sum_{v \in P}\min(\log|a|_v, \log|b|_v) = -\sum_{i=1}^m \log p_i$.

## Applications

**14.1** Prove $h^2/3 \le g((1, h)) \le h^2/2$ for endpoints $(0, 0)$, $(2, 0)$ and $0 < h \le 1$.

**14.2** In Example 14.20 take $d_0 = 16$, $|AB| = 1$, and place each $C_j$ at the same third vertex of a unit equilateral triangle. Compute $H$ before and after deleting $k$ of the factors $f_{y_j}$ by the form taking both basis vectors to one, $0 \le k \le n$.

**14.3** As $U \to \infty$, for which real $a$ does $\lfloor U^a\rfloor U^{-7}$ eventually exceed $12U^3$?

**14.4** Let $z \in \mathbf{C}^s$ have algebraically independent entries over $\mathbf{Q}$ and $A \in M^r_s(\mathbf{Q})$. Characterise the polynomials $P \in \mathbf{Q}[X_1, \dots, X_r]$ with $P(Az) = 0$.

**14.5** On $S = \{A, B, C\}$ let $T = \sum_{i,j \in \{0,1\}} e_{(i,j)} \otimes e_{(i,j)} \otimes e_{(i+j) \bmod 2}$. Exhibit local isomorphisms taking a product of two binary diagonals to $T$.

**15.1** For $3 + 125 = 128$ find the largest $\eta$ in the radical inequality of §15.

**15.2** Let $E = \{1, 8, 9\}$. Compute both quantities below and explain why they differ:
$$\sum_{v \in P}\min_{a \in E}\log|a|_v, \qquad \min_{a \in E}\sum_{v \in P}\log|a|_v.$$

**15.3** Let $T$ be the image of $D_{ABC}(m)$ in Proposition 15.7 under the linear form $e_i \mapsto 1$ at $A$ and identities elsewhere. Compute $H(T) - H(D_{BC}(m))$.

**15.4** For $B > 0$ choose positive integers $m, N$ such that $Bm/N + 5 < \frac12\log m - 1$.

**15.5** For $m \ge 2$ replace the position $k$ of Proposition 15.7 by a two-element subset of $[m]$, placing $c$ at both chosen positions and $u$ elsewhere. Replace the first factor by $\mathbf{C}^{\binom m2}$. Construct the corresponding restriction onto $D_{ABC}(\binom m2)$ after adjoining $D_{BC}(\binom m2)$.

**16.1** Fix a prime $q$ and integer $m \ge 1$. On $\Omega = \{0, \dots, q^m - 1\} \times \{0, \dots, q^2 - 1\}^2$ let $u, v, b$ be the coordinate projections. Put $y = u + q^m v$ and $c = (v - b) \bmod q^2$. Compute $I(y \mid (u, c))$.

**16.2** Let $q$ be prime. Take $(1, 0), (1, q)$ in $\mathbf{Z}^2$ and the standard basis vectors $e_0, e_q$ in $\mathbf{Z}^{q+1}$ indexed from zero. For each pair compute the dimension of its span over $\mathbf{Q}$ and that of its reduction over $\mathbf{F}_q$.

**16.3** For real $R$ and integers $1 \le k \le l$, if $kR \le \log\binom lk \le k\log(el/k)$, bound $k/l$.

**16.4** Find the slopes of $\max(3, 2+u, 3u)$ and repeat after subtracting $D > 0$ from the last term.

**16.5** Fix a prime $q$ and let $v, b$ be the coordinate projections on $\mathbf{F}_q^2$. Find $f, g : \mathbf{F}_q^2 \to \mathbf{F}_q$ such that $v$ takes every value on each nonempty fibre of either map but is constant on each fibre of $(f, g)$. Compute $I(v \mid f)$, $I(v \mid g)$ and $I(v \mid (f, g))$.

## Periods and polynomial relations

**17.1** For $z \in \mathbf{C}$ determine the integrals of $dw/w$ over all piecewise smooth paths from $1$ to $e^z$ avoiding zero.

**17.2** Determine the ideal of polynomials over $\mathbf{C}$ vanishing on all $(n, 2n)$ for $n \in \mathbf{Z}$.

**17.3** Let a five-dimensional filtered space have a basis adapted through level six with orders $0, 0, 1, 3, 6$ at that level. Compute $\dim F^j$ for $1 \le j \le 6$ and both $\mu_6(F)$ and $\mu_3(F)$.

**17.4** Deduce algebraic independence of $\ln 2, \ln 3$ from Schanuel's conjecture.

**17.5** Let $V$ be the complex space of polynomials in $X, Y$ of degree at most two in each variable. Find a finite $E \subset \mathbf{C}^2$ of least cardinality such that $P \mapsto (P(z))_{z \in E}$ is injective on $V$. Express the evaluation rows as simple tensors.
