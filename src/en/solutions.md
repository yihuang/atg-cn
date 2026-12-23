# Solutions

## Restriction and dimension

**0.1** Put $Z_{21} = 2^q k$ with $k \in \mathbf{Z}$. Since $\det Z = 0$ we have $Z_{12}Z_{21} = 1$. Thus $k \neq 0$ and $Z_{12} = 1/(2^q k)$ has denominator $2^q|k| \ge 2^q$. Equality holds for $k = 1$.

**0.2** Put $h = (a + b + c)/2$. The triangle inequalities give $h - a, h - b, h - c \ge 0$. Multiplying the three inequalities by these numbers in order and adding gives the assertion, since $(h - b) + (h - c) = a$ and cyclically. Each positive multiplier forces its corresponding inequality to be an equality. In a nondegenerate triangle this gives $x = y = z = s/2$. If $a = b + c$, then $z + x = x + y = s$ and $y + z \ge s$, equivalently $y = z = s - x$, $0 \le x \le s/2$. Permute for the other cases.

**0.3** The length of $AB$ is five. With the third vertex the half-perimeter is $(3 + 4 + 5)/2 = 6$, an increase of one. With the midpoint the three lengths are $5, 5/2, 5/2$, so the increase is zero.

**0.4** Adding the two errors gives $|2a - (1 + m)| < 1/2$. If $m$ is even the two integers have opposite parity, which is impossible. For $m = 999$ take $a = 500$, $b = -353$. Both absolute errors equal $|499 - 353\sqrt2| = 217/(499 + 353\sqrt2) < 1/4$.

**1.1** The contracted matrix is $\operatorname{diag}(1, 0, -1, 2)$. Its rank is three over $\mathbf{Q}$ and two over $\mathbf{F}_2$, where $2 = 0$. Local maps cannot increase matrix rank. Projecting onto the nonzero positions and rescaling one side by the inverses of the surviving entries produces the identity of that rank.

**1.2** At each $s \in I$ send $e_i \otimes e_j$ to $e_{5(i-1)+j}$. The index map is bijective, so the maps are isomorphisms. Outside $I$ use the identification $k \otimes k \simeq k$. For the second assertion the cut at $A$ has rank three on the product and fifteen on the proposed restriction, contradicting Proposition 2.7.

**1.3** In dimension one the scalar identity $x^2 = x$ suffices, and dimension zero is immediate. For independent $u, v$ the difference $(u + v) \otimes (u + v) - u \otimes u - v \otimes v = u \otimes v + v \otimes u$ is nonzero since the summands are distinct members of a product basis.

**1.4** For $r = \operatorname{rank} T$ choose a shortest decomposition and write the summands as $\bigotimes_s v_{s,j}$. Assign $e_j \mapsto v_{s,j}$ at $s$. Conversely expand the image of the diagonal in its defining terms. The empty expansion gives zero.

**1.5** Use the linear form $e_i \otimes e_j \mapsto \mathbf{1}_{i \neq j}$ on the middle factor. Its value on each summand gives precisely the desired entry at $(i, j)$. For the reverse question the product has cut rank nine at $B$ since both wires cross that cut. The full diagonal has rank three there, so it cannot yield the product.

**1.6** Since $J_{V,W}$ is injective, $\ker L_{V,W} = \ker(J_{V,W}L_{V,W})$. By the proof of Proposition 1.28 the mixed basis vectors form a basis of this kernel. With the notation of that proposition its dimension is $\prod_s(m_s + n_s) - \prod_s m_s - \prod_s n_s$, by surjectivity of $L_{V,W}$ and rank–nullity. Thus $J_{V,W}$ is onto precisely when no mixed index exists. For positive dimensions this means $|S| = 1$, since two distinct sites allow opposite choices. If some $m_s + n_s = 0$ the target is zero. Otherwise a mixed index exists exactly when $m_s > 0$ and $n_t > 0$ for some distinct $s, t$, since one can complete those choices at every remaining site.

## Measurements and placement

**2.1** The cut $AB \mid CD$ has rank one on the product and two on the proposed restriction.

**2.2** At $A, B, C$ the crossing pairs have sizes $(x, z)$, $(x, y)$, $(y, z)$, respectively. Hence the ranks are $xz, xy, yz$. Each must be at least $d$ by monotonicity. Their product is $(xyz)^2$, so $xyz \ge d^{3/2}$.

**2.3** Take the cuts $AB \mid CD$ and $BC \mid DA$. By Proposition 2.7 the product of the two sizes on each cut is at least $d$. Add the two logarithmic inequalities. Each edge then occurs exactly once.

**2.4** There are $3 \cdot 4$ assignments on the first side and seven on the second, hence $84$ blocks. Each has $2 \cdot 5 = 10$ rows and is $I_{10}$. The repeated blocks contribute only ten independent columns, but their cells are disjoint. Thus the rank is ten and the squared norm is $84 \cdot 10 = 840$.

**2.5** Take all three edges once. Two binary factors cross each singleton cut, giving rank $2^2 = 4$. The weight is $3\log2 = 3$, equal to $(3/2)\log4$ for the full diagonal.

**3.1** Put $u = e_0 + e_1$ and $v = e_0 - e_1$. In $(u^{\otimes3} + v^{\otimes3})/2$ the coefficient of $e_i \otimes e_j \otimes e_k$ is $(1 + (-1)^{i+j+k})/2$. This is one precisely when $k = i + j \bmod 2$. The two slices at the last factor have disjoint nonempty supports, giving rank at least two. The displayed decomposition gives equality.

**3.2** Projection removes the term $112$, leaving $000 + 011 + 101$ in the word notation of §2. Swapping $e_0, e_1$ in the last factor gives $001 + 010 + 100 = W$. The swap is invertible, so the rank is three by the calculation in §5.

**3.3** Index the first wire by $X$. Its product with the second is the sum of $e_x \otimes (e_x \otimes e_j) \otimes e_j$ over $x \in X$ and $j \in [m]$. At $B$ send $e_x \otimes e_j$ to $\mathbf{1}_{j = f(x)}e_j$. For the target, contracting at $C$ yields $m$ independent slices because the fibres are disjoint and nonempty. Only the second wire crosses this cut, so its size is at least $m$.

**3.4** The $3d - 2$ sums give that many independent slices. Choose $3d - 2$ distinct rational nodes. Index a basis of $\mathbf{Q}^{3d-2}$ by these nodes. At each of the first three sites send the basis vector indexed by $t$ to $\sum_{i=0}^{d-1}t^i e_i$ and at the fourth to the coefficient vector of its Lagrange polynomial. Interpolation through degree $3d - 3$ gives equality.

**4.1** The centre belongs to the hull, so the width remains half the perimeter, namely three. The reflected point and the original three vertices form a rhombus of side two, whose half-perimeter is four.

**4.2** The value is $6\log8 + 3\log4 = 24$. All lengths double, giving $48$.

**4.3** Every nontrivial threshold cut on a line separates a prefix from the complementary suffix. Exactly one wire crosses it, so the direct sum has rank $d + (k - 1)$ by Proposition 2.7. The whole segment has width $k$, so $J = k\log(d + k - 1)$.

**4.4** The square has half-perimeter two. Monotonicity of $J$ gives the lower bound $2\log d$. Three consecutive edges of size $d$ give the upper bound $3\log d$ by the tree construction. Omit size-one wires. Each remaining wire contributes at least one and has size at most $d^3$ under this upper bound. There are finitely many possible endpoint pairs, hence only finitely many such networks up to reordering. A minimum exists.

**4.5** Take the endpoint diagonal and the full diagonal of the same size $d > 1$. Their hulls agree, but the interior ranks are one and $d$.

**5.1** An invertible change of bases in the two factors reduces a matrix of rank $r$ to $I_r$ with zero padding. Local projections and inclusions give mutual restriction with $I_r$. For $r > 0$ this is a direct sum of $r$ units, so every spectral point has value $r$. At zero the value is prescribed. Matrix rank satisfies the axioms by Proposition 2.7.

**5.2** For each $s \in S$ define $A_s : k^m \otimes V_s \to \bigoplus_{i=1}^m V_s$ by $A_s(e_i \otimes v) = \iota_{s,i}(v)$, where $\iota_{s,i}$ is inclusion in summand $i$. The inverse sends $(v_1, \dots, v_m)$ to $\sum_i e_i \otimes v_i$. Thus $A^{\otimes}(D_S(m)T) = \bigoplus_i T$ by expansion of the diagonal. If the two asymptotic restrictions use counts $m_n, l_n$, taking $m_n$ direct copies of the second and composing gives count $m_n l_n$. Its logarithm is $o(n)$.

**5.3** The two matrix ranks are four and eight. The block diagonal has rank twelve and value $3\log12$. Take $V_1 = V_2 = \mathbf{C}^8$, $Y = I_8$ and $X = \pm\operatorname{diag}(I_4, 0_4)$ in the canonical bases. The ordinary sums have ranks eight and four and values nine and six.

**5.4** Interchanging $e_0, e_1$ at the third site as in Exercise 3.2 gives $W$. Lemma 5.10 and the polynomial in §5 imply $\phi(W) \le \phi(D_S(2)) = 2$ for every spectral point. A singleton cut attains two. Thus the supremum of these values is two although the exact tensor rank is three.

**5.5** Take $F(t) = ((a + tb)^{\otimes4} + (a - tb)^{\otimes4} - 2a^{\otimes4})/2$. Each value is a sum of three simple tensors. The constant and odd powers cancel. A word with exactly two occurrences of $b$ has coefficient $(t^2 + (-t)^2)/2 = t^2$. Independence of $a, b$ makes the six words linearly independent.

**6.1** The original wire has value five. Adjoining $C$ gives the full binary diagonal of value six, so the increase is one. By Exercise 0.3 this equals the width increment, attaining Theorem 6.10, although the shorter adjacent side has length three.

**6.2** Extend a segment along its line by $1/10$. The value of its size-sixteen diagonal increases by $(1/10)\log16 = 2/5$.

**6.3** At positive width $a$ equality in $\ln t \le t - 1$ and full support force the unique weights proportional to $2^{H(T_j)/a}$. At width zero the expression is a weighted average of the $H(T_j)$. Its deficit from their maximum $M$ is $\sum_j p_j(M - H(T_j))$, which vanishes exactly when $p_j = 0$ for every $j$ with $H(T_j) < M$.

**6.4** For every compatible family $H$, additivity gives $H(TY) = H(T) + H(Y)$. The network formula gives $H(Y) = w(Y)$ independently of $H$. Taking the supremum proves the identity. For a general second factor the two suprema may require different families.

**6.5** Identify $j$ with its parity and its index among four entries of that parity. This gives a full binary diagonal and a size-four base diagonal. The value is $3/2 + 2 = 7/2$, an increment of $1/2$.

**7.1** If the maximum is $t$, then $2 \le t(2 + 1/a)$. Equality occurs at $(t/a, t, t)$ with $t = 2a/(2a + 1)$, all entries at most one.

**7.2** If $t = \max(ax, ay, z)$, then $2 = x + y + z \le (2/a + 1)t$. For $1 \le a \le 2$ equality holds at $(t/a, t/a, t)$ with $t = 2a/(a + 2) \le 1$. For $a \ge 2$ the constraint $z \le 1$ implies $x + y \ge 1$, hence $t \ge a/2$. The triple $(1/2, 1/2, 1)$ attains $a/2$. Equality requires $x = y = 1/2$ and $z = 1$. The minimizing triangle is degenerate precisely for $a \ge 2$.

**7.3** Since $y + z = 2 - x$, $\max(y, z) \ge 1 - x/2$. Subtracting each lower bound on the maximum gives an upper bound $\min(1 - x, 3x/2)$ on the objective. The two affine functions meet at $x = 2/5$. With $y = z = 4/5$ equality holds, giving $3/5$. The added weight is $|BC|\log d = x\log d$.

**7.4** Writing $u = |AC|$, $v = |BC|$ gives $1 - |u - v|/2$. Equality to one requires $u = v$, hence $C = (0, 1)$.

## Arithmetic estimates

**8.1** Reduction modulo two commutes with evaluation of the determinant polynomial. The determinant is therefore congruent to $\det I = 1$ modulo two, so it cannot be zero.

**8.2** Write $s = \operatorname{rank}(I_{100} - L)$ and $R = \operatorname{rank} Z$. The kernel estimate gives $s \ge 100(1 - 1/100) = 99$. The lower bound for $R$ is $99(9 - \log(1 + 1/\sqrt{99}))/10$, strictly between $87$ and $88$, hence $R \ge 88$.

**8.3** With $b = q(r - 1)$ the prefactor tends to $r$ and the fraction to $1/r$. Their product tends to the exact rank one.

**8.4** If the common block size is $r$, the squared norm of the target is $100r$ and that of the difference is $r$. The relative error is $\sqrt{r/(100r)} = 1/10$. On the deleted block the error and the target have equal norms, giving relative error one.

**8.5** Write $a = (0, 1, 4, 6)$. The entries $M^{a_i - a_j}$ have the prescribed successive ratios. An outer product with unit diagonal must have entries $u_i/u_j$, so these ratios force the completion. The smallest exponent is $-6$, giving $b = 6q$.

**9.1** The identity restriction of the diagonal itself gives a one-term example. For any representation satisfying the question, let $m$ be its number of summands. By Proposition 9.3, $3n/2 = P(D_{ABC}(2^n)) \le c_n + (3/2)\log m \le c_n + (3/2)\log(2^{n/10}) = c_n + 3n/20$. Thus $c_n/n \ge 27/20$. The multiplicity is allowed to grow exponentially, so the subexponential case of Corollary 9.9 would not suffice.

**9.2** Here $\alpha \le 3/(n\ln2)$ and $\beta = 1/(n + 1)$. The loss proportional to $n(\alpha + \beta)$ is bounded and the remaining loss is $\Delta(S)(\log3 + 3\log n)$, giving an upper bound $O(\log n)$.

**9.3** Multilinearity gives $((1 + \eta)Y)^{\otimes n} = (1 + \eta)^n Y^{\otimes n}$. Subtracting the target and dividing the norm by $\|Y\|_F^n$ gives $(1 + \eta)^n - 1$. Products of integral congruent factors remain congruent because reduction is a ring homomorphism.

**9.4** We must minimize $|-64 - 1/8 - G|$ over $G \in 32\mathbf{Z}$. The nearest such integer is $-64$, yielding $L = -1/8$. The minimum is $1/8$.

**9.5** If $c_n \le n$, the upper bound on $P(Z)$ is $n + 3n/20 = 23n/20$. The lower bound is $(3/2 - 9t/2)n - (3/2)\log3$. For it to exceed the upper bound eventually we need $3/2 - 9t/2 > 23/20$, or $t < 7/90$. At equality the constant term prevents a contradiction.

**10.1** The binomial sum is at most $a^{-\ell n}(\|B\|_F + a\|L\|_F)^n$. Divide by $\|Y\|_F^n$ and use $\|B\|_F \le (1 + \varepsilon)\|Y\|_F$ to obtain $[a^{-\ell}(1 + (1 + a)\varepsilon)]^n$. Its base is less than one precisely when $\ell > \log(1 + (1 + a)\varepsilon)/\log a$.

**10.2** The exponent is $8j - 2n$, positive for $j/n > 1/4$. A uniform positive rate requires a fixed margin above $1/4$.

**10.3** The columns have squared lengths four and two and inner product two. Independent signs give the off-diagonal entries mean zero. The uniform permutation gives each diagonal entry mean $(4 + 2)/2 = 3$. The average is $3I_2$.

**10.4** Each input triple gives a unique solution, hence $125$ in all. The specified pair is $(1, 0)$. From $(u, z, s)$ recover $v = -u - z$ and $w = -z - s$.

**10.5** Take $L = 2^{-10}$, $G_k = 16k$ and $Z_k = 1 - L - G_k$. Then $2^{10}Z_k$ is integral and $Z_k + G_k = 1 - L$, while $|Z_k| + |G_k| \ge 16k$.

**11.1** The norm is $(-1)^{2k} = 1$. The first image tends to infinity and its reciprocal tends to zero.

**11.2** The sum $Y_n + V_n = 2A_n$ is even. In fact $T_n^+ = Y_n$ is integral, so irrationality of $\sqrt d$ forces $B_n = 0$ and $V_n = Y_n$. Apply the integral congruence consequence in §9 to $-V_n$ for each fixed $n$, giving $P(V_n) \ge nw(Y)$.

**11.3** Rounding toward zero stays in the interval and changes the argument by at most $2^{-h}$. Proposition 11.10 gives error at most $BDR^{D-1}2^{-h}$ and denominator dividing $2^{hD}$.

**11.4** For independent bits with probability $\rho$ of one, each word of weight $j \le \rho n$ has probability $\rho^j(1 - \rho)^{n-j} \ge 2^{-n h(\rho, 1-\rho)}$, since $\rho/(1-\rho) < 1$. Their total probability is at most one. For $x \downarrow 0$, $h(x, 1-x) = x\log(1/x) + O(x)$ by the Taylor expansion of $\ln(1-x)$. Substituting $2g^2$ gives $4g^2\log(1/g) + O(g^2)$.

**11.5** The roots and their squares each sum to zero. The trace $3A$ is divisible by $2^q$ exactly when every entry of $A$ is.

**12.1** At $1/18$ the exponent is $1/4$, so the rank is at least $\lceil1024/27\rceil = 38$. At $1/8$ the exponent is $-1/16$, giving only positivity after rounding.

**12.2** Across the cut at $A$, each of the $r$ slices has matrix rank at most one. Hence $r \ge r_A(Z)$. In Theorem 8.8 the target rank is $d$ and the fraction tends to one after division by $q$, since $q \ge 1$, $b/q \to 0$ and $\varepsilon \to 0$. But the single slice $\sum_{i=1}^d e_i \otimes e_i \otimes e_1$ with singleton at $C$ has cut rank $d$ at $A$.

**12.3** Require $2^{q(d)-1} \mid A$ entrywise for integers $q(d) \to \infty$. Write $Y = D_{ABC}(d)$. Since $Y = -V + 2A + (Y - T^+) + (V - T^-)$, the last two terms together have norm $o(\sqrt d) = o(\|Y\|_F)$. The approximant $-V$ has $b = 1$, so $b/q(d) \to 0$. Apply the limiting estimate of §12 and use $\operatorname{sr}(-V) = \operatorname{sr}(V)$.

**12.4** Use indices $0, \dots, d - 1$, $q = \lceil2\log d\rceil$, $M = 2^q$ and $Z_{ijk} = M^{i + dj - (d+1)k}$. The factors have coordinates $M^i$, $M^{dj}$, $M^{-(d+1)k}$, so $Z$ is simple. A zero exponent implies $i = k$ by reduction modulo $d$, then $j = k$. Cancel positive exponents by $G$ and negative ones by $L$. At most $d^3$ entries of $L$ have modulus at most $1/M$, with all remaining entries zero. Thus $\|L\|_F/\sqrt d \le d/M \to 0$. The minimum exponent $-(d^2 - 1)$ forces $b = q(d^2 - 1)$.

**13.1** At $\infty, 2, 3, 5, 7$ the terms are $\log(45/28)$, $2$, $-2\log3$, $-\log5$, $\log7$, respectively, by $45 = 3^2 \cdot 5$ and $28 = 2^2 \cdot 7$. All other valuations vanish.

**13.2** Scaling by $7/3$ gives $(2, 3, 4)$. Its finite local norms are one since its entries have greatest common divisor one. It gives $\frac12\log29$. Direct computation gives $\log(3\sqrt{29}/7) - \log3 + \log7$, the same number.

**13.3** The local degrees over each rational place have weights summing to one. The finite value over two is $\log(5/4)$ and at odd primes it is one. The total weighted difference from $H$ is $\frac32\log(1 + 4^{2/3}) + \log(5/4) - 2$, approximately $1.05$. This is positive and below $h = \frac12\log17$. At finite places the norm is one and the stated values are at most one, so each finite gap is nonnegative, and at infinity $\frac32\log(1 + 4^{2/3}) < 1 + \frac12\log17$. The total gap is $h$ minus the displayed difference.

**13.4** Put $E = \{v : \max_i \mathbf{E}g_v(T_i) > a\}$. Nonnegativity gives $a\sum_{v \in E}n_v \le \sum_i\sum_v n_v\mathbf{E}g_v(T_i) \le \lambda\sum_i h(T_i)$. Divide by $a$.

**13.5** Use $1$ and $\prod_i p_i$. The former attains the minimum at infinity and the latter contributes $-\log p_i$ at each selected prime.

## Applications

**14.1** The two distances to the third point are $\sqrt{1 + h^2}$. Subtracting the base length from the half-perimeter gives $\sqrt{1 + h^2} - 1 = h^2/(\sqrt{1 + h^2} + 1)$. The denominator lies between two and three.

**14.2** The endpoint factor contributes $\log16 = 4$ and each triple contributes $3/2$. Deleting a third index replaces one triple by an endpoint wire of value one. Thus the values are $4 + 3n/2$ and $4 + 3n/2 - k/2$.

**14.3** The ratio to the proposed bound is asymptotic to $U^{a-10}/12$ for $a > 0$ and tends to zero for $a \le 0$. Exactly $a > 10$ suffices.

**14.4** They are the $P$ for which $P(AX)$ is the zero polynomial, by injectivity of evaluation at $z$. Equivalently they vanish on the image of $A$ over $\mathbf{C}$.

**14.5** Use a full binary diagonal for $s = i + j \bmod 2$ and an endpoint binary diagonal for $i$. At both endpoints relabel $(s, i)$ as $(i, s - i \bmod 2)$.

**15.1** The three integers are $3, 5^3, 2^7$. Hence $R = \log30$ and $H_0 = 7$. Solving $\log30 \le (1 - \eta)7$ gives $\eta_{\max} = 1 - (\log30)/7$.

**15.2** At two and three the minima are $-3$ and $-2\log3$, and elsewhere zero. Each individual sum is zero. The unique minimizers at two and three are $8$ and $9$, respectively.

**15.3** The image is $1 \otimes \sum_{i=1}^m e_i \otimes e_i = D_{BC}(m)$. Its value and that of the added factor both equal $\log m$. The difference is zero.

**15.4** Take $m = 2^{16}$ and $N = \lceil Bm\rceil$. The left side is at most six and the right side is seven.

**15.5** For each pair $J \subseteq [m]$ let $\ell_J$ be the product of the forms $g$ at the positions in $J$ and $f$ elsewhere, as in Proposition 15.7. For a word $v_I$ with $c$ exactly at $I$ we have $\ell_J(v_I) = \mathbf{1}_{I = J}$. At $B$ send $v \otimes e_J$ to $\ell_J(v)e_J$ and take identities elsewhere after discarding scalar factors. The result is $\sum_I e_I \otimes e_I \otimes e_I$.

**16.1** On a fibre of $(u, c)$ with value $(s, t)$, each $j \in \{0, \dots, q^2 - 1\}$ occurs as $v$ by choosing $b = (j - t) \bmod q^2$. The resulting values $s + q^m j$ are distinct. Hence the mean number of values per fibre is $q^2$ and the increment is $2\log q$.

**16.2** The row determinant is $q$, so the rank drops from two to one. The vectors $e_0, e_q$ occupy distinct coordinate positions in either field, so their span has dimension two. Interpolation separating the two rows requires division by $q$, which does not commute with reduction.

**16.3** Divide by $k$ and exponentiate to get $k/l \le e\,2^{-R}$.

**16.4** Before the shift, the maximum is $3$ for $u \le 1$ and $3u$ for $u \ge 1$. After the shift, $3 = 2 + u$ at $u = 1$ and $2 + u = 3u - D$ at $u = 1 + D/2$. Thus the successive slopes are $0, 1, 3$. At a change of slope the function is not differentiable.

**16.5** Take $f = b$ and $g = v - b$. In each fibre of either function there are $q$ possible values of $v$, so both increments are $\log q$. On a joint fibre $v = f + g$ is fixed, so the joint increment is zero.

## Periods and polynomial relations

**17.1** For a path $\gamma$ as in the question let $F(t) = \int_0^t \gamma'(s)/\gamma(s)\,ds$. On each smooth piece the derivative of $\gamma(t)e^{-F(t)}$ is zero. Continuity and the initial value give $\gamma(t)e^{-F(t)} = 1$ throughout. Thus $e^{F(1)} = e^z$, or $F(1) \in z + 2\pi i\mathbf{Z}$. The paths $\gamma_n$ of §17 attain every such value.

**17.2** Divide by $Y - 2X$ as a monic polynomial in $Y$. The remainder in $X$ vanishes at all integers and is zero. The ideal is $(Y - 2X)$.

**17.3** An adapted basis gives $\dim F^j$ by counting the orders at least $j$. At levels one through six the counts are $3, 2, 2, 1, 1, 1$. Their sum is ten, so $\mu_6 = 10/5 = 2$. At level three the sum through that level is seven, hence $\mu_3 = 7/5$.

**17.4** A rational linear relation between $\ln2$ and $\ln3$ would yield $2^a3^b = 1$ with integers $a, b$ after clearing denominators. Unique factorization forces both zero. The two exponentials are algebraic, so both logarithms must be algebraically independent under the conjecture.

**17.5** The space has dimension nine, so fewer than nine evaluations have a nontrivial common kernel. Choose three distinct complex numbers in each variable and take the nine pairs. In the monomial basis each evaluation row is $(1, x, x^2) \otimes (1, y, y^2)$. The matrix is the Kronecker product of two invertible Vandermonde matrices. If the two matrices are $A, B$, multiplication on simple tensors gives $(A^{-1} \otimes B^{-1})(A \otimes B) = 1$, proving injectivity.
