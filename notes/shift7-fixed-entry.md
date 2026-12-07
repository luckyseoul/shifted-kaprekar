# How orbits enter a fixed point at odd shift-7 widths

At every odd decimal width $n\ge49$, the last word before a first fixed-point hit is a permutation of the fixed word, provided the orbit has taken at least two steps. The digit counts in that permutation are forced. Widths 339 and 1,275 share an additional three-step approach even though their two marked starts take 326 and 8,266 numerical steps respectively to arrive.

Write $n=2m+1$. For a padded word $x$, let $Q(x)_d=z_d$ count opposite pairs of sorted digits with difference $d$. Write $U(z)$ for the numerical shift-7 output, $H(z)$ for its digit histogram, and $T(z)=Q(U(z))$. The ten repdigits are excluded. The column map $U$ is injective on gap vectors, and every nonnegative gap vector of mass $m$ is realizable. A fixed gap vector $r$ gives the numerical fixed point $f=U(r)$. [Definitions and injectivity](shift7-width-period.md#constructing-the-matrix-from-decimal-carries)

## Every fixed point and every final step

All non-repdigit fixed gap vectors at odd $n\ge49$ belong to exactly one row. The five mirror sums are $s_i=z_i+z_{9-i}$ for $0\le i\le4$.

| Family | Fixed gap vector $r$ | Width and parameters | Mirror sums $s(r)$ |
|---|---|---|---|
| Cone | $(a,b-2a+1,b,4,2a,b-2a,b,2,b,2)$ | $n=10b-2a+19$, $a\ge0$, $b\ge\max(1,2a)$ | $(a+2,2b-2a+1,b+2,b+4,b)$ |
| $W$ | $(j-1,2,2j,1,2j+1,1,2j+1,1,2j-1,2)$ | $n=18j+15$, $j\ge2$ | $(j+1,2j+1,2j+1,2j+2,2j+2)$ |
| $7D$ | $(0,k,3,1,1,k,1,k+1,0,2)$ | $n=6k+19$, $k\ge5$ | $(2,k,k+4,2,k+1)$ |

For every row and every gap state $z$ of the same width, the exact entrance condition is

$$T(z)=r \quad\Longleftrightarrow\quad
 s(z)=s(r)\quad\text{and}\quad z_3,z_6,z_9>0.$$

**Why the digit counts agree.** The gap 9 starts the borrow in the low half, gap 6 clears it, and gap 3 starts the carry in the high half. With all three present, adding another gap in a mirror pair contributes the same two output digits whichever member is added. Reading digits 0 through 9 gives

$$H(z)=(2,s_3-2,s_4,s_4,s_3,s_2,s_1,2s_0,s_1+1,s_2).$$

The formula forces two zeros, equal counts of 2s and 3s, equal counts of 5s and 9s, and one more 8 than 6. Every listed root has all three gap counts positive. The displayed formula proves sufficiency and gives $H(z)=H(r)$ throughout the entrance set. If $F^2(x)=f$, injectivity of $U$ gives $T(Q(x))=r$. Hence $F(x)$ has exactly the digits of $f$, with multiplicities. Conversely, sorting any permutation of $f$ yields $f$ on the next step.

**Exhaustion.** The fixed-point verifier equates the column histogram with the histogram assembled from nested sorted pairs. It considers all 152,172 support and endpoint cases for odd shift 7. Nineteen cases are feasible before restricting the width. Exact integer-set equality at $m\ge24$ gives the three rows, including their boundary parameters. They are disjoint by $z_3$ and $z_8$. For necessity of the entrance condition, the verifier takes each entire parameterized family as a target. It enumerates all 512 nested choices of pair endpoints, then takes the inverse of the column histogram on 46 carry regions. Every non-repdigit support belongs to exactly one region. The union of these preimages equals the right-hand side of the entrance condition. Both comparisons use exact integer arithmetic over unbounded parameters. [Verifier](scripts/verify_shift7_targets.py) · [Column and pair formulas](structural-analysis.md#2-column-formulas-and-the-mirror-sum-reduction)

Two arithmetic counts follow.

- The number of direct gap predecessors of $r$, including $r$, is $s_0(s_1+1)(s_2+1)(s_3-1)(s_4+1)$. Split each mirror total into two counts. The split of $s_0$ must leave a positive $z_9$, and the split of $s_3$ must leave both parts positive. For the root reached at width 1,275 this gives **4,711,449,600** distinct predecessors. Each gives a distinct numerical word $U(z)$ with the digits of the root.
- Let $a_0$ be the least nonnegative residue of $9-m$ modulo 5. The cone contributes $1+\lfloor(m-9-9a_0)/45\rfloor$ roots. Its allowed $a$ are the integers congruent to $a_0$ modulo 5 between 0 and $\lfloor(m-9)/9\rfloor$. The displayed count is already nonnegative for $m\ge24$. Add one for $n\equiv15\pmod{18}$ and one for $n\equiv1\pmod6$ to count all roots. In particular $N(n+90)=N(n)+1$ at every odd $n\ge49$.

## A common three-step approach

Take any cone root $r$ with $a\ge5$, $b\ge2a$. Start from any gap state with $z_3,z_6,z_9>0$ and
$s(z)-s(r)=(-6,8,0,-6,4)$. Its next three gap vectors are as follows.

| Step | Gap vector minus $r$ |
|---:|---|
| 1 | $(-4,8,-2,-2,-8,10,0,2,-4,0)$ |
| 2 | $(0,0,2,-2,-4,4,2,-2,0,0)$ |
| 3 | $(0,0,0,0,0,0,0,0,0,0)$ |

Such starting states exist for every stated parameter. For the given sums take $(0,s_1,s_2,1,s_4,0,s_3-1,0,0,s_0)$. Set $a=5+u$, $b=2a+v$, with $u,v\ge0$. At each step the column histogram and the proposed next gap vector's paired-digit histogram are affine in $u,v$. Read the lower pair endpoints for gaps 0 through 9 as the digits of a string. The strings `5543332210`, `5543332210`, `5544332110` give equality at the three steps, coefficient by coefficient. At the last step the mirror sums already agree with the root. Direct decimal iteration places the two merged starts on this route at steps 322 and 8,262 at widths 339 and 1,275 respectively. The fixed numerical word follows the fixed gap vector one step later.

## An entire family the two starts miss

For $7D$ at every $k\ge6$, every gap state that eventually reaches the root does so within **three gap steps**, and some require all three. To verify the upper bound, start with the root and take successive exact inverse images, removing previously seen states at each step. The fourth layer is empty. The third contains $(k+3,k+1,2,0,0,k+3,0,0,0,0)$ for every $k\ge6$.

For both marked starts $2P_n$ and $S_n$, the fourth gap vector has $z_0=6$, whereas the $7D$ root has $z_0=0$. A start in its basin would already be fixed by then. At $k=5$ the width is 49 and direct decimal iteration reaches a cycle of period 51. Thus at every odd $n\ge49$ the two starts can reach only the cone or $W$ among the fixed points. [Definitions of the starts](balance-obstruction.md#four-balanced-starts) · [Fourth-step gap identities](scripts/verify_probe_merger.py)

## What the widths rule out

Across all **5,977 odd widths from 49 through 12,001**, the merged starts hit a fixed point at **87, 119, 339 and 1,275**. Width 87 reaches $W$. The other three reach the cone. Two cycle computations agree on every period and entry time. [Census](data/shift7-merged-orbits.csv) · [Reproduction commands](shift7-gap-return.md)

No union of three or fewer infinite forward arithmetic progressions can give the full set of capturing widths on this domain. One progression would have to contain two of the four known hits $u<v$ and would also contain $2v-u$. Each such continuation has a nontrivial period, independently checked with literal decimal iteration.

| Hits $u,v$ | $2v-u$ | Eventual period |
|---|---:|---:|
| 87, 119 | 151 | 190 |
| 87, 339 | 591 | 3,398 |
| 87, 1,275 | 2,463 | 15,544 |
| 119, 339 | 559 | 1,663 |
| 119, 1,275 | 2,431 | 22,517 |
| 339, 1,275 | 2,211 | 18,311 |

Even allowing any subset of residues, every rule based only on $m\bmod q$ fails for $1\le q\le5{,}957$. The four successful half-widths are 43, 59, 169 and 637. For each such $q$, compare $43$ with $43+q\le6000$. When the latter is another hit ($q=16,126,594$), compare $59$ with $59+q$ instead. Modulus 5,958 first fits this finite interval, where each hit is alone in its residue class. A later formula gives an exact binary coefficient for entry into the cone or $W$ at every odd width in this domain. A simple description of the successful widths and eventual periodicity after finitely many exceptions remain open. [Uniform parity criterion](shift7-width-parity.md) The visit density near the two entrance targets accounts for the number of successful widths, though not for which widths they are. [Capture statistics](shift7-capture-statistics.md)

~~~sh
python3 -I notes/scripts/verify_shift7_targets.py
python3 -I notes/scripts/verify_shift7_return.py
~~~

The unbounded comparisons use the system Integer Set Library (`libisl`). The census and orbit witnesses can be reproduced independently of that library.

An exhaustive finite audit uses ordinary column subtraction followed by a separate addition of the repdigit. It compares the entrance condition with the actual image of every non-repdigit gap state at widths 49, 51, 55 and 57, covering 309,565,252 states in total. The target lists for these controls come from the earlier fixed-point census.

~~~sh
c++ -O3 -std=c++17 notes/scripts/audit_shift7_entry.cpp -o /tmp/audit_shift7_entry
/tmp/audit_shift7_entry < notes/data/shift7_fixed_states_n48-181.txt
~~~
