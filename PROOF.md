# Sharp intersections of random additive solution sets

Juan Sebastian Prieto · AI-assisted research note · 23 December 2026

## 1. Question and answer

Include each positive integer $k$ in $A$ independently with probability $p(k)$. As on [p. 97 of Erdős and Nathanson (1986)](https://users.renyi.hu/~p_erdos/1986-07.pdf#page=1), put

```math
S_A(m)=\{a\in A:m-a\in A,\ m\ne 2a\},\qquad I(m,n)=|S_A(m)\cap S_A(n)|.
```

For $`1/3\lt \gamma\le 1/2`$ and $p(k)\ll k^{-\gamma}(\log(k+1))^\beta$, their Theorems 1 and 2 bound $I(m,n)$ by $2/(3\gamma-1)$ almost surely outside finitely many pairs in the two ranges

* **far:** $n\ge 2m$;
* **near:** $`m\lt n\lt 2m`$.

Here and below $m,n$ are positive integers. In [§4, p. 105](https://users.renyi.hu/~p_erdos/1986-07.pdf#page=9) they ask whether the bound can be improved, specifically whether $I(m,n)\le 3$ eventually for $p(1)=1/2$ and $p(k)=\alpha\sqrt{(\log k)/k}$ for $k\ge 2$.

**Answer: no.** For every fixed positive $\alpha$ giving valid probabilities, almost surely **each range has infinitely many pairs with intersection exactly four and only finitely many with more**. Any finite initial segment of probabilities may be changed. More generally the best integer bound uniform over their class for fixed $\gamma$ (allowing arbitrary $\beta$) is

$$
T=\left\lfloor\frac{2}{3\gamma-1}\right\rfloor
$$

in each range. Even $p(k)=k^{-\gamma}$ attains it. The bound for a *fixed* logarithmic exponent can sometimes be improved by one; we determine precisely when. We do not assume that $A$ is a basis.

**Prior results.** The lower bound of four in the square-root log case in both ranges can also be deduced from Sándor's 2007 theorem on random Hilbert cubes with an additional counting argument. Finite random linear-system thresholds of Rué, Spiegel and Zumalacárregui are closely related to the generic lower bound. Larsen and Larsen also group intersecting triples using the two reflections. We explain these connections in [the research log](RESEARCH.md). Our subject is the full sharpness question, including the logarithmic boundary in each range. The argument below is independent of those theorems.

## 2. A series criterion

Fix a range and an integer $t\ge 4$. Define

```math
\theta=\frac{t+2}{3t},\qquad
b=\begin{cases}6&t=4,\ \text{near},\\8&t=4,\ \text{far},\\3t&t\ge5.\end{cases}
```

**Theorem.** For eventually nonincreasing $p$, almost surely there are infinitely many pairs in the given range with $I(m,n)\ge t$ if and only if

$$
\sum_{k\ge1} k^{\theta b-1}p(k)^b=\infty. \qquad\text{(1)}
$$

More generally put $N_j=100^j$, $`B_j=[N_j,100N_j)\cap\mathbb N`$ for $j\ge0$, and

```math
L_j=N_j^\theta\min_{k\in B_j}p(k),\qquad H_j=N_j^\theta\max_{k\in B_j}p(k).
```

Without any monotonicity assumption, $`\sum H_j^b\lt \infty`$ implies almost sure finiteness and $\sum L_j^b=\infty$ implies almost sure infinitude. The latter implication holds also for $t=3$ with $\theta=5/9$, $b=9$.

Indeed these two implications suffice for (1): the contribution of $B_j$ to (1) lies between constant multiples of $L_j^b$ and $H_j^b$, and eventually $`H_j\le 100^\theta L_{j-1}`$ under monotonicity.

Monotonicity in the equivalence cannot simply be discarded. If $p(k)$ is the indicator of the powers of 100, the series diverges but base-100 uniqueness gives at most one unordered representation of each sum. In particular no intersection has size four.

**Consequence for the original exponents.** If $p(k)\asymp k^{-\gamma}(\log k)^\beta$ eventually, then for $t\ge4$ the infinite case holds exactly when

```math
\gamma\lt \theta\quad\text{or}\quad (\gamma=\theta\ \text{and}\ \beta\ge -1/b).
```

This follows by comparing both block quantities for $j\ge1$ sufficiently large to $100^{j(\theta-\gamma)}j^\beta$, up to constant factors. In the original range $`1/3\lt \gamma\le1/2`$, the largest intersection size occurring infinitely often is thus $T$, except when $2/(3\gamma-1)=T$ is integral and $`\beta\lt -1/b`$ with $b$ evaluated at $t=T$; then it is $T-1$. Indeed $\gamma\le\theta$ is equivalent to $t\le 2/(3\gamma-1)$, and size at least three occurs infinitely often by the $t=3$ assertion. These statements hold simultaneously for the two ranges and all integer thresholds by countable intersection. With only the one-sided upper assumption, the finiteness implications persist; the comparable examples show optimality. In particular $\gamma=\beta=1/2$ gives the answer in §1. For $\gamma=1/2$ and $\beta=-1/7$, four occurs infinitely often near but only finitely often far: the two cutoffs $-1/6$ and $-1/8$ really differ.

## 3. Alternating paths

For fixed $`m\lt n`$, draw an edge between distinct elements of $A$ when their sum is $m$ or $n$, labelling it by that sum. Ignore isolated vertices. This finite graph is a union of two matchings. A cycle would alternate and have even length. Starting at a fixed vertex and grouping successive edges into disjoint pairs, each pair of reflections translates by the same nonzero signed difference $\pm D$, where $D=n-m$. Thus there is no cycle. The internal vertices of the paths are exactly the common summands.

If $I(m,n)\ge t$, take paths with at least one internal vertex successively until reaching or exceeding $t$ internal vertices. Truncate the last path to a consecutive segment with precisely the remaining number of internal vertices (one more edge than that number). This gives vertex-disjoint paths with $t_i\ge1$ internal vertices, $1\le i\le h$, and $`\sum_i t_i=t`$. Conversely any such paths in $A$ certify $I(m,n)\ge t$; extra edges do not matter. In the far range an $n$-edge cannot join two internal vertices since both are less than $m$. Thus $t_i\le2$ there, and $h\ge\lceil t/2\rceil$.

There are finitely many patterns for fixed $t$: specify the $t_i$ and the initial label on each oriented path. In parameters $`(x_1,\ldots,x_h,m,D)`$, where $x_i$ starts path $i$, generate successive vertices by subtraction from the alternating labels. We obtain

$$
v=t+2h\ \text{integer linear forms in}\ s=h+2\ \text{variables}.
$$

Within each path the forms alternate between $x_i+cD$ and $m-x_i+cD$ for integers $c$ distinct within each parity class, because two steps translate by $D$ or $-D$. The forms span the dual space: they recover each $x_i$ and both sums. We count only tuples giving positive, pairwise distinct vertices.

## 4. The rank estimate

For any pattern above with $t\ge4$, or for $t=3$ and $h=3$, write $r(F)$ for the rational rank of a subset $F$ of the vertex rows. We have

```math
\theta v-s=\frac{(t-4)(t-h)}{3t}\ge0,\qquad
s-r(F)\lt \theta(v-|F|)\quad(0\lt |F|\lt v). \qquad\text{(2)}
```

In particular, if $s=\theta v$ then $r(F)>\theta|F|$ for every nonempty proper subset.

To prove the strict inequality let $a$ paths meet $F$, and let $l=h-a$. Select one pivot row from each of the $a$ paths. Eliminating the corresponding $x_i$ in all remaining rows of $F$ leaves a space of dimension $`q\in\{0,1,2\}`$ in the two coordinates $m,D$. Here $q$ is computed across all paths together. Thus $r(F)=a+q$. Two selected rows on one path of equal parity yield a nonzero multiple of $D$ by subtraction, and rows of opposite parity yield $m+cD$ by addition. These combinations lie in the residual space.

* If $q=2$, then $s-r(F)=l$. There are at least $3l$ missing rows, and at least one even if $l=0$. Use $3\theta>1$.
* If $q=0$, each touched path contributes exactly one row. Thus $v-|F|=t+2l+a$. For $t\ge4$, $\theta(t+2l)\ge l+2$ since the difference is $(t-4)(t-l)/(3t)$. The extra $a\ge1$ gives strictness. For $t=h=3$, $v-|F|=6+l$ and $(5/9)(6+l)>l+2$ for $0\le l\le2$.
* If $q=1$, a touched path either uses just one parity or selects at most one row of each parity; otherwise the residual space would contain both $D$ and $m+cD$. At least $(t_i+1)/2$ rows are missing on that path: the smaller parity has size $\lfloor(t_i+2)/2\rfloor$, and $`t_i\ge(t_i+1)/2`$. An untouched path contributes at least two more than this lower bound. Hence

$$
v-|F|\ge (t+h+4l)/2\ge(t+1+5l)/2.
$$

Here $\theta(t+1+5l)/2-(l+1)$ is affine in $l$ and positive at both $0$ and $t-1$: its endpoint values are $(t-1)(t-2)/(6t)$ and $4(t-1)/(3t)$. This proves (2).

## 5. Finiteness, including configurations on several scales

Suppose $t\ge4$ and $`\sum H_j^b\lt \infty`$. For one pattern, bin its positive vertex values by the blocks $B_j$ and order the rows so that their indices satisfy $`0\le k_1\le\cdots\le k_v`$. There are finitely many orderings. Greedily retain a row if it raises the rank of those already retained; write $P$ for the retained indices. The $s$ retained values determine the integer parameters uniquely. Thus the number of tuples in these bins is at most $`100^s 100^{\sum_{i\in P}k_i}`$. Since the vertices are distinct, the expected number present is at most

```math
100^s\,100^{\sum_{i\in P}k_i-\theta\sum_i k_i}\prod_{i=1}^v H_{k_i}. \qquad\text{(3)}
```

Set $k_0=0$. The coefficient of $`k_i-k_{i-1}`$ in the exponent after $100^s$ is

```math
s-r(\{1,\ldots,i-1\})-\theta(v-i+1).
```

By (2) this is strictly negative for $i>1$. For $i=1$ it is nonpositive. If negative, boundedness of $H_j$ and geometric summation over all gaps suffice. In the equality case, $t=4$ or $h=t$. In either case $v\ge b$: at $t=4$ use $h\ge1$ near and $h\ge2$ far. Consequently $`\sum H_j^v\lt \infty`$. Fix all gaps except the first, so $`k_i=k_1+d_i`$ for fixed nonnegative offsets. Hölder's inequality gives

```math
\sum_{k_1\ge0}\prod_i H_{k_1+d_i}\le\prod_i\left(\sum_{k_1\ge0}H_{k_1+d_i}^v\right)^{1/v}\le\sum_{j\ge0}H_j^v.
```

The remaining gaps sum geometrically. Thus the total expected number of witnessing tuples is finite. Each determines its pair, so almost surely only finitely many pairs occur.

## 6. Infinitude on independent blocks

For each range we exhibit a pattern with $v=b$, $s=\theta v$, realizable in an open box of parameters with vertices strictly between 1 and 40. The box will be dilated by $N=N_j$. The descriptions use invertible linear changes of the path parameters: equivalently one may take a sufficiently small open box in the original coordinates around each example, since the required inequalities are strict.

* For $t\ge5$, or $t=3$, take $t$ paths $`(m-u_i,u_i,n-u_i)`$ with distinct $`1\lt u_i\lt 2`$, $m=10$ and $n=14$ near or $25$ far. All $3t$ vertices are distinct.
* For $t=4$ near, use two progressions with step $D$: set $m=x+y+D$, $n=x+y+2D$. One path is

$$
(y+2D,\ x,\ y+D,\ x+D,\ y,\ x+2D).
$$

  At $(x,y,D)=(2,7,1)$ its vertices are $(9,2,8,3,7,4)$ and the sums alternate $11,10,11,10,11$.
* For $t=4$ far, use two paths

```math
(n-u_i,\ u_i,\ m-u_i,\ n-m+u_i),\qquad i=1,2.
```

  At $`(u_1,u_2,m,n)=(2,4,12,30)`$ these are $(28,2,10,20)$ and $(26,4,8,22)$.

In each case the original coordinates recover the displayed ones by taking internal vertices and the two sums. Fix such a bounded box of positive volume. It gives $\asymp N^s$ integer tuples after dilation, all vertices in $B_j$ and both sums between $2N$ and $80N$.

For a lower bound, use independent sampling on $B_j$ at the constant probability $p_0=N^{-\theta}z$, where $z=\min(1,L_j)$. This is dominated by the actual model (couple by one independent uniform random variable per integer). Let $Z$ count present tuples in this smaller model. Then $\mathbb E Z\asymp N^s p_0^v=z^v$ for all sufficiently large $j$.

Fix the first tuple. Classify the second by the exact subset $F$ of its rows that match vertices of the first, and specify which vertices they match. There are boundedly many identifications. Given one, the matching equations have rank $r(F)$ in the second tuple's variables. At most $O(N^{s-r(F)})$ second tuples are possible: choose free coordinates in intervals of length $O(N)$ and solve for the others. Conditional on presence of the first tuple, each such second tuple requires exactly $v-|F|$ new vertices. For $z>0$ its class therefore contributes at most a constant times

$$
N^{s-r(F)}p_0^{v-|F|}=N^{s-r(F)-\theta(v-|F|)}z^{v-|F|}\le1
$$

to the conditional expectation, by (2) including equality for the empty and full sets. This handles even complete coincidences with different labellings. Summing over first tuples gives $\mathbb E Z^2\ll\mathbb E Z$. By Cauchy–Schwarz the probability of at least one witness is $\gg z^v$ (trivial also if $z=0$).

The events that a prescribed box contains at least one witness in the actual model are independent across blocks: each uses only the membership variables in its own block. We do not assert independence of the unrestricted intersection sizes. The box-event probabilities have divergent sum if $\sum L_j^b=\infty$, since $v=b$ and truncating at one preserves divergence. The second Borel–Cantelli lemma yields infinitely many successes almost surely. Their pairs are distinct by the sum ranges. This proves the theorem. $\square$

## 7. Allowing equal summands, and a sharp triple count

The criterion and conclusions of §2 also hold for $`S_A^+(m)=\{a\in A:m-a\in A\}`$, the convention allowing doubles. To see this, the lower witnesses need no change. For the upper bound add a loop of the appropriate label at $m/2$ or $n/2$ whenever present. Count a loop as supplying one label, not two.

A loop uses up one label, so its vertex has at most one ordinary edge. An endpoint carrying a loop and a non-loop edge is now a common summand. A loop alone supplies none. Select components contributing a positive number of common summands, including a loop followed by just one ordinary edge. No ordinary path can carry two loops: from $m/2$ the successive vertices are $m/2+cD$ with integral $c$, so they cannot reach $n/2$. There is at most one loop of each label. For a path with a loop, keep the loop and the first $t_i$ ordinary edges starting there to certify $t_i$ common summands, including the starting vertex. This truncation works just as in §3.

Call such a path anchored. With $h$ ordinary paths and $d\ge1$ anchored paths, $`\sum_i t_i=t`$ over both kinds. The counts become

$$
v=t+2h+d,\qquad s=h+2,\qquad \theta v-s=\frac{(t-4)(t-h)}{3t}+\theta d>0.
$$

Indeed an anchored path has $t_i+1$ vertices and no free starting parameter. Its rows are $m/2+cD$ with distinct integral $c$ for an $m$-loop, or $n/2+cD$ with distinct integral $c$ for an $n$-loop (the offsets alternate $0,1,-1,2,-2,\ldots$ or their negatives). We restrict to integral vertex values. The rows still recover both sums and all free parameters.

In (2) let $a,l$ count only the touched and untouched ordinary paths; the residual space includes all selected anchored rows. For $q=2$ the bound is unchanged. For $q=0$ no anchored row is selected, so $a\ge1$ and there are $t+2l+a+d$ missing rows. For $q=1$ at most one row on each anchored path can be selected since two have independent coefficient vectors. Each such path therefore misses at least $`t_i\ge(t_i+1)/2`$ rows. The bound becomes $(t+h+d+4l)/2\ge(t+1+5l)/2$, and $l\le t-1$. This proves the strict part of (2) in every case. The negative first coefficient handles all anchored patterns by §5; the greedy count uses only injectivity and integrality of the realized values.

**Application.** For the unmodified random sets $A(n)$ of [D. Larsen and M. Larsen, §2, (1) and Proposition 5](https://arxiv.org/pdf/2601.18507v1#page=3), almost surely, for every sufficiently large $n$, the maximum number of pairwise distinct triples

$$
(x,y,z)\in A(n)^3,\qquad x+y=q,\quad y+z=r
$$

for a single pair $`q\lt r`$ in $`I_n=[X_n,X_{n+1})\cap\mathbb N`$, $X_n=2^{2^n}$, is **exactly four**, separately for $`r\lt 2q`$ and $r\ge2q$. In particular, the exclusion in their Proposition 5 holds starting at five triples rather than seventeen, and five is optimal. The exclusion of five already follows from the upper bound as stated in [Nathanson's survey, Theorem 1](https://arxiv.org/pdf/2310.18277v3#page=3); the point here is attainment of four in every sufficiently late block, as well as an independent proof.

In fact $y$ parametrizes these triples bijectively by the intersection with doubles allowed. Reversing the order of the sums just interchanges $x$ and $z$. Their independent sampling probabilities are eventually $40\sqrt{(\log k)/k}$. Apply the upper bound to the union of all the unmodified blocks, which contains every $A(n)$. Conversely, fix either range. Each $`B_j\subset I_n`$ supplies a probability bounded below by an absolute positive constant of a four-witness in that range, by §6 since $L_j\to\infty$ at $t=4$. Its vertices belong to $A(n)$ when sampled and both sums are in $I_n$. There are at least $`\log_{100}(X_{n+1}/X_n)-2\gg 2^n`$ such blocks. By independence across these blocks and a union bound over ranges, the probability that either type is absent is at most $2\exp(-c2^n)$ for some $c>0$ and all large $n$. Summability proves the assertion. This concerns their auxiliary random model, **not** the subsequently modified basis or a new solution of the minimal-subbasis problem.

## Reference

P. Erdős and M. B. Nathanson, [*Independence of solution sets in additive number theory*](https://users.renyi.hu/~p_erdos/1986-07.pdf), in *Probability, Statistical Mechanics, and Number Theory*, Adv. Math. Suppl. Stud. **9** (1986), 97–105. The proof above does not use their upper bounds as premises. See [research notes](RESEARCH.md) for related work, scope and attribution.
