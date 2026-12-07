# A width-only parity test for the two shift-7 starts

At odd decimal width $n=2m+1\ge49$, let $\chi(n)=1$ when $2P_n$ and $S_n$ eventually reach a fixed point. They first agree on step six. The following formula gives $\chi(n)$ as a coefficient modulo two. One polynomial serves an entire interval of half-widths. Within that interval the requested coefficient index is affine in $m$. The polynomial is specified by 46 carry charts, 512 sorting charts and two fixed-point families. Its definition uses no outcomes from a width census. [Starts and merger](finite-basin-capture.md#shift-7-two-starts-merge-before-they-reach-their-cycle) · [Formula and verifier](scripts/shift7_width_parity.py)

There is also a simple all-width result for early capture. **Among every odd width from 49 onward, precisely 87 and 119 reach a fixed point by the 53rd numerical step.** Their first arrivals are at steps 17 and 30.

## Why the repeating pattern cannot capture

Let $s_i=z_i+z_{9-i}$ be the five mirror sums of the gap counts. In the initial three-step return, the count that varies with the width moves from gap 4 to gap 1 to gap 2 and back to 4. Throughout these phases, **the mirror sums are incompatible with entry into either accessible fixed-point family**. The obstruction survives the first adjacent change of pairing over its entire validity interval. This applies to both marked starts once they enter the return at step nine, which they do at every odd width from 773. [Return phases and adjacent change](shift7-gap-return.md) · [Fixed-point entrance conditions](shift7-fixed-entry.md)

For entry into the cone one must have $s_3-s_2=2$ and $s_3-s_4=4$. For entry into $W$ one must have $s_3-s_2=1$, $s_3-s_4=0$ and $s_1-2s_0+1=0$. Substituting the three phase vectors gives the table. The return parameters satisfy $a\ge4,\ b\ge2a$. In the last column $j>0$ counts switched pairs. In the gap-4 row $a,b$ denote the parameters of the phase being entered.

| Width-dependent gap | Regular phase | After the adjacent change |
|---:|---|---|
| 4 | $s_3-s_2=2b-2a+4>2$ | $s_3-s_4=2b+2-j\ge b+2>4$ |
| 1 | $s_3-s_4=2a-b-9<0$ | $s_3-s_4=2a-b-9<0$ |
| 2 | $s_3-s_4=0$ and $s_1-2s_0+1=2a+8b>0$ | $s_3-s_4=-j<0$ |

The last column follows by adding $j(e_r-e_{r-1}-e_{r+1})$ to the phase at its width boundary. For $r=4$, the supply at gap 5 limits $j$ to $b$. Each row rules out both entrance conditions by inspection. For example, at widths 1,273, 1,275 and 1,277 the tenth-step value of $s_3-s_4$ is $2(10)-47-9=-36$. The cone requires 4 and $W$ requires 0. All three widths pass through the same obstruction. Only the middle width reaches a fixed point later, at step 8,266.

The exact reverse graph gives a stronger delay. All six regions in the table are disjoint from layers 0 through 2 of the cone and layers 0 through 3 of $W$. Here layer $d$ means first arrival in exactly $d$ gap steps. The verifier constructs each layer at once for its full family, then intersects it with each region over unrestricted integer widths. The earlier exclusion of $7D$ applies to the two marked starts. Consequently, if their gap state is in the table at numerical step $s$, neither start can reach a fixed number by step $s+3$, and neither can reach $W$ by step $s+4$. The extra numerical step follows from injectivity of the map from a gap vector to its output word.

This gives an explicit finite width cutoff for **any** deadline $t\ge12$. Write $t-12=3q+i$, $0\le i<3$. Starting at $(a,b)=(10,47)$, apply $(a,b)\mapsto(a+b-3,2a+5b-5)$ exactly $q$ times. Put

$$D_0=a+8b,\qquad D_1=3a+15b-3,\qquad D_2=5a+24b-10.$$

When $m\ge D_i$, the corresponding regular phase holds at step $t-3$, so capture by $t$ requires $n<2D_i+1$. For example, no odd width at or above 8,540,941,137,921 can capture by step 53 on this argument alone. The interval proof below settles every smaller width as well.

## The coefficient

Let $M$ be the least power of two strictly greater than $m$, $L=32M$, $B=L^{10}$ and $K=B-1$. Encode a ten-component vector as $[v]=\sum_{i=0}^9v_iL^i$. The fourth gap state of $2P_n$ has code

$$g(m)=[(6,m-23,4,2,3,2,2,2,0,2)].$$

Let $h=\min\{\binom{M+8}{9},\ 2+2044\binom{M+3}{4}\}$ and $e=(B^{2h}-1)/(B^2-1)$. With the three polynomials $C,D,R$ defined below, form

$$F_M(X)=\big(C(X)D(X^B)\big)^e R(X^{B^{2h}})\quad\text{over }\mathbb F_2.$$

Then the complete width predicate is

$$\boxed{\displaystyle\chi(2m+1)=[X^{B^{2h+1}-1-g(m)}]F_M(X).}$$

Here $[X^j]$ means the coefficient of $X^j$. As $m$ increases by one within its band, the index decreases by $L$. For instance widths 1,273, 1,275 and 1,277 read three positions 32,768 apart in the same polynomial. Their coefficients are $0,1,0$.

The first horizon bound counts all gap states at the largest half-width in the band. For the second, after two steps all states are in the width graph. Its two constituent sets each use at most 1,022 supports and at most five free counts of prescribed total per support. This gives at most $2044\binom{m+4}{4}$ vertices. A deterministic orbit reaching a fixed point does so within the horizon and stays there. The first bound suffices throughout if desired. [Width-graph bound](shift7-width-period.md#constructing-the-matrix-from-decimal-carries)

## The three factors

Write $G(X)=1+X+\cdots+X^{M-1}$. Over $\mathbb F_2$, $G(X)=(1+X)^{M-1}$. Let $e_d$ be the unit vector at digit or gap $d$. A chart with source $u$, output $v$ and paired increment directions $(p_j,q_j)$ contributes

$$X^{K-[u]+B[v]}\prod_j G\!\left(X^{B[q_j]-[p_j]}\right).$$

Thus one record for an edge $a\mapsto b$ has exponent $K-[a]+B[b]$. Every component of any record at either end is at most $20M+1<L$, even for the extra states admitted by the rectangular bounds. The codes of both ends lie between 0 and $B-1$.

**Decimal columns, $C$.** Sum the chart expression over the 46 odd shift-7 carry regions. In each region write the gap counts as $z=v+\sum t_d e_d$ in its free coordinates. The corresponding histogram is $H(v)+\sum t_d q_d$, where $q_d$ is the pair of digits written by an additional gap $d$ on that region. The 46 base vectors, free coordinates and increments are generated from the decimal columns by the linked verifier. To see the partition, record whether the largest gap is 8, 9 or at most 7. When a low borrow starts, record the largest present gap below 7 that clears it, if any. Record the smallest present gap at least 3 that starts the high carry, if any. The odd middle separates the two halves. All actual gap counts in the band are covered by $0\le t_d<M$. [Carry partition](scripts/verify_shift7_targets.py)

**Sorted pairs, $D$.** Take every sequence $l_0,\ldots,l_9$ with $l_9=0$ and $b_i=l_i-l_{i+1}\in\{0,1\}$. It describes nested pairs $(l_d,l_d+d)$. Define

$$v_d=\mathbf1_{1\le d\le8,\ b_{d-1}>b_d},\qquad
p_d=e_{l_d}+e_{l_d+d},\qquad u=e_{l_0}+\sum_d v_dp_d.$$

Use one chart with source $u$, output $v$, and directions $(p_d,e_d)$ for all ten $d$. Sum over the 512 sequences.

The lower bound $v_d$ makes the reconstruction unique, which matters for parity. Given an odd digit histogram, sort it and take its middle digit and outer pairs. Two nested pairs of the same gap have identical endpoints. Hence the median pins $l_0$ and each positive gap count pins its $l_d$. The endpoint $l_9=0$ is always fixed. Between pinned levels the number of one bits is prescribed. Place zeros before ones in each such interval. This is the unique completion with a descent $1,0$ only at a pinned interior level. Reassembling the pair digits and median recovers the histogram. Thus each actual sorting step contributes exactly one record, including ties and missing gaps.

**Fixed targets, $R$.** All possible fixed destinations of the marked starts are the cone and $W$. Both families share the increment $u=(1,0,2,0,2,0,2,0,2,0)$. Put

$$c=(0,1,0,4,0,0,0,2,0,2),\quad
v=(0,1,1,0,0,1,1,0,1,0),\quad
w=(0,2,2,1,3,1,3,1,1,2).$$

The cone is $c+au+tv$ with $t=b-2a$, and $W$ is $w+(j-1)u$. The parameters of every target of mass $m$ are in $[0,M-1]$. Their two boxes give

$$R(X)=G(X^{[u]})\left(
 X^{K-[c]-(M-1)([u]+[v])}G(X^{[v]})
 +X^{K-[w]-(M-1)[u]}\right).$$

The boxes are disjoint because their gap-3 counts differ. The cone box includes its formal corner $a=t=0$ of mass 9, outside the marked domain. Endpoints of other masses cannot match a path starting at mass $m$. [All roots and the exclusion of 7D](shift7-fixed-entry.md)

## Why a single coefficient covers all reverse layers

Squaring over $\mathbb F_2$ gives $P(X)^2=P(X^2)$. Since $B$ is a power of two, expanding the power $e=1+B^2+\cdots+B^{2h-2}$ supplies $h$ alternating column and sorting records, at positions $1,B,\ldots,B^{2h-1}$. The last factor supplies a fixed target.

Add $g(m)$ to a term's exponent and subtract $B^{2h+1}-1=K(1+B+\cdots+B^{2h})$. The result is $\sum_{i=0}^{2h} B^i\delta_i$. The first difference compares the prescribed start with the first source. Interior differences compare one output code with the following source code. The last compares the last output with the fixed target. Every difference has absolute value less than $B$. Reduction modulo $B$, followed by division by $B$, proves that this sum vanishes exactly when **all** those differences vanish. Each matched record is unique and preserves the paired mass across a full step. Thus there is one contributing term exactly for capture, and zero otherwise. Replacing $g(m)$ by $[z]$ gives the full backward basin of the two target families at that mass. Keeping just one of the two terms of $R$ gives its individual basin. Thus the same polynomial represents the complete cone and $W$ basins across its width band. As separate checks with exact integer sets, every eligible cone root has nonempty strict inverse layers one and two, and every eligible $W$ root has layers one through three.

**Ordinary integer form.** Use the nonnegative lift $G(Y)=1+\cdots+Y^{M-1}=(Y^M-1)/(Y-1)$ in the same factorizations. Set $k=\log_2 M$ and
$$b=1+(1+2k)+e(15+20k),\qquad A=2^b,\qquad J=B^{2h+1}-1-g(m).$$
Compute $N=(C(A)D(A^B))^e R(A^{B^{2h}})$ over the integers. Then $\chi(2m+1)=\lfloor N/A^J\rfloor\bmod2$. Indeed $C(1)D(1)\le46\cdot512 M^{20}<2^{15+20k}$ and $R(1)=M^2+M\le2^{1+2k}$. Even the sum of all lifted coefficients is less than $A$, so base-$A$ digit extraction has no carries. This is a fixed-size arithmetic expression using powers. Its expanded integers have exponentially many bits in $h\log B$. For numerical evaluation the verifier contracts the two matching records successively and detects repeats. Direct full-size integer expansion is impractical.

## An all-width check on the first 53 numerical steps

The interval verifier treats the half-width as an unbounded integer parameter. On a current interval each gap count has the form $a+bj$ for offset $j\ge0$. It first restricts to a constant support, where the column histogram is affine. Each of the nine cumulative digit counts $P$ contributes a folded boundary $\min(P,2m+1-P)$. At the interval's left endpoint choose a side of each fold and sort the folded values, breaking ties by slope. Each choice is a linear inequality in $j$. Their intersection gives an integer interval extending to the first change. Differences between successive ordered boundaries give the next gap counts. Continue from the first uncovered integer until the entire parent interval is covered. An explicit unbounded endpoint handles the infinite tail.

Starting with the fourth gap state, the program checks $T^{48}(z)=T^{49}(z)$ on every terminal interval by solving ten affine equalities in its single integer offset. Singleton intervals use ordinary column arithmetic. The only solutions are $m=43,59$. Injectivity of the numerical output on gap vectors makes this equivalent to the 53rd numerical word being fixed. This proof covers arbitrarily large widths. [Interval verifier](scripts/verify_shift7_early_capture.cpp)

## Finite census and reproduction

Two separate scans agreed on the period at all 19,977 odd widths from 49 through 40,001. Only **87, 119, 339 and 1,275** had period one. One scan began at the fourth gap state and used the regular histogram formula wherever its three required counts were positive. The other began at the initial gaps of $2P_n$ and propagated individual decimal carries. The two used different sorting networks. The first 5,977 periods also agree with the archived census. The SHA-256 of the ASCII two-column CSV, including its header and LF line endings, is `bf98cdb04651fb2b3e49f2a88de1c32cbbf53f34705dc7708a60ef7fb8561a43`.

These data rule out every selection rule based solely on $m\bmod q$ for $1\le q\le19{,}957$. The four successful half-widths are 43, 59, 169 and 637. Compare 43 with $43+q$ in the census. Only $q=16,126,594$ can give another hit, and for these $59+q$ fails. At $q=19{,}958$ all four hits are alone in their residue classes on the tested interval. Eventual periodicity beyond that interval remains open.

Direct checks include ordinary integer digit extraction on finite controls, an uncontracted two-step coefficient on a closed set of 70 actual width-49 states, and all four observed positive widths by contraction. The optional inverse-layer check uses the system Integer Set Library.

~~~sh
python3 -I notes/scripts/shift7_width_parity.py
python3 -I notes/scripts/shift7_width_parity.py --layers
python3 -I notes/scripts/shift7_width_parity.py --width 1275
c++ -O3 -std=c++17 notes/scripts/verify_shift7_early_capture.cpp -o /tmp/shift7_early
/tmp/shift7_early
c++ -O3 -std=c++17 notes/scripts/shift7_merged_orbit.cpp -o /tmp/shift7_orbit
/tmp/shift7_orbit 49 40001 | cut -d, -f1,3 | sha256sum
~~~

The parity rule decides capture for each width and encodes the intermediate dynamics. Whether any width above 40,001 succeeds remains open. An elementary description of the successful widths in terms of familiar arithmetic properties also remains open. A near-miss count reproduces the number of successes through 40,001 and puts the expected number of further successes at 0.31–0.38. [Capture statistics](shift7-capture-statistics.md)
