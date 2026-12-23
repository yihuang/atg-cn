# 1 Tensors and local maps

**1.1 Definition (Format).** Let $k$ be a field and let $S$ be a nonempty finite set. Denote by $V_k$ the class of finite-dimensional vector spaces over $k$, including the zero space. A format over $k$ on $S$, or a $k$-format on $S$, is a mapping
$$V : S \longrightarrow V_k.$$
If $k$ is understood from context, we say simply a format on $S$. For $s \in S$ put $V_s = V(s)$. We call $s$ a site and $V_s$ the local space at $s$.

**1.2 Definition (Cartesian product and coordinate replacement).** Let $V$ be a $k$-format on $S$. Write
$$V^{\times} := \prod_{s \in S} V_s.$$
For $v \in V^{\times}$, $a \in S$ and $x \in V_a$, define $v[a:x] \in V^{\times}$ by
$$(v[a:x])_s = \begin{cases} x & s = a, \\ v_s & s \neq a. \end{cases}$$

**1.3 Definition (Multilinearity).** Let $V$ be a $k$-format on $S$ and $W$ a $k$-vector space. A mapping $f : V^{\times} \to W$ is multilinear if for every $v \in V^{\times}$ and every $a \in S$ the mapping
$$V_a \longrightarrow W, \qquad x \longmapsto f(v[a:x])$$
is linear.

**1.4 Remark.** Let $V$ be a $k$-format on $S$. Suppose we wish to study multilinear maps on $V^{\times}$ by means of linear maps. The componentwise vector space operations on $V^{\times}$ do not suffice. For instance, multiplication $k \times k \to k$ is bilinear. It vanishes at $(1, 0)$ and $(0, 1)$ and takes the value one at their sum.

We seek a vector space $E$ and a single map $\tau : V^{\times} \to E$ such that, for every $k$-vector space $W$, composition with $\tau$ gives a bijection from the linear maps $E \to W$ onto the multilinear maps $V^{\times} \to W$. Taking $W = E$ and composing with the identity shows that $\tau$ must itself be multilinear.

**1.5 Definition (Tensor product).** Let $V$ be a $k$-format on $S$. A tensor product of $V$ over $k$ is a pair $(E, \tau)$ consisting of a $k$-vector space $E$ and a multilinear mapping $\tau : V^{\times} \to E$ with the following property. For every $k$-vector space $W$ and every multilinear mapping $f : V^{\times} \to W$, there exists exactly one linear mapping $\tilde f : E \to W$ such that
$$\tilde f(\tau(v)) = f(v) \qquad (v \in V^{\times}).$$
This condition is called the universal property of the tensor product.

**1.6 Theorem.** For every $k$-format $V$ on $S$ a tensor product of $V$ exists. If $(E, \tau)$ and $(E', \tau')$ are two tensor products of $V$, there is exactly one linear isomorphism $u : E \to E'$ such that $u \circ \tau = \tau'$.

*Proof.* Let $F$ be the space of all functions $V^{\times} \to k$ with finite support. For $v \in V^{\times}$ let $[v]$ be the characteristic function of the singleton $\{v\}$. These functions form a basis of $F$, since every $c \in F$ is the finite sum $\sum_{v \in V^{\times}} c(v)[v]$ and evaluation at $v$ recovers its coefficient.

Let $R$ be the subspace of $F$ spanned by all elements
$$[v[a:\lambda x + \mu y]] - \lambda[v[a:x]] - \mu[v[a:y]],$$
where $v \in V^{\times}$, $a \in S$, $x, y \in V_a$ and $\lambda, \mu \in k$. Put $E = F/R$ and $\tau(v) = [v] + R$. The defining relations make $\tau$ multilinear.

Given a $k$-space $W$ and a multilinear map $f : V^{\times} \to W$, let $L : F \to W$ be the linear map taking $[v]$ to $f(v)$. By multilinearity $L$ vanishes on each generator of $R$. Thus the rule $\tilde f(c + R) = L(c)$ is well defined and linear. It has the required values, which determine it since the $\tau(v)$ span $E$.

For uniqueness apply the universal property of $(E, \tau)$ to $\tau'$ and that of $(E', \tau')$ to $\tau$. We obtain linear maps $u : E \to E'$ and $w : E' \to E$ with $u\tau = \tau'$ and $w\tau' = \tau$. Now $(wu) \circ \tau = \tau = 1_E \circ \tau$. Uniqueness gives $wu = 1_E$ and similarly $uw = 1_{E'}$. $\square$

**1.7 Definition (Tensor space).** Let $V$ be a $k$-format on $S$. The tensor space of $V$ is the vector space
$$V^{\otimes} := \bigotimes_{s \in S} V_s$$
constructed in Theorem 1.6. A tensor of format $V$ is an element of $V^{\otimes}$. Write
$$\tau_V : V^{\times} \longrightarrow V^{\otimes}, \qquad (v_s)_{s \in S} \longmapsto \bigotimes_{s \in S} v_s$$
for the canonical multilinear map. A tensor $T \in V^{\otimes}$ is simple if $T \in \operatorname{im} \tau_V$. We call the factor indexed by $s$ the leg at $s$.

**1.8 Remark.** For finite-dimensional $k$-spaces $U, W$ and vectors $u \in U$, $w \in W$ we write $U \otimes_k W$ and $u \otimes w$, usually suppressing $k$. The relation
$$(\lambda u) \otimes w = u \otimes (\lambda w)$$
follows by evaluating both sides as $\lambda(u \otimes w)$. In particular, the factors of a simple tensor need not be uniquely determined. For an arbitrary format $V$, if some $V_s = 0$, multilinearity makes every simple tensor zero, and hence the whole tensor product is zero.

**1.9 Theorem (Coordinates).** Let $V$ be a $k$-format on $S$. For each $s \in S$ let $(e_{s,j})_{j \in [d_s]}$ be a basis of $V_s$, where $d_s = \dim_k V_s$ and $[0] = \emptyset$. Set $I = \prod_{s \in S}[d_s]$. Then
$$e_i = \bigotimes_{s \in S} e_{s,i_s} \qquad (i \in I)$$
form a basis of $V^{\otimes}$. In particular the dimension of $V^{\otimes}$ is $\prod_s d_s$.

*Proof.* Let $e^*_{s,j}$ be the coordinate form taking value one on $e_{s,j}$ and zero on the other basis vectors. Fix $v \in V^{\times}$. Expanding each $v_s$ in its basis and using multilinearity gives
$$\bigotimes_s v_s = \sum_{i \in I} \left(\prod_s e^*_{s,i_s}(v_s)\right) e_i.$$
The simple tensors span by construction. To prove independence fix $j \in I$. The function $v \mapsto \prod_s e^*_{s,j_s}(v_s)$ is multilinear, so it induces a linear form on the tensor product. Its value at $e_i$ is one if $i = j$ and zero otherwise. Applying these forms to a linear relation gives zero for each coefficient. $\square$

**1.10 Example.** For a format $V$ choose local bases and form $(e_i)_{i \in I}$ as in Theorem 1.9. For $T \in V^{\otimes}$ its coefficients in this basis are the unique scalars $T_i$ such that $T = \sum_{i \in I} T_i e_i$. For example $e_1 \otimes e_1 + e_2 \otimes e_2$ in $k^2 \otimes k^2$ is represented by $I_2$. It is not simple, since the matrix of $u \otimes v$ has entries $u_i v_j$ and all its columns belong to the span of $u$.

**1.11 Proposition (Regrouping factors).** Let $V$ be a $k$-format on $S$ and let $\mathcal{B}$ be a partition of $S$ into nonempty sets. There is a unique linear isomorphism
$$V^{\otimes} \longrightarrow \bigotimes_{B \in \mathcal{B}} \left(\bigotimes_{s \in B} V_s\right)$$
taking $\bigotimes_s v_s$ to $\bigotimes_B (\bigotimes_{s \in B} v_s)$ for every $v \in V^{\times}$.

*Proof.* The latter expression is multilinear in the original variables, and the induced map carries the basis of Theorem 1.9 bijectively onto the corresponding grouped basis. The map is unique since the simple tensors span the domain. $\square$

**1.12 Remark.** For a bijection $\sigma : S \to S'$ and a format $V$ on $S$, set $W_t = V_{\sigma^{-1}(t)}$ for $t \in S'$. The same argument gives the isomorphism $V^{\otimes} \to W^{\otimes}$ sending $\tau_V(v)$ to $\tau_W(v \circ \sigma^{-1})$ for every $v \in V^{\times}$. These maps are independent of the bases used to prove invertibility, since their values on all simple tensors specify them uniquely. We use them to identify the spaces. For a singleton we identify the product with its sole factor, and by convention the empty product of spaces is $k$ with distinguished vector $1$.

**1.13 Definition (Local maps).** Let $V, W$ be $k$-formats on $S$. A family of local maps from $V$ to $W$ is an element
$$A = (A_s)_{s \in S} \in \prod_{s \in S} \operatorname{Hom}_k(V_s, W_s).$$
Define the Cartesian product of the maps $A_s$ by
$$A^{\times} : V^{\times} \longrightarrow W^{\times}, \qquad (v_s)_{s \in S} \longmapsto (A_s(v_s))_{s \in S}.$$
For a third format $U$ and a family $B$ from $W$ to $U$, define $BA = (B_s \circ A_s)_{s \in S}$. Put $1_V = (1_{V_s})_{s \in S}$, with $1_{V_s}$ the identity map of $V_s$.

**1.14 Proposition (Induced maps).** Let $V, W$ be $k$-formats on $S$ and $A$ a family of local maps from $V$ to $W$. There is exactly one linear map $A^{\otimes} : V^{\otimes} \to W^{\otimes}$ for which the diagram
$$\begin{array}{ccc} V^{\times} & \xrightarrow{\ \tau_V\ } & V^{\otimes} \\ {\scriptstyle A^{\times}}\Big\downarrow & & \Big\downarrow{\scriptstyle A^{\otimes}} \\ W^{\times} & \xrightarrow[\ \tau_W\ ]{} & W^{\otimes} \end{array}$$
commutes, that is, $A^{\otimes} \circ \tau_V = \tau_W \circ A^{\times}$.

*Proof.* Fix $v \in V^{\times}$ and $a \in S$. For each $x \in V_a$ we have
$$A^{\times}(v[a:x]) = (A^{\times}(v))[a:A_a(x)].$$
Thus $x \mapsto \tau_W(A^{\times}(v[a:x]))$ is the composite of $A_a$ with the linear map $y \mapsto \tau_W((A^{\times}(v))[a:y])$ on $W_a$. Hence $\tau_W \circ A^{\times}$ is multilinear. The assertion follows from the universal property of $\tau_V$. $\square$

**1.15 Corollary.** Let $V, W, U$ be $k$-formats on $S$, and let $A$ and $B$ be families of local maps from $V$ to $W$ and from $W$ to $U$, respectively. Then
$$(1_V)^{\otimes} = 1_{V^{\otimes}}, \qquad (BA)^{\otimes} = B^{\otimes} \circ A^{\otimes}.$$
*Proof.* The identity on $V^{\otimes}$ makes the square commute for $1_V$. Since $(BA)^{\times} = B^{\times} \circ A^{\times}$ by evaluation at each coordinate,
$$(B^{\otimes} \circ A^{\otimes}) \circ \tau_V = B^{\otimes} \circ \tau_W \circ A^{\times} = \tau_U \circ (BA)^{\times}.$$
Both conclusions follow by uniqueness in Proposition 1.14. $\square$

**1.16 Definition (Restriction).** Let $V, W$ be $k$-formats on $S$, $X \in V^{\otimes}$ and $Y \in W^{\otimes}$. We call $X$ a restriction of $Y$, written $X \preceq Y$, if
$$\exists A \in \prod_{s \in S} \operatorname{Hom}_k(W_s, V_s) \quad X = A^{\otimes}(Y).$$
Write $X \sim Y$ if both $X \preceq Y$ and $Y \preceq X$.

**1.17 Proposition.** Fix a field $k$ and a finite nonempty $S$. Among tensors in the spaces $V^{\otimes}$ of $k$-formats $V$ on $S$, with each ambient format specified, $\preceq$ is a preorder and $\sim$ is an equivalence relation.

*Proof.* The identity on each local space witnesses $X \preceq X$. If $X \preceq Y$ and $Y \preceq Z$, Corollary 1.15 gives $X \preceq Z$ by composition at each site. Thus $\preceq$ is reflexive and transitive. The relation $\sim$ inherits these properties and is symmetric by definition. $\square$

**1.18 Definition (Addition and scalar multiplication).** Let $V$ be a $k$-format on $S$. In the construction of Theorem 1.6 write $V^{\otimes} = F/R$. Define
$$+ : V^{\otimes} \times V^{\otimes} \longrightarrow V^{\otimes}, \qquad (f + R, g + R) \longmapsto (f + g) + R,$$
$$k \times V^{\otimes} \longrightarrow V^{\otimes}, \qquad (\lambda, f + R) \longmapsto \lambda f + R.$$
We write $X + Y$ and $\lambda X$ for the respective values.

**1.19 Remark.** For the presentation $V^{\otimes} = F/R$ of Definition 1.18, take $f, f', g, g' \in F$ and $\lambda \in k$. If $f' - f, g' - g \in R$, then $(f' + g') - (f + g) \in R$ and $\lambda(f' - f) \in R$ because $R$ is a subspace. Thus both rules are independent of the representatives. They are precisely the vector space operations on the quotient. For $X, Y \in V^{\otimes}$ and any index $i$ of a fixed product basis,
$$(X + Y)_i = X_i + Y_i \quad \text{and} \quad (\lambda X)_i = \lambda X_i.$$

**1.20 Definition (Product and direct sum of formats).** For $k$-spaces $E, F$ write $E \oplus F$ for $E \times F$ with componentwise addition and scalar multiplication. Let $V, W$ be $k$-formats on $S$. Define the formats $V \otimes W$ and $V \oplus W$ on $S$ by
$$(V \otimes W)_s = V_s \otimes_k W_s, \qquad (V \oplus W)_s = V_s \oplus W_s \qquad (s \in S).$$
Let $V', W'$ be $k$-formats on $S$. For families of local maps $A$ from $V$ to $V'$ and $B$ from $W$ to $W'$, define for $s \in S$, $v \in V_s$, $w \in W_s$,
$$(A \otimes B)_s = A_s \otimes B_s, \qquad (A \oplus B)_s(v, w) = (A_s v, B_s w).$$
Here $A_s \otimes B_s$ is the unique linear map taking $v \otimes w$ to $A_s v \otimes B_s w$ for $v \in V_s$, $w \in W_s$, by bilinearity. These are families from $V \otimes W$ to $V' \otimes W'$ and from $V \oplus W$ to $V' \oplus W'$, respectively.

**1.21 Definition (Product of tensors).** Let $V, W$ be $k$-formats on $S$. Assign $V_s$ to $(s, 1)$ and $W_s$ to $(s, 2)$ in $S \times \{1, 2\}$. Grouping by the second coordinate gives $V^{\otimes} \otimes_k W^{\otimes}$, while grouping by the first gives $(V \otimes W)^{\otimes}$. By Proposition 1.11 passage from the former grouping to the latter gives a canonical linear isomorphism
$$\rho_{V,W} : V^{\otimes} \otimes_k W^{\otimes} \longrightarrow (V \otimes W)^{\otimes}$$
taking $(\bigotimes_s v_s) \otimes (\bigotimes_s w_s)$ to $\bigotimes_s (v_s \otimes w_s)$ for $v \in V^{\times}$, $w \in W^{\times}$. Define the product by
$$V^{\otimes} \times W^{\otimes} \longrightarrow (V \otimes W)^{\otimes}, \qquad (X, Y) \longmapsto XY := \rho_{V,W}(X \otimes Y).$$

**1.22 Remark.** Fix $k$-formats $V, W$ on $S$. The product of Definition 1.21 is bilinear, since $(X, Y) \mapsto X \otimes Y$ is bilinear and $\rho_{V,W}$ is linear. More precisely, given a $k$-space $Z$, every bilinear map $b : V^{\otimes} \times W^{\otimes} \to Z$ has the form $b(X, Y) = L(XY)$ for exactly one linear $L : (V \otimes W)^{\otimes} \to Z$. Indeed, if $\tilde b$ is induced by $b$ on $V^{\otimes} \otimes_k W^{\otimes}$, then $L = \tilde b \circ \rho_{V,W}^{-1}$.

**1.23 Remark.** Let $V, W$ be $k$-formats on $S$. Can we place $X \in V^{\otimes}$ and $Y \in W^{\otimes}$ in a single tensor space in such a way that local maps recover each of them? At a single site the projections of $V_s \oplus W_s$ do precisely this for pairs of vectors. We shall see what happens when we apply the projections at all sites simultaneously.

**1.24 Definition (Direct sum of tensors).** Let $V, W$ be $k$-formats on $S$. For $s \in S$ define the inclusions
$$\iota_s : V_s \to V_s \oplus W_s, \quad v \mapsto (v, 0), \qquad \kappa_s : W_s \to V_s \oplus W_s, \quad w \mapsto (0, w)$$
and the projections $p_s : V_s \oplus W_s \to V_s$, $q_s : V_s \oplus W_s \to W_s$ by $p_s(v, w) = v$ and $q_s(v, w) = w$. Denote the corresponding families by $\iota, \kappa, p, q$. Define the two maps
$$J_{V,W} : V^{\otimes} \oplus W^{\otimes} \longrightarrow (V \oplus W)^{\otimes}, \qquad (X, Y) \longmapsto \iota^{\otimes}(X) + \kappa^{\otimes}(Y),$$
$$L_{V,W} : (V \oplus W)^{\otimes} \longrightarrow V^{\otimes} \oplus W^{\otimes}, \qquad T \longmapsto \bigl(p^{\otimes}(T), q^{\otimes}(T)\bigr).$$
For $X \in V^{\otimes}$, $Y \in W^{\otimes}$ we call $J_{V,W}(X, Y)$ the direct sum of the tensors $X, Y$ and denote it by $X \oplus Y$. The addition in its definition takes place in $(V \oplus W)^{\otimes}$.

**1.25 Proposition (Recovery of the summands).** Let $V, W$ be $k$-formats on $S$. The maps $J_{V,W}$ and $L_{V,W}$ are linear and
$$L_{V,W} \circ J_{V,W} = 1_{V^{\otimes} \oplus W^{\otimes}}.$$
In particular $J_{V,W}$ is injective. For $T \in (V \oplus W)^{\otimes}$,
$$T \in \operatorname{im} J_{V,W} \iff J_{V,W}(L_{V,W}(T)) = T.$$
*Proof.* Write $J = J_{V,W}$ and $L = L_{V,W}$ and take $(X, Y) \in V^{\otimes} \oplus W^{\otimes}$. Let $\iota, \kappa, p, q$ be the four families of Definition 1.24. The universal property of the ordinary direct sum gives a unique linear map whose restrictions to the two summands are $\iota^{\otimes}$ and $\kappa^{\otimes}$. Its value at $(X, Y) = (X, 0) + (0, Y)$ is $J(X, Y)$. Both components of $L$ are linear by Proposition 1.14.

At every site $s$, $p_s\iota_s = 1_{V_s}$ and $p_s\kappa_s = 0$. A family of zero maps induces the zero map since $S \neq \emptyset$ and simple tensors span. Hence Corollary 1.15 gives
$$p^{\otimes}J(X, Y) = (p\iota)^{\otimes}X + (p\kappa)^{\otimes}Y = X.$$
Likewise $q^{\otimes}J(X, Y) = Y$. Thus $LJ$ is the identity, proving injectivity. If $T = J(X, Y)$, then $JL(T) = J(X, Y) = T$. Conversely $JL(T)$ always belongs to the image of $J$. $\square$

**1.26 Remark.** For $k$-formats $V, W$ on $S$, can we recover every $T \in (V \oplus W)^{\otimes}$ from $L_{V,W}(T)$? For $S = \{1, 2\}$ and $V_s = W_s = k$ at both sites, Theorem 1.9 gives dimensions $1 + 1 = 2$ and $2 \cdot 2 = 4$ for the domain and codomain of $J_{V,W}$. Thus the answer can be negative. For instance, $(1, 0) \otimes (0, 1)$ is a basis vector, yet both projections annihilate it. Which coefficients disappear in this way?

**1.27 Definition (Mixed indices).** Let $V, W$ be $k$-formats on $S$. Put $m_s = \dim V_s$, $n_s = \dim W_s$ for $s \in S$ and
$$I_{V,W} = \prod_{s \in S}[m_s + n_s].$$
We call $i \in I_{V,W}$ mixed if there exist distinct $s, t \in S$ such that $i_s \le m_s$ and $i_t > m_t$.

**1.28 Proposition (The image of the direct sum).** Let $V, W$ be $k$-formats on $S$, with dimensions $m_s, n_s$ as in Definition 1.27. For each $s \in S$ choose any ordered bases $(e_{s,j})_{j \in [m_s]}$ of $V_s$ and $(f_{s,j})_{j \in [n_s]}$ of $W_s$. Define the basis of $V_s \oplus W_s$ by
$$g_{s,j} = \begin{cases} \iota_s(e_{s,j}) & 1 \le j \le m_s, \\ \kappa_s(f_{s,j-m_s}) & m_s < j \le m_s + n_s. \end{cases}$$
For $i \in I_{V,W}$ put $g_i = \bigotimes_s g_{s,i_s}$. If $T = \sum_{i \in I_{V,W}} T_i g_i \in (V \oplus W)^{\otimes}$, then
$$T \in \operatorname{im} J_{V,W} \iff T_i = 0 \text{ for every mixed } i.$$
*Proof.* At each $s$, the first $m_s$ vectors form a basis of $V_s \oplus 0$ and the others a basis of $0 \oplus W_s$. These subspaces are complementary. Theorem 1.9 therefore gives the basis $(g_i)_{i \in I_{V,W}}$. Compute $J_{V,W}L_{V,W}$ on this basis. For mixed $i$, each projection annihilates at least one factor of $g_i$, so the composite sends $g_i$ to zero. Otherwise either $i_s \le m_s$ for every $s$ or $i_s > m_s$ for every $s$. In the first case $p^{\otimes}$ gives $\bigotimes_s e_{s,i_s}$ and $q^{\otimes}$ gives zero. Applying $J_{V,W}$ restores $g_i$. The second case is analogous, with factors $f_{s,i_s - m_s}$. Thus the composite deletes precisely the mixed terms. Apply Proposition 1.25. $\square$

**1.29 Example.** Let $V, W$ be $k$-formats on $S = \{1, 2\}$. Choose ordered bases at both sites for both formats. Represent each tensor by its coefficient matrix with rows at site $1$ and columns at site $2$. For $X, Y \in V^{\otimes}$ we have $(X + Y)_{ij} = X_{ij} + Y_{ij}$ at each row $i$ and column $j$.

Now take $X \in V^{\otimes}$ and $Y \in W^{\otimes}$. In the product bases indexed by pairs and the bases of Proposition 1.28, respectively, we obtain
$$(XY)_{(i,i'),(j,j')} = X_{ij}Y_{i'j'}, \qquad X \oplus Y = \begin{pmatrix} X & 0 \\ 0 & Y \end{pmatrix}.$$
Indeed the product pairs the two row indices and the two column indices, whereas the inclusions place the two matrices in opposite diagonal blocks. When all four spaces are $k$, the image of $J_{V,W}$ consists precisely of the diagonal matrices.

**1.30 Proposition (Addition as a restriction).** Let $V$ be a $k$-format on $S$ and $X, Y \in V^{\otimes}$. Then $X + Y \preceq X \oplus Y$.

*Proof.* Use the inclusions of Definition 1.24 for $(V, V)$. At each site the universal property of $V_s \oplus V_s$ gives a unique linear map $F_s : V_s \oplus V_s \to V_s$ with $F_s\iota_s = F_s\kappa_s = 1_{V_s}$. Explicitly, $F_s(v, w) = v + w$. Thus for $F = (F_s)_s$,
$$F^{\otimes}(X \oplus Y) = (F\iota)^{\otimes}(X) + (F\kappa)^{\otimes}(Y) = X + Y$$
by Corollary 1.15. $\square$

**1.31 Definition (Finite products and powers).** Fix a positive integer $m$. Let $V^{(1)}, \dots, V^{(m)}$ be $k$-formats on $S$. For $m = 1$ both operations return their sole argument. Otherwise iterate Definitions 1.21 and 1.24 from left to right. For $X_j \in (V^{(j)})^{\otimes}$ this gives
$$\prod_{j=1}^m X_j \in \left(\bigotimes_{j=1}^m V^{(j)}\right)^{\otimes}, \qquad \bigoplus_{j=1}^m X_j \in \left(\bigoplus_{j=1}^m V^{(j)}\right)^{\otimes}.$$
Here direct sums and tensor products of formats are computed at each site. For a fixed format $V$ put $(V^{\otimes m})_s = V_s^{\otimes m}$. For $X \in V^{\otimes}$ denote its $m$-fold product by $X^{\otimes m} \in (V^{\otimes m})^{\otimes}$. In particular $V^{\otimes 1} = V$ and $X^{\otimes 1} = X$. The superscript $\otimes$ alone takes a format to its tensor space.

**1.32 Proposition.** Let $V, V', W, W'$ be $k$-formats on $S$, and let $X \in V^{\otimes}$, $X' \in (V')^{\otimes}$, $Y \in W^{\otimes}$, $Y' \in (W')^{\otimes}$. If $X' \preceq X$ and $Y' \preceq Y$, then $X'Y' \preceq XY$ and $X' \oplus Y' \preceq X \oplus Y$.

*Proof.* Let $A = (A_s)_s$ and $B = (B_s)_s$ witness the respective restrictions. The identities to be proved are
$$(A \otimes B)^{\otimes}(XY) = A^{\otimes}(X)B^{\otimes}(Y),$$
$$(A \oplus B)^{\otimes}(X \oplus Y) = A^{\otimes}(X) \oplus B^{\otimes}(Y).$$
For $X = \bigotimes_s x_s$, $Y = \bigotimes_s y_s$ both sides of the first identity equal $\bigotimes_s(A_sx_s \otimes B_sy_s)$. Both sides are bilinear and simple tensors span each space. For the direct sum use $A_s \oplus B_s$, whose restrictions to the two summands are $A_s$ and $B_s$ followed by the respective inclusions. Applying these maps to the two terms defining $X \oplus Y$ gives precisely the terms defining $X' \oplus Y'$. $\square$

**1.33 Definition (Unit tensor).** For the constant format $s \mapsto k$ write $1_S = \bigotimes_{s \in S} 1_k$, where $1_k$ denotes the multiplicative identity of $k$. We abbreviate $1_S$ to $1$ when $S$ is fixed.

**1.34 Lemma.** Let $V, W$ be $k$-formats on $S$ and $T \in V^{\otimes}$. If $T \neq 0$, then $1_S \preceq T$. For every nonzero simple $U \in W^{\otimes}$, $TU \sim T$.

*Proof.* Suppose first that $T \neq 0$. Choose local bases of $V$ and a multi-index $i$ with $T_i \neq 0$. Apply the coordinate form $e^*_{s,i_s}$ at each site and multiply one of these forms by $T_i^{-1}$. The image is $1_S$. Now allow arbitrary $T$. For nonzero $U = \bigotimes_s u_s$ the first assertion gives $1 \preceq U$, and the maps $c \mapsto cu_s$ give $U \preceq 1$. Hence $U \sim 1$. Proposition 1.32 yields $TU \sim T1$, and the local isomorphisms $v \otimes c \mapsto cv$ identify $T1$ with $T$. $\square$

**1.35 Definition (Diagonal tensor).** Fix a field $k$ and a finite nonempty set $S$. Let $\emptyset \neq I \subseteq S$ and let $d$ be a nonnegative integer. Take $V_s = k^d$ for $s \in I$ and $V_s = k$ otherwise. With $e_i$ the $i$th canonical basis vector of $k^d$, put
$$D_I(d) = \sum_{i=1}^d \bigotimes_{s \in S} v_{s,i}, \qquad v_{s,i} = \begin{cases} e_i & s \in I, \\ 1 & s \notin I. \end{cases}$$
We abbreviate $D_{\{A,B\}}(d)$ to $D_{AB}(d)$ and use the same convention for other explicitly listed subsets. For $d = 0$ the sum is empty and denotes zero. For $d > 0$ we call $D_I(d)$ a shared label of size $d$, the elements of $I$ its readers, and a shared label with two readers a wire.

**1.36 Definition (Networks).** Fix a field $k$ and a finite nonempty set $S$. A network on $S$ is a finite product $\prod_{\nu=1}^m D_{I_\nu}(d_\nu)$ with $\emptyset \neq I_\nu \subseteq S$ and positive integer sizes $d_\nu$. The empty product denotes $1_S$. By the product rule its expansion has one independent summation index for each $\nu$, even if some sets $I_\nu$ coincide.

**1.37 Definition (Matrix multiplication tensor).** For positive integers $l, m, n$, write $E_{ab}$ for the matrix unit with a single nonzero entry, equal to one, in position $(a, b)$, with dimensions specified by its factor. Define
$$M_{lmn} = \sum_{j=1}^m \sum_{k=1}^n \sum_{i=1}^l E_{jk} \otimes E_{ki} \otimes E_{ij}$$
in $M^m_n(\mathbf{C}) \otimes M^n_l(\mathbf{C}) \otimes M^l_m(\mathbf{C})$.

**1.38 Remark.** Fix positive integers $l, m, n$. For $(j, k) \in [m] \times [n]$, $(p, i) \in [n] \times [l]$ and $(q, h) \in [l] \times [m]$, the coefficient of $E_{jk} \otimes E_{pi} \otimes E_{qh}$ equals
$$\operatorname{tr}(E_{jk}E_{pi}E_{qh}) = \begin{cases} 1 & k = p,\ i = q,\ h = j, \\ 0 & \text{otherwise}. \end{cases}$$
Indeed these are exactly the conditions for the indicated basis tensor to occur in the sum, and then it occurs once. For matrices $X, Y, Z$ of indeterminates of the three indicated sizes, expanding $\operatorname{tr}(XYZ)$ by linearity in each argument gives the same number as the coefficient of $X_{jk}Y_{pi}Z_{qh}$.

Let $S = \{A, B, C\}$. Assign the three displayed factors to $A, B, C$, respectively. Identifying each $E_{ab}$ with $e_a \otimes e_b$ exhibits $M_{lmn}$ as the product of the pairwise diagonals of sizes $l, m, n$ on $BC, CA, AB$, respectively, after reordering factors at each site.

**1.39 Proposition.** Let $S = \{A, B, C\}$ and $l, m, n, r$ be positive integers. Assign the factors of $M_{lmn}$ to $A, B, C$ in order. Then $r$ is admissible for $(l, m, n)$ if and only if $D_S(r) \preceq M_{lmn}$ over $\mathbf{C}$.

*Proof.* Given three families $X, Y, Z$ of the sizes in Proposition 0.10, define linear maps from the respective matrix spaces to $\mathbf{C}^r$ by their values on the matrix units. For $j \in [m]$, $k \in [n]$ and $i \in [l]$, put
$$F_A(E_{jk}) = \bigl((X_u)_{jk}\bigr)_{u \in [r]}, \quad F_B(E_{ki}) = \bigl((Y_v)_{ki}\bigr)_{v \in [r]}, \quad F_C(E_{ij}) = \bigl((Z_w)_{ij}\bigr)_{w \in [r]}.$$
Conversely, these identities recover the three families entry by entry from any triple $F = (F_A, F_B, F_C)$ of such maps. For $u, v, w \in [r]$, the coefficient of $e_u \otimes e_v \otimes e_w$ in $F^{\otimes}(M_{lmn})$ is the triple sum in Remark 0.11, hence equals $\operatorname{tr}(X_uY_vZ_w)$. The corresponding coefficient of $D_S(r)$ is $\delta_{uvw}$. Equality of the two tensors is therefore precisely the system in Proposition 0.10. $\square$

**1.40 Remark.** For nonempty $I \subseteq S$ and positive integers $d, e$ the index set for the expansion of $D_I(d)D_I(e)$ is $[d] \times [e]$. The bijection $(i, j) \mapsto e(i - 1) + j$ induces the local isomorphisms $e_i \otimes e_j \mapsto e_{e(i-1)+j}$ at every $s \in I$. At all other sites the isomorphism $k \otimes k \to k$ is multiplication. Thus $D_I(d)D_I(e) \sim D_I(de)$.

**1.41 Remark.** The opening problem asks how large a diagonal we can obtain from a tensor. Reversing the direction of the local maps leads to a different question. How small a diagonal suffices to construct the tensor?

**1.42 Definition (Tensor rank).** Let $V$ be a $k$-format on $S$. Since simple tensors span and scalar multiples of simple tensors are simple, each $T \in V^{\otimes}$ is a finite sum of simple tensors. Define the tensor rank $\operatorname{rank} T$ to be the least number of simple tensors in $V^{\otimes}$ whose sum is $T$. The empty sum gives $\operatorname{rank} 0 = 0$.

**1.43 Proposition.** For a $k$-format $V$ on $S$, $T \in V^{\otimes}$ and any integer $r \ge 0$,
$$\operatorname{rank} T \le r \iff T \preceq D_S(r).$$
*Proof.* Given maps $A_s : k^r \to V_s$, the image of $D_S(r)$ is $\sum_{j=1}^r \bigotimes_s A_s(e_j)$, a sum of $r$ simple tensors. Conversely, pad a decomposition with zero terms to write $T = \sum_{j=1}^r \bigotimes_s v_{s,j}$. At each site the rule $A_s(e_j) = v_{s,j}$ extends uniquely to a linear map. Its family gives the required restriction. For $r = 0$ both conditions say $T = 0$. $\square$

**1.44 Proposition.** Let $d \ge 1$ be an integer and let $E$ be the edge set of a tree on $I \subseteq S$, $|I| \ge 2$. Then
$$D_I(d) \preceq \prod_{e \in E} D_e(d).$$
*Proof.* Identify factors $k \otimes U$ with $U$ by scalar multiplication. A term in the product corresponds to a map $a : E \to [d]$. For $s \in I$ let $E_s$ be the nonempty set of edges incident to $s$. Define a linear map $\bigotimes_{e \in E_s} k^d \to k^d$ on the basis vectors $\bigotimes_{e \in E_s} e_{a(e)}$ by returning $e_j$ if $a(e) = j$ throughout $E_s$, and zero otherwise. Outside $I$ take the identity of $k$. A term survives exactly when adjacent edges have equal indices. Connectedness makes $a$ a constant, and each of the $d$ constants contributes once. $\square$

**1.45 Remark.** Only agreement on a specified basis entered the argument. The rule $v \mapsto v \otimes v$ on a space of dimension at least two fails additivity, as the two mixed coordinates of $(e_1 + e_2)^{\otimes 2}$ show.

**1.46 Example (Two adjacent edges).** Fix an integer $d \ge 1$. Let $U = k^d$ with canonical basis $e_1, \dots, e_d$. On the path $A, B, C$ the product of the two pairwise diagonals is
$$Y = \sum_{i,j=1}^d e_i \otimes (e_i \otimes e_j) \otimes e_j \in U \otimes (U \otimes U) \otimes U.$$
The linear map $L : U \otimes U \to U$ defined on the indicated basis by $L(e_i \otimes e_j) = \mathbf{1}_{i=j}e_i$ gives
$$(1_U \otimes L \otimes 1_U)Y = D_{\{A,B,C\}}(d).$$
Although $L$ has a right inverse $e_i \mapsto e_i \otimes e_i$, applying this inverse to the middle factor of the diagonal recovers only the terms of $Y$ with $i = j$.

**1.47 Remark.** For $U, Y, d$ as in Example 1.46, could a different choice of maps at all three sites recover $Y$ from the diagonal? The dimension of the middle space alone gives no obstruction, since a linear map can take values in a space of arbitrarily large dimension. What matters is the smallest subspace of that space needed to express the tensor.

Indeed, for any image of the diagonal by local maps, all middle vectors in the resulting expression belong to the span of the $d$ images of the middle basis vectors. If this span is $W \subseteq U \otimes U$, application of a linear form at each endpoint must therefore give an element of $W$. For $Y$ the forms $e^*_i$ and $e^*_j$ give $e_i \otimes e_j$. Hence $W$ would contain a basis of $U \otimes U$, forcing $d^2 \le d$. This excludes the reverse restriction whenever $d > 1$.

The same reasoning applies after grouping any number of factors together on either side. It leads to an invariant for each partition into two classes.
