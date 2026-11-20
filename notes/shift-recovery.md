# What survives a free choice of Kaprekar shifts?

Among five-digit non-repdigits, the nine positive shifts have a common trap of **252 numbers**. Every start enters it under any sequence that uses a shift other than 9 infinitely often. Every orbit that stays outside forever eventually repeats **98900** under shift 9. Each member of the trap can also be forced from all starts by a suitable finite word. Thus 83951 is one of 252 possible endpoints.

There is a width-independent constraint on this choice. At every decimal width $n\ge3$, an output determines both the last shift and the paired digit differences of its input. At five digits the trap consequently splits into nine disjoint groups of 28, one for each possible last shift.

## Recovering the last shift in every width

Retain leading zeros. Write $K(x)$ for the decreasing digit sort minus the increasing digit sort, $M=10^n$, $R_j=(10^j-1)/9$, and $F_c(x)=(K(x)+cR_n)\bmod M$, with $0\le c\le9$. Put $m=\lfloor n/2\rfloor$, $P=10^m$, $B=10^{n-m}$ and $L=10^{m-1}$.

Pair the largest digit with the smallest, then the second largest with the second smallest, and so on. The $m$ differences form a nonincreasing decimal word with value $A$. Write $V(A)$ for its width-$m$ reversal. Pairing the positional weights gives $K(x)=BA-V(A)$. Every such word occurs, since appending $n-m$ zeros to it realizes its differences. The zero word is included and corresponds to repdigit inputs.

**Spacing theorem.** For $n\ge2$, form one residue $9K(x)\bmod M$ for each different paired-difference word. The least circular distance between two of these residues is

$$
\delta_{2m}=10^{m-1}+4,\qquad \delta_{2m+1}=11\cdot10^{m-1}+8.
$$

Since $9R_n=M-1$, shifting by $c$ changes this residue to $9F_c(x)\equiv 9K(x)-c\pmod M$. Each word therefore occupies ten consecutive positions ending at its residue. For $n\ge3$ the spacing exceeds nine, so the ten-position intervals are disjoint. The interval determines $A$ and the position in it determines $c$. Multiplication by nine permutes the residues modulo $M$.

In particular, for $n\ge3$ a set $C$ of shifts has exactly $|C|\bigl(\binom{m+9}{9}-1\bigr)$ distinct one-step outputs from non-repdigit starts. Each output admits a short inverse test. For each $c$, compute $k=(y-cR_n)\bmod M$ and $a=\lceil k/B\rceil$. Retain $a$ if it fits in $m$ digits, its padded digits are nonincreasing and $Ba-V(a)=k$. This works because $0\le V(a)<B$. For example, **83951** recovers only $c=9$ and $A=84$, giving $K=83952$. Width two admits a collision, $F_1(10)=F_6(60)=20$.

### Proof of the spacing

Take distinct words $A,A'$ and set $\Delta A=A'-A$ and $\Delta V=V(A')-V(A)$. Every integer representative of the difference of their residues takes the form

$$
B s-9\Delta V,\qquad s=9\Delta A-jP,\quad j\in\mathbb Z .
$$

We have $s\ne0$ since $P$ is coprime to nine and $0<|\Delta A|<P$. Swapping the words and reversing the sign of $j$ lets us take $s>0$. If $s\ge10$, the absolute value is at least $10B-9(P-1)$, already larger than the claimed minimum for either parity.

For $1\le s\le9$ we have $A'\equiv A-sR_m\pmod P$. In this subtraction either no column borrows or every column borrows. To see this, work right to left. If the units digit needs no borrow, all larger digits also suffice. If a borrow ever stops, let $a,b$ be the adjacent digits of $A$ at that boundary, with $a$ on the left. The left output digit is $a-s-1$, and the right output digit is at least $b-s-1+10$. The right digit is then larger by at least $10-(a-b)>0$, contradicting the required order in $A'$.

With no borrows, $\Delta V=-sR_m$ and the distance representative is $s(B+P-1)$. With all columns borrowing, the units digit increases by $10-s$ and every other digit by $9-s$, giving $\Delta V=(9-s)R_m+L$. Hence the signed representative is

$$
\begin{cases}
(20s-99)L+9-s & n=2m,\\
(110s-99)L+9-s & n=2m+1.
\end{cases}
$$

For even width the expression increases with $s$, crossing zero between 4 and 5. At 4 it is $-19L+5$ and at 5 it is $L+4$, with the smaller absolute value at 5. For odd width it is positive and increasing, starting at $11L+8$ when $s=1$. The no-borrow case is larger in both parities.

Both bounds are attained. Take $A$ to be $m-1$ copies of 1 followed by 0, and $A'$ to consist of $m$ copies of $10-s$. Then $A'-A=P-sR_m$, every column borrows, and $j=9-s$ gives the indicated $s$. Use $s=5$ at even width and $s=1$ at odd width. At widths $n\ge4$ both witnesses are nonzero.

## The five-digit trap with all nine positive shifts

Let $U$ consist of the 54 subtractions of the 99,990 non-repdigit five-digit starts. On $U$, draw the nine edges $T_c(u)=K((u+cR_5)\bmod 10^5)$. For each $u$ let $L(u)$ contain everything reachable from $u$, including $u$. Define $S=\bigcap_{u\in U}L(u)$. This definition chooses neither an order nor an endpoint. For any $v\in S$ we have $L(v)=S$. Indeed, every start reaches $v$ and hence anything reachable from $v$, while every member of $S$ is reachable from $v$ by definition.

The intersection contains exactly the following 28 paired-difference words. The ranges include both endpoints.

| First digit | 3 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|
| Second digit | 2 | 2–4 | 1–5 | 1–6 | 2–7 | 2–8 |

The numeric trap is $H=\{(u+cR_5)\bmod 10^5:u\in S,\ 1\le c\le9\}$. Its 252 members reach one another and every shift preserves $H$. Indeed, the subtraction of any member of $H$ lies in $S$, from which every $u\in S$ can be reached before choosing the final shift. Every start can reach $H$, so it is the unique minimal nonempty set closed under all nine shifts.

To test for orbits that can avoid $H$, inspect every edge leaving $u\in U\setminus S$ and ask whether its successor can return to $u$. Exactly one such edge lies on a cycle, the loop at $u=98901$ with $c=9$. A path avoiding $S$ forever must eventually stay on this loop. The corresponding number is 98900. Its digits also explain the loop directly, since $99800-00899-1=98900$ and adding 99999 is subtracting one modulo $10^5$.

The same digit pattern gives a shift-9 fixed point at every odd width $n=2m+1\ge3$. The number $x=P(10P-11)$ has $m$ nines, one eight and $m$ zeros. Its paired differences are all nine, so $K(x)=(10P-1)(P-1)=x+1$ and $F_9(x)=x$.

Finally, one word can send every start to any prescribed member of $H$. Test each unordered pair in $U$ for a common shift taking it to equal states or to an already mergeable pair. The counts at shortest lengths 1 through 4 are **192, 716, 513, 10**. These account for all $\binom{54}{2}=1431$ distinct pairs. Successively merging any two states in the current image strictly decreases its size, giving one word that sends all subtractions to a single state. That state lies in $S$ since every start reaches it. A path within $S$ and one final shift then give any desired member of $H$. Conversely, a word applied to a start already in $H$ stays in $H$, so no other number is a possible common endpoint.

## Verification

Run `python3 -I notes/scripts/verify_shift_recovery.py` from the repository root (Python 3.10+). It constructs the five-digit graph from literal digit sorts of all 100,000 strings. It also checks the spacing and its witnesses on all 999,360 paired-difference words across widths 2 through 24 and applies the inverse test to every one-step output at widths 3 through 10.
