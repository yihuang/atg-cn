# 7 The choice of a triangle

**7.1 Remark.** Suppose that $X \preceq Y$ is a proposed restriction on three sites. The local maps witnessing it are independent of any placement. Each placement therefore gives a necessary inequality. Which placement gives the strongest one?

**7.2 Definition (Normalized triangle).** A triangle here is a placement of three distinct sites in the plane. Write $A, B, C$ both for the sites and, in distance expressions, for their positions. The positions may coincide. Write $a = |BC|$, $b = |CA|$, $c = |AB|$. If the width $\delta$ of the three positions is positive, divide all position vectors by $\delta$. The resulting placement has width one. We call any triangle of width one a normalized triangle. Its half-perimeter is one, including when its vertices are collinear. Only positive-width triples enter the optimization below.

**7.3 Remark.** Can the choice of triangle improve the dimension bound of Proposition 0.6? Suppose $r$ is admissible for $(l, m, n)$. By Proposition 1.39, $D_S(r) \preceq M_{lmn}$ on $S = \{A, B, C\}$. Place the three sites at the vertices of a normalized triangle. The diagonal has weight $\log r$. The three pairwise diagonals in $M_{lmn}$ have sizes $l, m, n$ on $BC, CA, AB$, respectively. By the weight formula of §4 their product has weight $a \log l + b \log m + c \log n$. Monotonicity of the integrated cut rank $J$ therefore gives
$$\log r \le a \log l + b \log m + c \log n.$$
For this particular tensor the answer is no. Indeed the dimension bounds in logarithmic form have right sides $\log(mn)$, $\log(nl)$, $\log(lm)$. Can their weighted average give the bound above? Only the first omits $\log l$. To obtain coefficient $a$ for $\log l$, the first weight must therefore be $1 - a$. Considering $\log m$ and $\log n$ in turn gives the candidate weights
$$\alpha = 1 - a, \qquad \beta = 1 - b, \qquad \gamma = 1 - c.$$
The triangle inequalities and $a + b + c = 2$ make them nonnegative with sum one. Since $\beta + \gamma = a$ and cyclically,
$$a \log l + b \log m + c \log n = \alpha \log(mn) + \beta \log(nl) + \gamma \log(lm).$$
This average is at least $\min\{\log(mn), \log(nl), \log(lm)\}$. Each of the three bounds can itself be obtained by making two vertices coincide. For example $B = C$ and $|AB| = 1$ give $a = 0$, $b = c = 1$ and hence $r \le mn$.

What changes for a sum of tensors? Proposition 5.4 involves the largest of the weights of the summands. A placement which makes the bound for one summand small may make the bound for another large. We must therefore ask how small we can make their maximum.

**7.4 Proposition.** For normalized triangles, the possible side triples, allowing coincident vertices, are exactly
$$a + b + c = 2, \qquad 0 \le a, b, c \le 1.$$
Writing $(a_1, a_2, a_3) = (a, b, c)$ and fixing three positive real weights $u_i$, the minimum of $\max_i u_i a_i$ over these triples is the least $t$ with $\sum_i \min(1, t/u_i) \ge 2$.

*Proof.* The upper bounds are the triangle inequalities. For $a, b > 0$, place $C, B, A$, respectively, at $(0, 0)$, $(a, 0)$ and $(b \cos t, b \sin t)$. The third side has length $\sqrt{a^2 + b^2 - 2ab \cos t}$. This continuous function maps $[0, \pi]$ onto $[|a - b|, a + b]$. If a side has length zero, the constraints force the other two lengths to be one. Take two coincident vertices at distance one from the third. This proves realizability. For $t \ge 0$ the condition $\max_i u_i a_i \le t$ restricts the three lengths to $[0, \min(1, t/u_i)]$. Their sum is the interval from zero to the sum of the right endpoints. Thus a triple of sum two exists exactly when that sum of endpoints is at least two. The latter is continuous in $t$ and equals three for $t \ge \max_i u_i$, so a least such $t$ exists. $\square$

**7.5 Example.** Assume Hypothesis 6.3 and fix a compatible family. Let $d \ge 1$ be an integer, $S = \{A, B, C\}$ and $V_s = \mathbf{C}^d$ for all $s \in S$. Suppose $X, Y, Z \in V^{\otimes}$ satisfy $D_S(d) = X + Y + Z$, where $X \preceq D_{BC}(d^2)$, $Y \preceq D_{CA}(d)$ and $Z \preceq D_{AB}(d)$. At a normalized triangle with distinct vertices, the product and network formulas give $H(X) \le 2a \log d$, $H(Y) \le b \log d$ and $H(Z) \le c \log d$. Since $H(D_S(d)) = \log d$, Proposition 5.4 gives
$$\log d \le \max(2a, b, c) \log d + \log 3.$$
For the equilateral triangle $a = b = c = 2/3$, the coefficient of $\log d$ on the right is $4/3$. The inequality then holds for every $d \ge 1$. Can we choose a triangle for which this coefficient is less than one? With weights $(2, 1, 1)$ the minimum is attained at $(2/5, 4/5, 4/5)$, since $t/2 + t + t = 2$ gives $t = 4/5$ and all three lengths are at most one. Hence $d \le 35$.

The dimension at $A$ in $D_{BC}(d^2)$ is one. Thus $X$ is a vector at $A$ times a $d \times d$ matrix at $BC$, necessarily of rank at most $d$. A decomposition by columns shows $X \preceq D_{BC}(d)$. We may now use the weights $(1, 1, 1)$ and take $a = b = c = 2/3$. This gives $d \le 27$.

**7.6 Definition (An additional reader).** Fix $A, B \in \mathbf{R}^2$ and a compatible family $H$. Define the increment $g : \mathbf{R}^2 \to \mathbf{R}$ by
$$g(C) = H(D_{\{A,B,C\}}(2)) - H(D_{\{A,B\}}(2)).$$

**7.7 Remark.** Fix $A, B, H$ as in the definition of the increment. For $C \in \mathbf{R}^2$ the width formula gives
$$g(C) = \frac{1}{2}(|AC| + |CB| - |AB|).$$
By the equality criterion in the triangle inequality, $g(C) = 0$ if and only if $C \in [A, B]$. For $A = (-1, 0)$, $B = (1, 0)$ and $C = (0, h)$ it equals $h^2/(\sqrt{1 + h^2} + 1)$. Hence
$$\lim_{h \to 0} \frac{g((0, h))}{h^2} = \frac{1}{2}.$$

**7.8 Remark (Attaining the cut bound).** Return to the mixed terms in Remark 0.12 and to $M_{nnn}$ of Definition 1.37. To obtain a diagonal by deleting basis vectors, we seek a family of triples $(i, j, k)$ with two properties. Each pair of indices must determine the third. Moreover, if all three pairs of a triple occur among the retained pairs, that triple must itself belong to the family. The second condition excludes mixed terms in the restriction.

For $i, j, k \in [n]$ a first attempt is to take all triples satisfying $i + k = 2j$. Any two entries determine the third, and choosing $i, k$ of the same parity gives at least $n^2/2$ triples. Yet for $n \ge 5$ the triple $(1, 3, 3)$ fails the equation while passing all three pair tests. Indeed its pairs $(1, 3)$, $(3, 3)$ and $(1, 3)$ in positions $(i, j)$, $(j, k)$ and $(i, k)$ occur respectively in $(1, 3, 5)$, $(3, 3, 3)$ and $(1, 2, 3)$.

The difficulty is that no single factor can impose the equation. Write
$$x = j - i, \qquad y = (k - i)/2, \qquad z = k - j.$$
Each difference is defined on one factor. The relation $x + z = 2y$ holds identically, whereas the desired equation says $x = y = z$. Thus it suffices to restrict the three differences separately to a set in which every three-term arithmetic progression is constant. To retain the exponent two we need such a set of size $n^{1 - o(1)}$.

**7.9 Lemma (Behrend).** For each integer $N \ge 2$ one can choose a nonempty $\Gamma_N \subseteq [N]$ such that $x + z = 2y$ for $x, y, z \in \Gamma_N$ implies $x = y = z$, and $\log|\Gamma_N|/\log N \to 1$ as $N \to \infty$.

*Proof.* Take $k = \lfloor \sqrt{\log N} \rfloor$ and $m = \lfloor N^{1/k}/2 \rfloor$ for sufficiently large $N$. For the finitely many smaller $N$ take $\Gamma_N = \{1\}$. Partition $\{0, \dots, m - 1\}^k$ according to squared length, an integer between $0$ and $km^2$. Retain a largest class. At least $m^k/(1 + km^2)$ vectors remain. Map a retained vector $v$ to
$$1 + \sum_{j=1}^k v_j (2m)^{j-1}.$$
This is injective by uniqueness of base-$2m$ expansion, and the image lies in $[N]$ since $(2m)^k \le N$. In a progression the added ones cancel. Adding two digit vectors produces no carry since $2(m - 1) < 2m$. Thus the three vectors $u, v, w$ satisfy $u + w = 2v$. All have equal squared length, so
$$\|u - w\|^2 = 2\|u\|^2 + 2\|w\|^2 - 4\|v\|^2 = 0.$$
This proves the required property. For large $N$ one has $N^{1/k}/4 \le m \le N^{1/k}$. Hence
$$\log \frac{m^k}{1 + km^2} \ge \log N - 2k - \log(2k) - 2(\log N)/k.$$
The last three terms together are $o(\log N)$. $\square$

**7.10 Theorem.** For each integer $n \ge 1$, let $r_n$ denote the maximum of the positive integers $r$ satisfying $D_{\{A,B,C\}}(r) \preceq M_{nnn}$ over $\mathbf{C}$. Then
$$\lim_{n \to \infty} \frac{\log r_n}{\log n} = 2.$$

*Proof.* The maximum exists by Propositions 1.39 and 0.6. The bound $r_n \le n^2$ follows from any singleton cut. The construction below is needed only for sufficiently large $n$. To obtain the reverse inequality in the limit, use the summation indices $i, j, k$ of §0. Thus $A$ carries $(j, k)$, $B$ carries $(k, i)$ and $C$ carries $(i, j)$. Take $N = \lfloor n/3 \rfloor$ and a set $\Gamma \subseteq [N]$ given by the lemma. At $A$ retain the pairs satisfying $k - j \in \Gamma$, at $B$ those satisfying $(k - i)/2 \in \Gamma$, and at $C$ those satisfying $j - i \in \Gamma$. More precisely, at each site fix the basis vectors satisfying its condition and send all other basis vectors to zero. This defines a linear projection because the condition depends only on that site's pair of indices. The test uses ordinary integer differences irrespective of the field of coefficients.

Put $u = j - i$ and $v = k - j$. All surviving triples have $u, v, (u + v)/2 \in \Gamma$. Thus $u = v$. Conversely every triple of the form $(i, i + u, i + 2u)$ with $u \in \Gamma$ and $1 \le i \le n - 2u$ survives.

Let $L$ be the set of pairs $(i, u)$ satisfying these two conditions. At each site any surviving pair determines one element of $L$. At $A$ we recover $u = k - j$ and $i = j - u$. At $B$ we know $i$ and recover $u = (k - i)/2$. At $C$ the difference $j - i$ suffices together with $i$. Map each occurring local basis vector to the basis vector indexed by this element of $L$, and all unused vectors to zero. The three maps give exactly one copy of each diagonal term. Hence
$$r_n \ge |L| = \sum_{u \in \Gamma}(n - 2u) \ge n|\Gamma|/3.$$
Since $\log|\Gamma|/\log n \to 1$, the two estimates give the limit. $\square$

**7.11 Remark.** We can now give the maps of §0 directly. Fix a sufficiently large $n$ and a set $\Gamma$ as in the preceding proof. Let $r$ be the number of triples that pass all three tests. Enumerate these triples as $(i_u, j_u, k_u)$ for $u \in [r]$. Define $P, Q : \mathbf{C}^r \to M^n_n(\mathbf{C})$ by
$$P(x) = \sum_u x_u E_{j_u k_u}, \qquad Q(y) = \sum_u y_u E_{k_u i_u}.$$
Define $R : M^n_n(\mathbf{C}) \to \mathbf{C}^r$ by $R(B)_w = B_{j_w i_w}$ for $w \in [r]$. For $x, y \in \mathbf{C}^r$ and $u, v, w \in [r]$, the monomial $x_u y_v$ occurs in $R(P(x)Q(y))_w$ precisely if
$$k_u = k_v, \qquad j_u = j_w, \qquad i_v = i_w.$$
In that event $(i_w, j_w, k_u)$ passes all three tests because each of its pairs occurs in a surviving triple. It therefore survives. Each pair identifies just one surviving triple, so $u = v = w$. Conversely $x_w y_w$ occurs once. This is precisely the condition that failed in Remark 0.12.

**7.12 Corollary.** For $s$ as in Problem 0.4,
$$\lim_{r \to \infty} \frac{\log s(r)}{\log r} = \frac{1}{2}.$$

*Proof.* Put $d = s(r)$. Since $r \le d^2$, we have $d \to \infty$ as $r \to \infty$. For $d > 1$, minimality gives $r_{d-1} < r$, whence
$$\frac{\log r_{d-1}}{\log d} < \frac{\log r}{\log d} \le 2.$$
The lower bound tends to two by the theorem and $\log(d - 1)/\log d \to 1$. Taking reciprocals proves the assertion. $\square$

**7.13 Remark.** For a fixed normalized triangle with side lengths $a, b, c$ the limit for $r_n$ implies
$$\lim_{n \to \infty} \frac{(a + b + c)\log n}{\log r_n} = \frac{a + b + c}{2}.$$
Thus the bound of Remark 7.3 is asymptotically sharp.
