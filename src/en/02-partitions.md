# 2 What a partition detects

**2.1 Remark.** Throughout this section fix a field $k$, a finite set $S$ with at least two elements, a format $V$ over $k$ on $S$ and $T \in V^{\otimes}$. For $\emptyset \neq I \subseteq S$ write $V_I = (V|_I)^{\otimes}$, where $V|_I$ is the restriction of the mapping $V$ to $I$. Put $V_{\emptyset} = k$. The notation $V_{\{s\}} = V_s$ uses the singleton identification of §1.

**2.2 Definition (Cut).** A cut of $S$ is a partition into two nonempty sets $A, B$. A subset $I$ crosses the cut if $I \cap A$ and $I \cap B$ are both nonempty. We write $A \mid B$ when we wish to distinguish the two sides.

**2.3 Remark.** Fix a cut $A \mid B$. By regrouping we may regard $T$ as an element of $U \otimes W$, where $U = V_A$ and $W = V_B$. Suppose one wants to find the least subspace $W_0$ of $W$ for which $T$ belongs to $U \otimes W_0$. We regard this last space as a subspace of $U \otimes W$ by extending a basis of $W_0$ to one of $W$ and applying Theorem 1.9. Inclusion is independent of the extension since it is induced by the inclusion of $W_0$.

Each linear form $f \in U^* = \operatorname{Hom}_k(U, k)$ induces a linear map $U \otimes W \to W$ by $u \otimes w \mapsto f(u)w$. Existence follows from bilinearity in $u, w$. Its value on $T$ must lie in every candidate $W_0$. Do these values suffice?

**2.4 Definition (Flattening and cut rank).** Fix a cut $A \mid B$. Define the flattening map
$$C_A : V^{\otimes} \longrightarrow \operatorname{Hom}_k(V_A^*, V_B), \qquad T \longmapsto C_A(T),$$
where, with $U = V_A$ and $W = V_B$, the flattening of $T$ along $A$ is
$$C_A(T) : U^* \longrightarrow W, \qquad f \longmapsto (f \otimes 1_W)T,$$
using $k \otimes W = W$. Evaluation on a sum of simple tensors shows linearity in $f$. The cut rank $r_A(T)$ is the dimension of the image of $C_A(T)$.

**2.5 Proposition (The least supporting subspace).** Fix a cut $A \mid B$ and put $U = V_A$, $W = V_B$. The assignment $T \mapsto C_A(T)$ is a linear isomorphism
$$U \otimes W \longrightarrow \operatorname{Hom}_k(U^*, W).$$
For every $T \in U \otimes W$ and every subspace $W_0 \subseteq W$,
$$T \in U \otimes W_0 \iff \operatorname{im} C_A(T) \subseteq W_0.$$
In particular the image is the least such subspace under inclusion.

*Proof.* Choose a basis $(u_i)$ of $U$ with dual basis $(u_i^*)$. A linear map $L : U^* \to W$ determines the tensor $\sum_i u_i \otimes L(u_i^*)$. Its flattening agrees with $L$ on the dual basis. Conversely, for a simple tensor $u \otimes w$ this reconstruction gives $\sum_i u_i \otimes u_i^*(u)w = u \otimes w$. Linearity proves that the two assignments are inverse. The reconstruction belongs to $U \otimes W_0$ if the image lies in $W_0$, and the converse follows by contraction. $\square$

**2.6 Remark.** For a cut $A \mid B$ choose bases $(u_i)$ of $U = V_A$ and $(w_j)$ of $W = V_B$. Write $T = \sum_{i,j} t_{ij} u_i \otimes w_j$. In the matrix of $C_A(T)$ relative to the dual basis and $(w_j)$ the entry in row $j$, column $i$ is $t_{ij}$. Indeed the column indexed by $i$ is the coordinate column of $C_A(T)u_i^*$. Interchanging the sides transposes this matrix. Thus $r_A(T) = r_B(T)$, and both equal the least number of terms $u \otimes w$ needed in the grouped tensor. Indeed $m$ terms give image dimension at most $m$, and expansion in a basis of the image gives the reverse bound. This also explains why every cut rank bounds tensor rank from below.

**2.7 Proposition.** Fix a cut $A \mid B$ of $S$, a second $k$-format $W$ on $S$ and tensors $X \in V^{\otimes}$, $Y \in W^{\otimes}$. Then
$$X \preceq Y \ \Longrightarrow\ r_A(X) \le r_A(Y),$$
$$r_A(XY) = r_A(X)r_A(Y), \qquad r_A(X \oplus Y) = r_A(X) + r_A(Y).$$
If $Y = \prod_{\nu=1}^m D_{I_\nu}(d_\nu)$ with positive sizes, then
$$r_A(Y) = \prod_{\substack{1 \le \nu \le m \\ I_\nu \cap A \neq \emptyset,\ I_\nu \cap B \neq \emptyset}} d_\nu.$$

*Proof.* Suppose $X \preceq Y$. Let $F : W_A \to V_A$ and $G : W_B \to V_B$ be the tensor products on the two sides of the local maps witnessing this restriction. Then
$$C_A(X) = G C_A(Y) F^*, \qquad F^*(f) = f \circ F.$$
This follows on $u \otimes w$ from $f(Fu)Gw$ and hence holds by linearity. Composition cannot increase rank.

Now drop the restriction hypothesis. In product bases the flattening matrix for $XY$ has entries $x_{ij}y_{i'j'}$ in row $(i, i')$ and column $(j, j')$, where $x, y$ are the two flattening matrices. Its image is spanned by all tensor products of a column of $x$ with a column of $y$. Products of column-space bases form a basis of that image by Theorem 1.9. By Proposition 1.28 and the formula for the inclusions, the flattening of $X \oplus Y$ contains the two original matrices, with zero entries elsewhere. Since both sides are nonempty these blocks have disjoint row and column sets, so their ranks add.

For a diagonal whose reader set crosses the cut, the repeated basis words on each side are distinct basis vectors. After deleting zero rows and columns the matrix is $I_{d_\nu}$. A noncrossing diagonal is a nonzero simple tensor across the cut. Multiplication proves the formula, including the empty product one. $\square$

**2.8 Definition.** Let $(e_i)_{i \in I}$ be a basis of a finite-dimensional $k$-space $U$. For $T = \sum_i t_i e_i \in U$ the support of $T$ in this basis is $\{i \in I : t_i \neq 0\}$.

**2.9 Remark.** Fix a cut $A \mid B$ and a network $Y = \prod_{\nu=1}^m D_{I_\nu}(d_\nu)$. In §8 we shall need more than the rank of $C_A(Y)$. We need to locate square identity submatrices containing every nonzero entry between them.

In the product basis a label prescribes one common index at all its readers. Discard rows or columns whose indices disagree for readers of the same label on the same side. A remaining row specifies the labels confined to its side and the crossing labels. A column does the same on the other side. Their entry is one precisely when their crossing assignments agree, and zero otherwise. Fix one assignment for the labels confined to $A$ and one for those confined to $B$ and order the crossing assignments identically on both sides. The resulting block is $I_{r_A(Y)}$. Distinct pairs of fixed assignments give disjoint sets of cells, although the blocks can share rows or columns.

**2.10 Example.** Take $S = \{A, B, C\}$. On three copies of $k^d$, $d \ge 2$, use indices $0, \dots, d - 1$ and write $ijk$ for $e_i \otimes e_j \otimes e_k$. Put
$$U_d = \sum_{j=1}^{d-1} (0jj + j0j + jj0).$$
For the cut $\{A\} \mid \{B, C\}$ the images of $e_0^*$ and $e_j^*$ under the first flattening are, respectively, $\sum_{j>0} e_j \otimes e_j$ and $e_0 \otimes e_j + e_j \otimes e_0$ for $j > 0$. Their nonempty supports are disjoint. By symmetry every cut rank is $d$, as for $D_S(d)$. For example the terms $0jj$ sum to $e_0 \otimes \sum_{j=1}^{d-1} e_j \otimes e_j$, the image of $D_{BC}(d - 1)$ under the evident basis inclusions and $1 \mapsto e_0$ at $A$. The other two groups are its permutations. We shall separate the two tensors in §6.
