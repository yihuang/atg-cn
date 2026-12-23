# 14 Logarithms and regulators

**14.1 Remark.** Suppose we wish to compare the ranks of two matrices obtained from the same algebraic units by taking real and $p$-adic logarithms. The matrices have entries in different fields. An embedding of the number field specifies the images of the units. It gives no rule sending their $p$-adic logarithms to their real log moduli. Before asking which relations they share, we construct the second logarithm and determine its kernel on units.

**14.2 Definition (Local units).** Fix a prime $p$ throughout this section. Let $F$ be a finite extension of $\mathbf{Q}_p$ with the extended absolute value of §13. Put
$$\mathcal{O}_F = \{u \in F : |u|_p \le 1\}, \qquad \mathfrak{m}_F = \{u \in F : |u|_p < 1\}.$$
The first set is the valuation ring. Its units are the elements of modulus one. The quotient $\mathcal{O}_F/\mathfrak{m}_F$ is the residue field.

**14.3 Remark.** For a finite extension $F/\mathbf{Q}_p$ the strong triangle inequality makes $\mathcal{O}_F$ a ring and $\mathfrak{m}_F$ an ideal. An element of $\mathcal{O}_F$ outside this ideal has inverse in $\mathcal{O}_F$, proving both assertions. We use the standard local field theorems that $F$ is complete, its residue field is finite and $\{-\log|u|_p/\log p : u \in F^{\times}\}$ is $(1/e)\mathbf{Z}$ for a positive integer $e$.

**14.4 Proposition (Extension of the logarithm).** For each finite extension $F$ of $\mathbf{Q}_p$ there is a unique homomorphism $\log_p : F^{\times} \to (F, +)$ with $\log_p p = 0$ and
$$\log_p(1 + x) = \sum_{j \ge 1} \frac{(-1)^{j-1}x^j}{j} \qquad (x \in \mathfrak{m}_F).$$
These homomorphisms agree under inclusions of finite extensions.

*Proof.* Write $L(x)$ for the series. Since $|1/j|_p \le j$, the terms tend to zero. The strong triangle inequality makes the partial sums Cauchy. As formal series over $\mathbf{Q}$ one has
$$L(X + Y + XY) = L(X) + L(Y).$$
Indeed differentiation in $X$ gives $(1 + Y)/(1 + X + Y + XY) = 1/(1 + X)$, and evaluation at $X = 0$ fixes the constant of integration. For $|x|_p, |y|_p \le r < 1$ every term from the expansion of the $j$th summand has modulus at most $j r^j$. Hence only finitely many terms exceed any positive threshold, justifying regrouping. Thus $1 + x \mapsto L(x)$ is a homomorphism on $1 + \mathfrak{m}_F$.

For a unit $u$, finiteness of the residue field gives an $m \ge 1$ with $u^m \in 1 + \mathfrak{m}_F$. Necessarily
$$\log_p u = m^{-1}L(u^m - 1).$$
Replacing $m$ by any multiple leaves the expression unchanged by the homomorphism law just proved. Common multiples give independence of the choice and additivity on products of units.

For $u \in F^{\times}$ choose integers $a > 0$, $b$ with $u^a p^{-b}$ a unit, possible by the value group description. Set $\log_p u = a^{-1}\log_p(u^a p^{-b})$. At fixed $a$ the exponent $b$ is forced by the absolute value. Passing to a common multiple of two exponents $a$ again proves independence and the homomorphism law. The formula sends $p$ to zero and is forced by that condition. Uniqueness proves compatibility under extension. $\square$

**14.5 Definition ($p$-adic logarithm).** On the algebraic closure $\overline{\mathbf{Q}_p}$ we call the resulting homomorphism on nonzero elements the $p$-adic logarithm. Each finite list of arguments is contained in a single finite extension, so Proposition 14.4 applies to it.

**14.6 Lemma.** For $u \in \overline{\mathbf{Q}_p}^{\times}$ with $|u|_p = 1$, one has $\log_p u = 0$ if and only if $u^a = 1$ for some positive integer $a$.

*Proof.* If $u^a = 1$ for an integer $a > 0$, then $a\log_p u = 0$, hence $\log_p u = 0$ in characteristic zero. Conversely suppose $|u|_p = 1$ and $\log_p u = 0$. In a finite extension containing $u$, choose $m \ge 1$ as in Proposition 14.4 and write $u^m = 1 + x$ with $|x|_p < 1$. Repeated $p$th powers tend to one, since the binomial expansion gives
$$|(1 + x)^p - 1|_p \le |x|_p\max(p - 1, |x|_p).$$
For $0 < |x|_p < 1/2$ every term after the first has strictly smaller modulus than $x$, by $j|x|_p^{j-1} < 1$ for $j \ge 2$. Thus for the series $L$ in Proposition 14.4 we have $|L(x)|_p = |x|_p$ on this punctured ball. Choose $j$ with $|u^{mp^j} - 1|_p < 1/2$. Since $\log_p(u^{mp^j}) = 0$, we must have $u^{mp^j} = 1$. $\square$

**14.7 Definition (A change of logarithm).** Fix an algebraic closure $\overline{\mathbf{Q}}$ of $\mathbf{Q}$ and, throughout this section, embeddings $\iota_\infty : \overline{\mathbf{Q}} \to \mathbf{C}$ and $\iota_p : \overline{\mathbf{Q}} \to \overline{\mathbf{Q}_p}$. We use these to interpret an algebraic number in either field. A finite family $x_1, \dots, x_s$ in an extension of a field $E$ is algebraically independent over $E$ if the evaluation homomorphism
$$E[X_1, \dots, X_s] \longrightarrow E(x_1, \dots, x_s)$$
is injective. Here evaluation is the unique $E$-algebra homomorphism taking $X_i$ to $x_i$, since this prescription determines each monomial and extends by linearity.

**14.8 Remark.** An algebraic unit is an algebraic integer whose inverse is an algebraic integer. At a finite place both have modulus at most one, hence exactly one. Suppose the determinant of a square matrix of $p$-adic logarithms of algebraic units vanishes. Its expansion gives a polynomial relation. Clear denominators in a rational linear relation among the entries. The product of the corresponding powers of the units has logarithm zero, so the lemma makes it a root of unity.

A determinant relation has no such immediate interpretation. Under what condition would the linear relations suffice?

**14.9 External hypothesis (Logarithms, LG, Thm. 1.1).** Let $a_1, \dots, a_s \in \overline{\mathbf{Q}}^{\times}$ and put $x_i = \log_p a_i$. Assume that whenever $x_1, \dots, x_s$ are linearly independent over $\mathbf{Q}$, they are algebraically independent over the image of $\mathbf{Q}$ in $\mathbf{Q}_p$.

**14.10 Lemma (Transport of relations).** Assume Hypothesis 14.9. Let $s \ge 1$, $a_1, \dots, a_s \in \overline{\mathbf{Q}}^{\times}$, and $x_i = \log_p(\iota_p(a_i))$. Let $E$ be a field of characteristic zero and $y \in E^s$. Suppose that for every $c \in \mathbf{Q}^s$,
$$\sum_{i=1}^s c_i x_i = 0 \ \Longrightarrow\ \sum_{i=1}^s c_i y_i = 0.$$
Then for every $P \in \mathbf{Q}[X_1, \dots, X_s]$, $P(x) = 0$ implies $P(y) = 0$.

*Proof.* If $x = 0$, every coordinate relation $x_i = 0$ holds for $y$, so $y = 0$. Otherwise select entries $z_1, \dots, z_t$ of $x$ forming a basis of the rational span of all entries. Write $x = Az$ with $A \in M^s_t(\mathbf{Q})$ and form $z'$ from the same positions in $y$. For each $i$, the equality $x_i - \sum_j A_{ij}z_j = 0$ is a rational linear relation among the entries of $x$. Hence $y = Az'$.

Write $G(Z) = P(AZ) \in \mathbf{Q}[Z_1, \dots, Z_t]$. Since $G(z) = P(x) = 0$, Hypothesis 14.9 implies $G = 0$ as a polynomial. Thus $P(y) = G(z') = 0$. $\square$

**14.11 Remark (The regulator matrix).** Let $K \subset \overline{\mathbf{Q}}$ be a number field. A global unit is $u \in \mathcal{O}_K$ with inverse in $\mathcal{O}_K$. The torsion subgroup of $\mathcal{O}_K^{\times}$ consists of the roots of unity in $K$. We use Dirichlet's unit theorem in the following form. If $r_1$ embeddings are real and the remaining embeddings form $r_2$ conjugate pairs, the quotient by torsion is free abelian of rank $r = r_1 + r_2 - 1$. For a basis represented by $u_1, \dots, u_r$, the columns $(\ln|\sigma(u_j)|)_\sigma$ have real rank $r$. In the usual weighted form one takes one row per nonreal pair and doubles it, which leaves the rank unchanged.

**14.12 Definition.** Let $K$ be a number field in $\overline{\mathbf{Q}}$ and let $u_1, \dots, u_r$ represent a basis of its units modulo torsion. With $\Sigma = \operatorname{Hom}_{\mathbf{Q}}(K, \overline{\mathbf{Q}})$ and the fixed embedding $\iota_p : \overline{\mathbf{Q}} \to \overline{\mathbf{Q}_p}$, the $p$-adic logarithm matrix is
$$L_p = \bigl(\log_p(\iota_p(\sigma(u_j)))\bigr)_{\sigma \in \Sigma,\ 1 \le j \le r}.$$
We suppress $\iota_p$ when the target field is clear.

**14.13 Remark.** For the matrix $L_p$ of a number field $K$, changing representatives multiplies the units by roots of unity, whose logarithms vanish. A change of basis in the free quotient replaces each unit by a product of integral powers of the original units. Thus the new matrix is $L_p A$ for some $A \in \operatorname{GL}_r(\mathbf{Z})$ and has the same rank.

**14.14 Theorem (Conditional Leopoldt assertion).** Let $K \subset \overline{\mathbf{Q}}$ be a number field with $r_1$ real embeddings and $r_2$ conjugate pairs of nonreal embeddings. Let $u_1, \dots, u_r$ generate $\mathcal{O}_K^{\times}$ modulo torsion freely, where $r = r_1 + r_2 - 1$. Under Hypothesis 14.9 the matrix $(\log_p\sigma(u_j))_{\sigma,j}$ over all embeddings into $\overline{\mathbf{Q}}$ has rank $r$ after the fixed $p$-adic embedding.

*Proof.* The case $r = 0$ is immediate. Suppose $r > 0$ and $\operatorname{rank} L_p < r$, so all $r \times r$ minors vanish. Replace each entry by $\ln|\sigma(u_j)|$ using the complex embedding. A rational linear relation among the original entries, after clearing denominators, gives a product of powers of conjugate units with zero logarithm. Its $p$-adic absolute value is one, so it is a root of unity. Taking ordinary log moduli proves the corresponding real relation. More explicitly, if $x_{\sigma j} = \log_p(\iota_p(\sigma(u_j)))$ and $y_{\sigma j} = \ln|\iota_\infty(\sigma(u_j))|$, then
$$\sum_{\sigma,j} c_{\sigma j}x_{\sigma j} = 0 \ \Longrightarrow\ \left|\iota_\infty\left(\prod_{\sigma,j}\sigma(u_j)^{c_{\sigma j}}\right)\right| = 1 \ \Longrightarrow\ \sum_{\sigma,j} c_{\sigma j}y_{\sigma j} = 0$$
for integral coefficients $c_{\sigma j}$. Each minor is a polynomial with integer coefficients in the entries. Applying Lemma 14.10 to the list of all entries in a fixed order shows that every $r \times r$ minor of the real matrix vanishes. By Dirichlet's unit theorem the real matrix has rank $r$, since retaining one row per conjugate pair and doubling those rows gives the usual logarithmic lattice of rank $r$. Thus the original matrix has full column rank. $\square$

**14.15 Remark (Local norms).** Fix a number field $K \subset \overline{\mathbf{Q}}$. The matrix $L_p$ has one row per embedding. What remains if we add together the rows inducing the same absolute value at $p$? For each $v \mid p$ we regard $K$ inside $K_v$ by the completion map. The determinant of multiplication by $u \in K^{\times}$ on $K_v$ is the product of the images of $u$ under the $[K_v:\mathbf{Q}_p]$ embeddings of $K_v$ into $\overline{\mathbf{Q}_p}$. This follows by the same diagonalization as for the field trace in §11. These images are algebraic over $\mathbf{Q}$ because $u$ is. Thus the logarithm hypothesis can also be applied to the local norms.

**14.16 Definition (Gross–Kuz'min rank assertion).** Let $K \subset \overline{\mathbf{Q}}$ be a number field. A $p$-unit in $K$ is an element of $K^{\times}$ of modulus one at all finite places away from $p$. For $v \mid p$ define $N_v : K_v^{\times} \to \mathbf{Q}_p^{\times}$ by $N_v(u) = \det_{\mathbf{Q}_p}(x \mapsto ux)$ on $K_v$. The Gross–Kuz'min rank assertion is that the columns $(\log_p N_v(u))_{v \mid p}$ for $p$-units span the hyperplane of coordinate sum zero over $\mathbf{Q}_p$.

**14.17 Remark.** Fix a number field $K$. We use two further results from algebraic number theory. In $\mathcal{O}_K$ nonzero ideals factor uniquely into prime ideals, and the ideal class group, the group of nonzero fractional ideals modulo principal fractional ideals, is finite. In particular a positive power of each prime ideal is principal. A finite place over $p$ corresponds to a prime ideal above $p$, and a nonzero algebraic integer has modulus less than one there exactly when that prime ideal divides its principal ideal.

**14.18 Theorem.** Assume Hypothesis 14.9. For every number field $K \subset \overline{\mathbf{Q}}$ the Gross–Kuz'min rank assertion holds at $p$.

*Proof.* Let $d = [K:\mathbf{Q}]$, $d_v = [K_v:\mathbf{Q}_p]$, and $g$ be the number of places above $p$. For a $p$-unit $u$, the local norm $N_v(u)$ is a product of $d_v$ conjugates, hence algebraic. The decomposition in §13 identifies the product of the local norms with $N_{K/\mathbf{Q}}u$. At every prime other than $p$ this rational number has absolute value one by the local norm formula. It is therefore a signed power of $p$.

Applying $\log_p$ to this equality gives $\sum_{v \mid p}\log_p N_v(u) = 0$, which is containment in the hyperplane.

Number the places above $p$ from $1$ to $g$ and label their prime ideals accordingly. By finiteness of the ideal class group, for each prime ideal $\mathfrak{p}_j$ over $p$ choose $u_j$ generating a positive power of $\mathfrak{p}_j$. Write $a_{vj} = N_v(u_j)$ and $b_{vj} = \operatorname{ord}_p a_{vj}$. The local norm formula gives $|a_{vj}|_p = |u_j|_v^{d_v}$. Since $(u_j)$ is a positive power of $\mathfrak{p}_j$, this is one for $v \neq j$ and less than one at $j$. Thus $b_{vj} = 0$ off the diagonal and $b_{jj} > 0$. The columns $(b_{vj})_v$ are independent, but their sums need not vanish. To put each in the required hyperplane, subtract its sum times a fixed vector of coordinate sum one. Averaging over the $d$ embeddings gives weight $d_v/d$ to place $v$. Thus define
$$y_{vj} = b_{vj} - \frac{d_v}{d}\sum_w b_{wj}.$$
We want to show that rank deficiency of the logarithm matrix would force the same deficiency in $y$. By Lemma 14.10 it suffices to check the linear relations. Clearing denominators reduces us to integral coefficients. For an integral relation among $\log_p a_{vj}$ with coefficients $c_{vj}$, the product $a = \prod a_{vj}^{c_{vj}}$ equals $p^b$ times a root of unity, with $b = \sum c_{vj}b_{vj}$. Identify these algebraic numbers with their preimages under $\iota_p$ and take the mean of $\log|\cdot|$ over the complex embeddings of a finite normal extension of $\mathbf{Q}$ containing all conjugates of $K$. For $a$ this gives $b\log p$. For $a_{vj}$ it gives $(d_v/d)\log|N_{K/\mathbf{Q}}u_j|$, since each of its $d_v$ factors occurs uniformly among the conjugates. The latter logarithm is $(\sum_w b_{wj})\log p$. Subtracting proves $\sum c_{vj}y_{vj} = 0$.

The columns of $y$ are nonzero scalar multiples of $e_j - (d_v/d)v$ when $g > 1$. After rescaling, pairwise differences give all $e_i - e_j$. Thus $y$ has rank $g - 1$. A nonzero minor of that size in $y$ must be nonzero at the same positions in the logarithm matrix, by the contrapositive of Lemma 14.10. For $g = 1$ containment already suffices. $\square$

**14.19 Remark (The tensor underlying the rank problem).** Both rank arguments assumed Hypothesis 14.9. What could a tensor calculation contribute to a proof of it? Consider a simpler question. Suppose the rows and columns of a diagonal matrix are indexed by binary words. Can we impose equality with a prescribed word by testing one letter at a time? How does the tensor change if we record each test separately?

**14.20 Example (Products of coordinate projections).** Fix an integer $n \ge 1$. Put $I = \{0, 1\}^n$, let $U = \mathbf{C}^I$ with basis $(e_y)_{y \in I}$, and write $(f_0, f_1)$ for the standard basis of $\mathbf{C}^2$. For $j \in [n]$ and $b \in \{0, 1\}$ define a linear map $Q_{j,b} : U \to U$ by $Q_{j,b}e_y = \mathbf{1}_{y_j = b}e_y$. For each $z \in I$ we have
$$\left(\prod_{j=1}^n Q_{j,z_j}\right)e_y = \left(\prod_{j=1}^n\mathbf{1}_{y_j = z_j}\right)e_y = \mathbf{1}_{y = z}e_y.$$
Thus the product is the projection onto the line $\mathbf{C}e_z$ along the other coordinate lines.

Take distinct sites $A, B, C_1, \dots, C_n$ and define $V_A = V_B = U$, $V_{C_j} = \mathbf{C}^2$. For each $z$ record the matrix entries of this projection as the coefficients with indices $(z_1, \dots, z_n)$ at $C_1, \dots, C_n$. This gives
$$T = \sum_{y \in I} e_y \otimes e_y \otimes \bigotimes_{j=1}^n f_{y_j} \sim \prod_{j=1}^n D_{\{A,B,C_j\}}(2).$$
Indeed at each of $A, B$ the basis isomorphism $\bigotimes_j f_{y_j} \mapsto e_y$ carries the product expansion to the displayed sum.

Choose a placement, allowing coincident positions. Fix a compatible family $H$ and an integer $d_0 \ge 1$. Denote the positions by the names of their sites. The increment formula in §7 gives
$$H(TD_{AB}(d_0)) = |AB|\log d_0 + \sum_{j=1}^n\bigl(|AB| + g(C_j)\bigr) = |AB|(\log d_0 + n) + \sum_{j=1}^n g(C_j).$$

**14.21 Remark.** Why might the same index occur at the two endpoints? Let $r, n \ge 1$ be integers and $B_j : W_{j-1} \to W_j$ linear maps of finite-dimensional complex spaces for $j \in [n]$. On $\mathbf{C}^r \otimes W_0$ one has
$$(I_r \otimes B_n) \cdots (I_r \otimes B_1) = I_r \otimes (B_n \cdots B_1).$$
Both sides send $e_i \otimes w$ to $e_i \otimes B_n \cdots B_1w$. Hence the coefficient between different endpoint indices is zero, regardless of the intermediate dimensions. To derive Hypothesis 14.9 by this method one would still have to construct the relevant factorisations from a hypothetical polynomial relation and bound their errors.
