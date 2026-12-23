# 6 Transport, copying and entropy

**6.1 Remark.** From now on take $k = \mathbf{C}$ unless another field is specified. A spectral point is attached to a fixed set of sites. To compare two placements of the same tensor we need to know how these choices are related. Even adjoining a site with local space $\mathbf{C}$ changes the set on which the spectral point is defined.

**6.2 Definition (Compatible planar family).** Let $I$ be a nonempty finite set, $V$ a complex format on $I$, $T \in V^{\otimes}$ and $x : I \to \mathbf{R}^2$ a placement. Put $S = x(I)$. At $z \in S$ group the spaces $V_i$ with $x_i = z$ into their tensor product. Write $T_x$ for the resulting tensor on $S$. An unused site is a factor $\mathbf{C}$ with distinguished vector $1$ adjoined to the tensor.

A compatible planar family assigns a value $H(T; x) \in \mathbf{R} \cup \{-\infty\}$ to all such pairs as follows.
1. For each finite $S \subset \mathbf{R}^2$ of size at least two there is a spectral point $\phi_S$ such that $H(T; x) = \Delta(S) \log \phi_S(T_x)$ whenever $x(I) = S$.
2. A nonzero tensor at a single point has value zero. The zero tensor always has value $-\infty$. Inserting or deleting an unused site preserves the value whenever the remaining set is nonempty.
3. For fixed $T \neq 0$, placements $x, y$ on $I$ and $0 \le t \le 1$,
$$H(T; (1-t)x + ty) \le (1-t)H(T; x) + tH(T; y).$$
The combinations are taken pointwise. For every Euclidean isometry $g$ and scalar $a > 0$ one has $H(T; g \circ x) = H(T; x)$ and $H(T; ax) = aH(T; x)$.

We abbreviate $H(T; x)$ to $H(T)$ for fixed positions. When the sites themselves are distinct points, the placement is the inclusion unless otherwise specified.

**6.3 External hypothesis (Planar existence, EG, Thms. 1.1 and 5.3).** The class of compatible planar families is nonempty.

**6.4 Remark.** For the rest of this section assume Hypothesis 6.3 and fix a compatible planar family $H$. A local restriction before grouping is still a restriction after grouping. At each point take the tensor product of the maps of all sites placed there. Thus $H$ is monotone under restriction at a fixed placement. Regrouping a product gives the product of the regrouped tensors up to local factor permutations, so $H$ adds on products of nonzero tensors by the product law or the one-point rule. For a finite set $I$ of distinct points and an integer $d \ge 1$ one has $\phi_I(D_I(d)) = d$ when $|I| \ge 2$, by the direct sum law.

It follows by deleting unused sites that
$$H(D_I(d)) = \Delta(I) \log d, \qquad H(Y) = w(Y)$$
for every network. For coincident readers, repeated basis vectors at one site can be compressed to one copy and expanded back by linear maps on the indicated basis.

**6.5 Proposition (Transport).** Let $x, y : I \to \mathbf{R}^2$ be placements, $V$ a complex format on $I$ and $0 \neq T \in V^{\otimes}$. Write $d_i = \dim V_i$. Then
$$|H(T; y) - H(T; x)| \le \sum_{i \in I} |x_i - y_i| \log d_i.$$

*Proof.* Suppose only site $i$ changes position, from $p$ to $q \neq p$. Adjoin unused sites if necessary and take the product with $D_{\{p,q\}}(d_i)$. Choose a basis $(e_j)$ of $V_i$ and denote the wire basis by $(f_j)$. At $p$ contract $e_j \otimes f_k$ to $\mathbf{1}_{j=k}$. At $q$ send $f_k$ to $e_k$. All other factors carry identity maps. For each $j$ the resulting vector at $q$ is $\sum_k \mathbf{1}_{j=k} e_k = e_j$, so the image is $T_y$. Hence
$$H(T; y) \le H(T; x) + |p - q| \log d_i.$$
Interchange $p, q$ and apply the triangle inequality along a sequence of single-site changes. $\square$

**6.6 Remark.** Transport moves a whole local vector space. Suppose instead that a decomposition $T = \sum_h T_h$ is given, and one wants a new factor $\widetilde{e}_h$ attached to each term. When can a single local linear map do this? It suffices that the summands at that site belong to mutually complementary subspaces. Projection onto these subspaces then distinguishes the summands.

**6.7 Definition (Readable label and copying).** Let $S \subset \mathbf{R}^2$ be finite and nonempty and $V$ a complex format on $S$. Fix $\emptyset \neq A \subseteq S$ and an integer $q \ge 1$. Choose internal direct sums $V_s = \bigoplus_{h=0}^{q-1} V_{s,h}$ for $s \in A$. Define subformats $V^{[h]}$ by $V^{[h]}_s = V_{s,h}$ on $A$ and $V^{[h]}_s = V_s$ elsewhere. Via the induced inclusions put
$$E = \bigoplus_{h=0}^{q-1} (V^{[h]})^{\otimes} \subseteq V^{\otimes}.$$
The sum here is an internal direct sum of subspaces of $V^{\otimes}$ in the ordinary vector space sense. Projection onto $V_{s,h}$ at any fixed $s \in A$ recovers the $h$th summand, proving directness. The chosen decompositions define a label readable on $A$ for $T \in V^{\otimes}$ if $T \in E$.

For a finite $B \subset \mathbf{R}^2$ extend $V$ to $S \cup B$ by unused factors. Let $L_s = \mathbf{C}^q$ on $B$ and $L_s = \mathbf{C}$ elsewhere. Define $\ell_h \in L^{\otimes}$ as the simple tensor with vector $e_h$ on $B$ and $1$ elsewhere. The copying map is the linear map
$$E \longrightarrow (V \otimes L)^{\otimes}, \qquad T = \sum_h T_h \longmapsto T^+ = \sum_h T_h \ell_h,$$
where $T_h \in (V^{[h]})^{\otimes}$. The products on the right are those of Definition 1.21.

**6.8 Lemma.** Fix $S, V, A, q$ and a tensor $T \in E$ as in Definition 6.7. Extend the tensors by unused factors to the union of the sites in each comparison. For $s \in A$, copying the label to $\{s\}$ gives $T^+ \sim T$. For $z \notin A$, copying to $\{z\}$ gives $T^+ \preceq T D_{A \cup \{z\}}(q)$.

*Proof.* Let $\pi_{s,h}$ denote the projection onto $V_{s,h}$ along the other summands. At $s \in A$ apply $v \mapsto \sum_h \pi_{s,h}(v) \otimes e_h$. The map $v \otimes e_h \mapsto v$ reverses this operation on its image. For $z \notin A$ use $v \otimes e_h \mapsto \pi_{s,h}(v)$ at every $s \in A$, leaving the factor at $z$ unchanged. Only terms with matching indices survive, each with its original coefficient. $\square$

**6.9 Remark.** For a nonzero $T$ with a label of size $q$ readable on $A$, and $z \notin A$, let $T^+$ denote the copy at $z$. The second restriction gives $H(T^+) - H(T) \le \Delta(A \cup \{z\}) \log q$ for $T \neq 0$. To decrease the bound by $\Delta(A) \log q$, we shall construct a tensor with an additional factor $D_A(q)$ and estimate its value by passing to powers.

**6.10 Theorem (Copying).** Fix data $S, V, A, q, E$ as in Definition 6.7. For every finite $B \subset \mathbf{R}^2$ and $0 \neq T \in E$, let $T^+$ be the result of copying to $B$. Then
$$0 \le H(T^+) - H(T) \le \bigl(\Delta(A \cup B) - \Delta(A)\bigr) \log q.$$

*Proof.* At every new factor the linear form taking every $e_h$ to one recovers $T$ from $T^+$. This proves the lower bound. Readers already in $A$ do not change $H$ by the lemma. After adding one new reader the enlarged tensor has a readable label on the enlarged set. Thus the successive differences of widths telescope, and it suffices to prove the upper bound for $B = \{z\}$ with $z \notin A$.

For $|A| = 1$ adjoin $D_{A \cup \{z\}}(q)$ and project at the old site onto equality with the block number, retaining the original vector. Since a point has width zero this proves the desired bound for $|A| = 1$. Otherwise enumerate $A$ by $[r]$, $r \ge 2$. To obtain $T^+ D_A(q)$ we need two conditions. The new index $g$ at $z$ must equal the old label $h$, and the indices $v_1, \dots, v_r$ of the additional diagonal must all agree, independently of $h$. First adjoin at each of these sites a vector $\sum_{j=0}^{q-1} e_j$ by the linear map $u \mapsto u \otimes \sum_j e_j$. Now each index ranges independently from $0$ to $q-1$. We can impose one equation by interpolation. We choose it so that the two remaining tests become sums of local weights. Apply Proposition 3.7 on $A \cup \{z\}$ with exponents
$$q - 1 - h + (r - 1)v_1, \qquad q - 1 - v_j \quad (2 \le j \le r), \qquad g.$$
The first exponent depends only on the block and index at site $1$, and the others each depend on a single local index. Their upper bounds sum to $2r(q-1)$. With a label of size $L = 2r(q-1) + 1$ on $A \cup \{z\}$, extraction at degree $r(q-1)$ leaves precisely
$$g = h + \sum_{j=2}^r v_j - (r-1)v_1.$$
On these entries the quantity
$$(g-h)^2 = g^2 + \bigl(2(r-1)h v_1 - h^2\bigr) - \sum_{j=2}^r 2h v_j$$
is a sum of local integers. Corollary 5.13 applies, since each $h$ is available in the block decomposition at every old site. Retain the zero-weight entries. This cannot increase $H$ because asymptotic restriction is monotone for each spectral point. Thus $g = h$.

Now $\sum_{j=2}^r v_j = (r-1)v_1$. On this support
$$\sum_{j=2}^r (v_j - v_1)^2 = \sum_{j=2}^r v_j^2 - (r-1)v_1^2.$$
Repeat the operation. The common value of all $v_i$ is free, independently of $h$. The resulting tensor is $T^+ D_A(q)$, so
$$H(T^+) + \Delta(A) \log q \le H(T) + \Delta(A \cup \{z\}) \log L.$$
For $T^{\otimes m}$ the block labels are words of length $m$ on $q$ letters. Numbering these words from zero gives a label of size $q^m$, and copying it gives $(T^+)^{\otimes m}$ up to reordering. Thus the preceding inequality holds with $H(T), H(T^+)$ multiplied by $m$ and $q$ replaced throughout by $q^m$. Divide by $m$ and use
$$m^{-1} \log \bigl(2r(q^m - 1) + 1\bigr) \to \log q. \quad \square$$

**6.11 Corollary.** If $B \subseteq \operatorname{conv}(A)$ in Theorem 6.10, then $H(T^+) = H(T)$. For $A \cap B \neq \emptyset$,
$$\Delta(A \cup B) + \Delta(A \cap B) \le \Delta(A) + \Delta(B).$$

*Proof.* For $B \subseteq \operatorname{conv}(A)$ every projected extremum of $A \cup B$ equals the corresponding extremum of $A$, so the upper bound is zero. For the second take $T = D_A(2)$, regarded as readable on $A \cap B$, and copy to $B \setminus A$. The inequality becomes
$$\Delta(A \cup B) - \Delta(A) \le \Delta(B) - \Delta(A \cap B). \quad \square$$

**6.12 Remark (What does the old label contribute?).** For a label readable on $A$ as in Definition 6.7, when $A = S$ the decomposition is a direct sum. For $A \subsetneq S$, consider a power and retain precisely the words with given multiplicities. All corresponding products then differ only by permutations. To implement the permutations locally one needs the word index at each factor. The preceding theorem bounds the increase in $H$ on adjoining this index.

**6.13 Definition (Entropy).** Let $q \ge 1$ be an integer. A probability vector of length $q$ is a vector $p \in \mathbf{R}^q$ with $p_j \ge 0$ for each $j$ and $\sum_j p_j = 1$. Its Shannon entropy in bits is
$$h(p) = -\sum_{j : p_j > 0} p_j \log p_j.$$

**6.14 Theorem (Readable entropy).** Fix $S, V, A, E$ as in Definition 6.7 and renumber the blocks from $1$ to $q$. Let $T = \sum_{j=1}^q T_j$ have a label readable on $A$ with each $T_j \neq 0$. For every probability vector $p$ of length $q$,
$$H(T) \ge \sum_j p_j H(T_j) + \Delta(A) h(p).$$

*Proof.* First take rational $p$ and multiples $n$ of a common denominator. Project one reader onto words in which letter $j$ occurs $n p_j$ times. All readers agree, so there are
$$L = \frac{n!}{\prod_j (n p_j)!}$$
words. At the other readers we may restrict to the direct sum of the corresponding word spaces and include them back without changing the value. Thus the retained tensor has a label of size $L$ readable on $A$. Copy the word to the remaining sites. Each site can now reorder the factors by a permutation depending on the word and keep its record. More explicitly, in the block indexed by a word $\omega$, permute its factors into increasing letter order, preserving the order within each letter. The products in all blocks then agree. The local permutations have inverses in each block, so the result is equivalent to
$$D_S(L) \prod_{j : p_j > 0} T_j^{\otimes n p_j}.$$
By Theorem 6.10,
$$\Delta(S) \log L + n\sum_j p_j H(T_j) \le nH(T) + (\Delta(S) - \Delta(A)) \log L.$$
Integrating the increasing function $\log x$ on successive unit intervals gives
$$\log m! = m\log m - m/\ln 2 + O(\log(m+1)) \quad (m \ge 1).$$
Hence $\log L = n h(p) + O(q\log(n+1))$. Divide by $n$, pass to the limit and use continuity on the closed simplex. $\square$

**6.15 Corollary.** Let $T_1, \dots, T_q$ and $A$ satisfy the assumptions of Theorem 6.14. If $a = \Delta(A) > 0$, then
$$\max_p \left(\sum_j p_j H(T_j) + a h(p)\right) = a \log \sum_j 2^{H(T_j)/a},$$
where $p$ ranges over probability vectors of length $q$.

*Proof.* Normalize $2^{H(T_j)/a}$ to probabilities $r_j$. The difference from the proposed bound at $p$ is $a \sum_{p_j > 0} p_j \log(p_j/r_j) \ge 0$ by $\ln x \le x - 1$ applied to $r_j/p_j$. Equality holds at $r$. $\square$

**6.16 Remark (Separation).** Place the sites $S$ of Example 2.10 at the vertices of an equilateral triangle of side one. Each of the three summands of $U_d$ is a restriction of a wire of size $d - 1$, so its value is at most $\log(d - 1)$. Since $\Delta(S) = 3/2$, Proposition 5.4 gives
$$H(U_d) \le \log(d - 1) + \frac{3}{2}\log 3, \qquad H(D_S(d)) = \frac{3}{2}\log d.$$
At $d = 64$ the first bound is less than $9$. Thus $D_S(64) \not\lesssim U_{64}$ despite equality at every cut.
