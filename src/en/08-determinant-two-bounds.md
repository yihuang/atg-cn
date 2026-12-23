# 8 A determinant with two bounds

**8.1 Remark.** In §0 a rank-one matrix differed from $I_2$ by the sum of a matrix divisible by $2^q$ and a matrix of norm $2^{-q}$. Could both errors be made negligible while keeping the denominator fixed? With only the small error the question concerns approximation in a norm. With only the divisible error it concerns a congruence. To compare the two, we must first use the same coordinates for both.

**8.2 Definition (Coordinates and integrality).** Fix a complex format $V$ on a finite nonempty set $S$. For each $s \in S$ put $d_s = \dim V_s$ and choose an ordered basis $B_s = (e_{s,i})_{i \in [d_s]}$ of $V_s$. Write $B = (B_s)_s$ and $I = \prod_s [d_s]$. Theorem 1.9 gives the coordinate isomorphism
$$c_B : V^{\otimes} \longrightarrow \mathbf{C}^I, \qquad \sum_{i \in I} T_i \bigotimes_s e_{s,i_s} \longmapsto (T_i)_{i \in I}.$$
A tensor $T \in V^{\otimes}$ is integral relative to $B$ if $c_B(T) \in \mathbf{Z}^I$. In this part we specify bases once for each space under consideration and use the induced bases for products and direct sums.

**8.3 Example.** Let $S = \{s\}$, $V_s = \mathbf{C}$ and $T = 1$. Relative to the basis $(1)$ the coordinate is $1$. Relative to $(2)$ it is $1/2$. Thus integrality can change under a change of basis with $T$ fixed.

**8.4 Definition (Frobenius norm).** Let $V$ be a complex format with ordered local bases $B$, coordinate map $c_B$ and index set $I$ as in Definition 8.2. Define the Frobenius norm by
$$\|\cdot\|_F : V^{\otimes} \longrightarrow [0, \infty), \qquad T \longmapsto \left(\sum_{i \in I} |c_B(T)_i|^2\right)^{1/2}.$$
For $B, Y \in V^{\otimes}$ with $Y \neq 0$ the relative error of $B$ as an approximation to $Y$ is $\|Y - B\|_F/\|Y\|_F$.

**8.5 Remark.** For complex formats $V, W$ on $S$ choose local bases and let $T \in V^{\otimes}$, $U \in W^{\otimes}$. Flattening in the induced bases permutes the entries, so preserves the Frobenius norm. The product rule of §1 gives
$$\|TU\|_F^2 = \sum_{i,j} |T_i|^2 |U_j|^2 = \|T\|_F^2 \|U\|_F^2.$$
If $Y = \prod_{\nu=1}^m D_{I_\nu}(d_\nu)$ in its defining bases, each tuple in $\prod_\nu [d_\nu]$ gives one coefficient equal to one. Distinct assignments differ in at least one factor, so $\|Y\|_F^2 = \prod_\nu d_\nu$.

**8.6 Definition (Two-error decomposition).** Fix a complex format $V$ on $S$ with local bases $B$. Let $Y \in V^{\otimes} \setminus \{0\}$ be integral relative to $B$. Fix integers $b \ge 0$, $q \ge 1$ and a real number $\varepsilon \ge 0$. A two-error decomposition with parameters $(b, q, \varepsilon)$ of $Y$ is a triple $(Z, G, L) \in (V^{\otimes})^3$ satisfying, in these coordinates,
$$Y = Z + G + L, \qquad Z_i \in 2^{-b}\mathbf{Z}, \qquad G_i \in 2^q\mathbf{Z}, \qquad \|L\|_F \le \varepsilon \|Y\|_F.$$
We call $Z$ the approximant, $G$ the divisible error and $L$ the norm error. Here $2^a\mathbf{Z} = \{2^a z : z \in \mathbf{Z}\}$ for any integer $a$.

**8.7 Remark.** For any decomposition $(Z, G, L)$ of Definition 8.6, subtraction in the group $2^{-b}\mathbf{Z}$ gives $L_i \in 2^{-b}\mathbf{Z}$. No bound on $\|G\|_F$ is assumed. In particular, small $\varepsilon$ guarantees closeness of $Z + G$ to $Y$ and by itself gives no bound on $\|Y - Z\|_F$.

For the target $Y = I_r$, $r \ge 1$, suppose first that $G = 0$. Then approximation to $I_r$ in this norm controls the kernel of $Z$. If $L = 0$ and $b = 0$, reduction modulo two gives the rank bound directly. In the general case the kernel argument applies to $Z + G$, whereas the desired conclusion concerns $Z$. To pass from one to the other, consider a nonzero minor of $Z + G$ of maximal order. Low rank of $Z$ forces many of its rows in every surviving determinant term to come from $G$. Thus the very deficiency we wish to bound implies divisibility of a nonzero number whose absolute value we can estimate.

**8.8 Theorem.** Let $Y$ be a network on $S$ in its defining bases. Fix a two-error decomposition $(Z, G, L)$ of $Y$ with parameters $(b, q, \varepsilon)$ and $\varepsilon < 1$. For any cut $A \mid (S \setminus A)$ put $r = r_A(Y)$. Then
$$r_A(Z) \ge (1 - \varepsilon^2) r\, \frac{q - \log(1 + \varepsilon/\sqrt{1 - \varepsilon^2})}{q + b}.$$

*Proof.* Flatten every tensor along the given cut. By Remark 2.9 the nonzero entries of $Y$ lie in $k$ identity blocks of size $r$, with disjoint sets of cells. In particular $\|Y\|_F^2 = kr$. If $L_j$ is the restriction of $L$ to block $j$, then
$$\sum_{j=1}^k \|L_j\|_F^2 \le \|L\|_F^2 \le k\varepsilon^2 r.$$
Choose $j$ with $\|L_j\|_F \le \varepsilon\sqrt r$. Restricting all four matrices to these rows and columns preserves their entry conditions and cannot increase the rank of $Z$. It suffices to prove the bound for this block. We retain the letters $Z, G, L$ for the submatrices, so $I_r = Z + G + L$.

Put $B = I_r - L$, $s = \operatorname{rank} B$, $R = \operatorname{rank} Z$. The map $L$ is the identity on $\ker B$. Extend an orthonormal basis of this kernel to one of the whole space. The sum of squared image lengths is $\|L\|_F^2$ by invariance of the trace of $L^*L$. The $r - s$ kernel vectors each contribute one. Hence $r - s \le \|L\|_F^2 \le \varepsilon^2 r$, or
$$s \ge (1 - \varepsilon^2)r > 0.$$
Choose a nonsingular $s \times s$ submatrix $C$ of $B$. Since $B = Z + G$, multilinearity in the rows expands $\det C$ into determinants formed by taking each row from the corresponding submatrix of $Z$ or of $G$. If $j > R$ rows come from $Z$, those rows are linearly dependent and the determinant vanishes. In any other term factor $2^{-b}$ from each of the $j$ rows of $Z$ and $2^q$ from each of the $s - j$ rows of $G$. The remaining matrix is integral, so the term lies in $2^{qs - (q+b)j}\mathbf{Z}$. Since $j \le R$ and $b + q > 0$, every surviving term is in $2^{qs - (q+b)R}\mathbf{Z}$. The determinant is nonzero. Its absolute value is therefore at least the positive generator of this group, even if the exponent is negative. We obtain
$$2^{qs - (q+b)R} \le |\det C| \le \bigl(\|C\|_F/\sqrt{s}\bigr)^s \le \bigl(1 + \varepsilon\sqrt{r/s}\bigr)^s.$$
The middle inequality follows by bounding the volume by the product of row lengths and applying the arithmetic–geometric mean inequality to their squares. The restricted identity has norm at most $\sqrt{s}$, giving the last step. Taking logarithms gives
$$(q + b)R \ge s\bigl(q - \log(1 + \varepsilon\sqrt{r/s})\bigr).$$
Since $r/s \le (1 - \varepsilon^2)^{-1}$, the parenthesis is at least the numerator in the statement. If that numerator is positive, substitute the lower bound for $s$. Otherwise $R \ge 0$ suffices. $\square$

**8.9 Remark (Dependence on the denominator).** The rank estimate may also be read in the opposite direction. If the approximant has small rank, how fine a dyadic grid must be allowed? To make the issue independent of any choice of basis for a kernel, we keep the identity target and the standard coordinate bases throughout.

**8.10 Example.** Fix integers $r \ge 2$ and $q \ge 1$. For $M = 2^q$ put $Z_{ij} = M^{i-j}$, $1 \le i, j \le r$. This outer product has rank one. Define $G_{ij} = -Z_{ij}\mathbf{1}_{i>j}$ and $L_{ij} = -Z_{ij}\mathbf{1}_{i<j}$. Thus $I_r = Z + G + L$ and $G_{ij} \in 2^q\mathbf{Z}$. Then
$$\|L\|_F^2 = \sum_{j=1}^{r-1} (r - j) M^{-2j} \le r/(M^2 - 1).$$
The entry $Z_{1r} = 2^{-(r-1)q}$ shows that the least possible $b$ for this $Z$ is $(r - 1)q$. Taking $\varepsilon = (M^2 - 1)^{-1/2}$ gives $q/(q + b) = 1/r$. Thus the lower bound in Theorem 8.8 tends to one for fixed $r$ as $q \to \infty$.

**8.11 Corollary.** Fix $r \ge 2$ and $1 \le R < r$. Suppose that for each integer $n \ge 1$ there is a two-error decomposition $(Z_n, G_n, L_n)$ of $I_r$ with parameters $(b_n, q_n, \varepsilon_n)$ and $\operatorname{rank} Z_n \le R$. If $\varepsilon_n \to 0$, then
$$\liminf_{n \to \infty} \frac{b_n}{q_n} \ge \frac{r}{R} - 1.$$
For $R = 1$ equality is attainable.

*Proof.* Set $c_n = \log(1 + \varepsilon_n/\sqrt{1 - \varepsilon_n^2})$ for all sufficiently large $n$. Rearranging Theorem 8.8 yields
$$1 + \frac{b_n}{q_n} \ge \frac{r}{R}(1 - \varepsilon_n^2)(1 - c_n/q_n).$$
Since $q_n \ge 1$ and $c_n \to 0$, the right side tends to $r/R$. Taking $q_n = n$ in the example proves the assertion about equality. $\square$

**8.12 Remark.** The example concerns just two factors. For three or more factors every cut still gives a necessary condition, but Example 2.10 shows that all these ranks together can fail to distinguish two tensors. Thus even a sharp analysis of the denominator on each cut leaves open what happens for sums of tensors with different large cuts.
