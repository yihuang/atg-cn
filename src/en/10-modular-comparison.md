# 10 Modular comparison

**10.1 Remark.** Consider a two-error decomposition $Y = Z + G + L$ with parameters $(b, q, \varepsilon)$. The constants $\alpha = \log(1 + 3\varepsilon)$ and $\beta = b/(q + b)$ arise from two different expansions. To see why both are needed, observe that $\|Z + G\|_F$ is controlled by $\|Y\|_F$, whereas $\|Z\|_F + \|G\|_F$ may be arbitrarily large. We must first isolate the terms containing many factors of $L$ without separating $Z$ from $G$.

**10.2 Proposition (Two tail estimates).** Let $Y = Z + G + L$ satisfy Definition 8.6 with parameters $(b, q, \varepsilon)$, and put $\alpha = \log(1 + 3\varepsilon)$. Fix an integer $n \ge 1$ and real numbers $0 \le \ell, u \le 1$. Write $B = Z + G$. In $(B + L)^{\otimes n}$ the sum of terms containing more than $\ell n$ factors of $L$ has norm at most
$$2^{-n(\ell - \alpha)}\|Y\|_F^n.$$
After expanding each remaining $B$, the sum of terms containing more than $un$ factors of $G$ has entries in $2^{\lceil n((q+b)u - b)\rceil}\mathbf{Z}$.

*Proof.* There are $\binom{n}{j}$ terms with $j$ copies of $L$, each of norm $\|B\|_F^{n-j}\|L\|_F^j$. For $j > \ell n$ the factor $2^{j - \ell n}$ is at least one. Inserting it allows us to sum the full binomial expansion,
$$\sum_{j > \ell n} \binom{n}{j} \|B\|_F^{n-j}\|L\|_F^j \le 2^{-\ell n}\bigl(\|B\|_F + 2\|L\|_F\bigr)^n \le 2^{-\ell n}(1 + 3\varepsilon)^n\|Y\|_F^n.$$
The last inequality follows from $B = Y - L$. For the second assertion, $j$ factors of $G$ give exponent at least $qj - b(n - j)$ since all other entries lie in $2^{-b}\mathbf{Z}$. Addition preserves the resulting common divisibility. $\square$

**10.3 Remark.** In Proposition 10.2 the first bound decays relative to $\|Y\|_F^n$ when $\ell > \alpha$. The exponent in the second grows linearly when $u > \beta = b/(q + b)$. Both choices are possible with $\ell + u < 1$ precisely when $\theta = 1 - \alpha - \beta > 0$. Make such a choice and discard both tails. Each surviving term has at least $(1 - \ell - u)n$ factors of $Z$. For prescribed relative frequencies $p$ of the three letters there are at most $2^{nh(p)}$ words, since under independent draws of probabilities $p$ each such word has probability $2^{-nh(p)}$.

**10.4 Remark (An order with prescribed precision).** A fixed exponent of decay is insufficient under composition. If the next linear map multiplies an entry by $2^{an}$ it can erase an error exponent of size $an$. Similarly a denominator $2^{an}$ can erase that much divisibility. The inner approximation must therefore allow its rate to be chosen after the outer maps have been fixed.

**10.5 Definition (Modular comparison).** A dyadic rational is an element of $\mathbf{Z}[1/2] = \{m/2^j : m \in \mathbf{Z},\ j \ge 0\}$. Call a tensor or linear map dyadic if its coordinates or matrix entries in the specified bases are dyadic.

Let $V, W$ be complex formats on $S$. For dyadic $X \in V^{\otimes}$ and $Y \in W^{\otimes}$ write $X \preceq_M Y$ if for every real $\delta > 0$ and integer $c > 0$ there exist $C \ge 0$ and an integer $n_0 \ge 1$ with the following property. For every integer $n \ge n_0$ there are an integer $1 \le m \le 2^{\delta n}$, a family of dyadic maps
$$A_s : \bigoplus_{j=1}^m W_s^{\otimes n} \longrightarrow V_s^{\otimes n} \qquad (s \in S)$$
and tensors $G_n, L_n \in (V^{\otimes n})^{\otimes}$ satisfying
$$X^{\otimes n} = A^{\otimes}\left(\bigoplus_{j=1}^m Y^{\otimes n}\right) + G_n + L_n.$$
Each matrix entry of each $A_s$ has absolute value and reduced denominator at most $2^{Cn}$. For each coordinate $i$ one has $(G_n)_i \in 2^{cn}\mathbf{Z}$ and $|(L_n)_i| \le 2^{-cn}$.

**10.6 Proposition.** Let $U, V, W$ be complex formats on $S$ with fixed bases. For dyadic $X \in U^{\otimes}$, $Y \in V^{\otimes}$, $Z \in W^{\otimes}$, the relations $X \preceq_M Y$ and $Y \preceq_M Z$ imply $X \preceq_M Z$.

*Proof.* Fix $\delta > 0$ and a positive integer $c$. Given $X \preceq_M Y \preceq_M Z$, choose the outer comparison at $(\delta/2, c + 1)$. Fix its bound $C$ and write $k$ for the number of sites. With $m$ outer copies there are at most $m\prod_{s\in S}(\dim V_s)^n$ potentially nonzero input coordinates in the direct sum of $m$ copies of an inner error, by the inclusions of Definition 1.24. Thus each output entry sums at most $2^{An}$ products, where $A = \delta/2 + \sum_s\log\max(1, \dim V_s)$. Each product includes $k$ map entries.

The loss in divisibility exponent is at most $kCn$ because denominators are powers of two. The amplification of absolute value is at most $2^{(A+kC)n}$. Choose inner parameters $\delta/2$ and an integer greater than $c + 1 + A + kC$. The two norm errors now sum to at most $2^{-cn}$ entrywise. Both divisible errors lie in $2^{cn}\mathbf{Z}$.

Let $A_s$ be the outer map with $m$ copies and $B_s$ the inner map with $m'$ copies. Apply $A_s \circ (\bigoplus_{j=1}^m B_s)$ at site $s$. Its domain has $mm' \le 2^{\delta n}$ copies. Each entry is a sum of exponentially many products of two entries, so its absolute value is at most exponential in $n$. All denominators divide a common power of two with exponent $O(n)$. The denominator of the sum divides that same power of two. Both comparisons hold once $n$ exceeds their two thresholds. $\square$

**10.7 Remark (Why a boundary occurs).** The two tail estimates at fixed thresholds supply fixed rates. Could a construction involving many internal indices give the arbitrarily high rates in modular comparison? Taking a further ordinary power multiplies the number of free indices and the available exponent by the same factor. Fix integers $d \ge 2$ and $m \ge 1$. Suppose instead we prescribe only the incoming boundary of an $m \times m$ square array. At each cell with incoming residues $u, v$ from west and south put $-u - v$ modulo $d$ on both outgoing edges. Ordering cells by increasing sum of coordinates gives a unique completion by induction. There are $d^{2m}$ possible incoming boundaries for $m^2$ cells. Thus an estimate exponential in the area would have arbitrarily large rate per boundary coordinate.

More generally let $\emptyset \neq I \subset \mathbf{Z}^k$ be finite, let $C \subset \mathbf{Z}^k$ be finite and prescribe the values of $a : \mathbf{Z}^k \to \mathbf{Z}/d\mathbf{Z}$ outside $C$. At a point $y$ consider the equation
$$\sum_{x \in I} a(y - x) = 0$$
in $\mathbf{Z}/d\mathbf{Z}$. Choose $g \in \mathbf{R}^k$ outside the finitely many hyperplanes $g \cdot (x - x') = 0$ for distinct $x, x' \in I$, so the numbers $g \cdot x$ are distinct, and let $x^*$ maximize this scalar product. Impose just the equations at $y = c + x^*$ for $c \in C$. Each contains $a(c)$ with coefficient one. Every other argument $c + x^* - x$ has larger scalar product with $g$. Descending order gives existence and uniqueness.

**10.8 Remark.** To estimate a contraction of arrays, regard the incoming indices as column indices and the outgoing ones as row indices. Joining two corresponding groups of indices and summing over their common values is then matrix multiplication.

Two matrices with the same column lengths can act very differently on a fixed vector. The rows $(1, 1)$ and $(1, -1)$ have identical column lengths, yet their values at $(1, 1)$ are two and zero. The following averaging removes their cross terms.

**10.9 Definition.** For a positive integer $d$, a uniform signed permutation of $\mathbf{C}^d$ is a matrix $U$ with $Ue_i = \epsilon_i e_{\pi(i)}$, where $\pi$ is uniform on the permutations of $[d]$ and the signs are independent of it and of one another, each taking $1, -1$ with equal probabilities.

**10.10 Lemma.** Let $d, e \ge 1$ and $x \in \mathbf{C}^d$. For a linear map $V : \mathbf{C}^d \to \mathbf{C}^e$ and a uniformly random signed permutation matrix $U$,
$$\mathbf{E}\|VUx\|_2^2 = d^{-1}\|V\|_F^2\|x\|_2^2.$$

*Proof.* Average $U^*V^*VU$ first over the independent signs. For $i \neq j$ the $(i, j)$ entry contains the factor $\epsilon_i\epsilon_j$ of mean zero. The diagonal entries contain $\epsilon_i^2 = 1$. Permutations average the diagonal to its mean, $\|V\|_F^2/d$. Evaluate the quadratic form. $\square$

**10.11 Remark.** For a map sending each basis vector to a basis vector this factor is one, even if several images coincide. The identity explains the relevance of signs when composing many such maps. The boundary count and this identity alone give no comparison of planar spectral values. In particular these calculations do not prove Hypothesis 9.7. The applications below invoke that inequality explicitly.
