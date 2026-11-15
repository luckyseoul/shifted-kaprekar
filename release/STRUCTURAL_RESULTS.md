# Complete classification of decimal repdigit-shifted Kaprekar maps

Nicholas Perry, Independent Researcher. ORCID [0009-0006-4412-4445](https://orcid.org/0009-0006-4412-4445). 15 November 2026.
Computer-assisted theorem. Novelty and priority remain unconfirmed.

**Abstract.** For n-digit decimal strings with leading zeros retained and a digit c, let F_{n,c}(x) = (D_n(x) - A_n(x) + cR_n) mod 10^n, where R_n = (10^n-1)/9. We prove, with computer assistance, that for n>=5 every non-repdigit start reaches one common non-repdigit fixed point exactly when (n,c) is (7,4), (13,7), or (22,7). The sharp maximum iteration counts are 22, 27, and 49. A width-uniform map on paired-difference multiplicities, explicit infinite fixed-point and cycle families, 375 finite witnesses, and three complete quotient graphs give the proof. A standard-library Python verifier rechecks every step.

## The exact result

Retain all n digits, including leading zeros. Write M=10^n, R=(M-1)/9,
and K_n(x)=D_n(x)-A_n(x), where D and A sort digits in descending and
ascending order. For a digit c in {0,...,9}, define

    F_{n,c}(x) = (K_n(x)+cR) mod M.

Universal means every non-repdigit start reaches the same non-repdigit
fixed point. This definition requires a fixed point, rather than an
attracting cycle of length greater than one.

**Classification theorem. For every integer n>=5 and every c in {0,...,9},
F_{n,c} is universal if and only if (n,c) is (7,4), (13,7), or (22,7).**

| n | c | Fixed attractor | Sharp maximum iterations | Attaining start |
|---:|---:|---:|---:|---:|
| 7 | 4 | 3974085 | 22 | 1000000 |
| 13 | 7 | 7642097543088 | 27 | 1111110000000 |
| 22 | 7 | 7654332108776443220988 | 49 | 7777777775000000000000 |

The sharp maximum is the largest, over non-repdigit starts x, of the least
k>=0 with F^k(x) equal to the attractor.

*Small widths.* We state the theorem for n>=5. The widths n<=4 are settled by
direct enumeration of all 10^n starts for every c, which the shipped verifiers
repeat (verify_small_widths.py). For n=1 there are no non-repdigit starts, and n=2 has no
universal pair. The only universal pairs are (3,0), with attractor 495, and
(4,0), with attractor 6174. These are the classical Kaprekar constants
[1,2,4,5]. Including them, the universal pairs with n>=2 are exactly (3,0),
(4,0), (7,4), (13,7), and (22,7). Eldridge and Sagong determined three-digit
convergence in every base [15], and Hasse and Prichett the four-digit case [5].
For n=2, Young's complete base-10 table for the two-digit routine with an added
number [11] agrees with our enumeration: adding 11=R_2 gives the fixed point 11
and the five-cycle (20,29,38,56,74), so (2,1) is not universal.

*Scope.* The classification concerns only the repdigit shifts cR_n,
c in {0,...,9}, with reduction modulo 10^n. Other added constants lie outside it
and can behave differently. Savić [10] adds the non-repdigit constants
k_n = 48, 88, 488, 888, ... (without modular reduction) and reports a single
attractor at every width n<=7 by direct verification; nothing here applies to
such constants.

The proof below is
unbounded: infinite fixed-point and cycle families exclude every sufficiently
large width, and explicit witnesses close every remaining negative case.
The three positive cases are proved by complete exact quotient graphs.

## Exact quotient and uniform map

Let m=floor(n/2), e=n mod 2, and sort the input digits as a_0>=...>=a_{n-1}.
The paired differences d_i=a_i-a_{n-1-i} satisfy
9>=d_0>=...>=d_{m-1}>=0, and

    K_n(x) = sum(d_i*(10^(n-1-i)-10^i), i=0,...,m-1).

In particular, F_{n,c}(x) depends on x only through its paired differences.
This reduction is classical [3,4,5,13]; Kahramanlar [18] gives a related
width-uniform reduction of the unshifted map to the floor(n/2) opposite-position
digit gaps.

Every such tuple is realized by the digits d_0,...,d_{m-1} followed by n-m
zeros. Indeed, sorted, this string has a_i=d_i for i<m and a_{n-1-i}=0, so its paired differences are exactly d_0,...,d_{m-1}. Thus this quotient is onto; it is deliberately many to one.
The nonzero difference tuples correspond exactly to non-repdigit starts;
there are C(m+9,9)-1 of them. Let z_j count the occurrences of difference j;
then z=(z_0,...,z_9) is equivalent to the sorted difference tuple.
Its entries are nonnegative integers with z_0+...+z_9=m. We call any such vector admissible, and every admissible vector is realized as above. In these coordinates all repdigits give the single state z=(m,0,...,0), which is not the zero vector. A start is a non-repdigit exactly when its state satisfies z_1+...+z_9>0 (sum of z_j over j=1,...,9 is positive); we call such z non-repdigit states.

Compute F directly by column arithmetic. From the units column upwards the
signed coefficients are

    c-d_0,...,c-d_{m-1}, [c when e=1], c+d_{m-1},...,c+d_0.

Start with carry zero. Output (coefficient+carry) mod 10 and replace the carry
by floor((coefficient+carry)/10). Discard the last carry. The resulting digit
histogram h is converted to the next difference counts by pairing its
smallest and largest remaining digits. This defines the width-uniform map
Phi_{c,e}(z). A constant-coefficient run settles after at most two carry
changes. The boundary κ=10, incoming carry=-1 needs both changes.
Here κ denotes the constant column coefficient. The reason: every
coefficient lies in [-9,18], so the carry stays in {-1,0,1}. On a run with
constant coefficient κ, the update g(k)=floor((κ+k)/10) is nondecreasing.
The carry sequence k, g(k), g(g(k)), ... is therefore monotone in the
three-element set {-1,0,1}, so it changes at most twice and is then constant.
For κ=10 the sequence -1, 0, 1, 1, ... uses both changes.

If Q is the difference-count quotient and U(z) the numeric output from a
realizer, then F=U composed with Q and Q(F(x))=Phi(Q(x)). A fixed non-repdigit state z lifts to
the numeric fixed point U(z), and distinct fixed non-repdigit states lift to distinct numeric
fixed points. Indeed, if Phi(z)=z then x=U(z) satisfies F(x)=U(Q(x))=U(Phi(z))=U(z)=x. If z and z' are distinct fixed states, then Q(U(z))=z and Q(U(z'))=z', so U(z) differs from U(z'). Since Q(U(z))=z satisfies z_1+...+z_9>0, U(z) is not a repdigit. A nontrivial quotient cycle lifts to a numeric cycle of the
same length, by the same argument applied to Q(U(z))=Phi(z). Consequently two distinct fixed non-repdigit states or one nontrivial cycle exclude
a universal fixed attractor. (The repdigit state (m,0,...,0) is always fixed, since every repdigit maps to the repdigit cR; it is never counted.)

*Terminology.* An affine state is a count vector whose entries are a*t+b in an
integer parameter t, with mass m=Lt+r. L is the period in m and r the residue.
A ray is such a family for t>=T. A cone is a multi-parameter family of fixed
vectors, such as those below. An affine identity is the statement
Phi(z(t))=z(t), or Phi(z_i(t))=z_{i+1}(t) for a cycle, for every t on a tail
where each varying column run is long enough for its carry to have settled.
The finitely many smaller parameter values (branch boundaries) are checked
with ordinary integers. A tail cutoff is the least width from which every
larger width of the given parity is covered.

## Three explicit fixed cones

These families provide a structural reason why larger widths cannot be
universal for the remaining shifts. All parameters are integers. Coordinates
are ordered z_0,...,z_9.

### Shift 1, odd widths

For a>=0 and 0<=b<=2a,

    z = (a,2,0,0,b+3,2a-b,2,0,b,2)
    m = 3a+b+9, e=1

is fixed. For any z with z_9>0, put s_j=z_j+z_{9-j}, j=0,...,4. At c=1,e=1,
the exact output digit histogram is

    h = (2, 2s_0-2, s_1+1, s_2, s_3, s_4, s_4, s_3, s_2, s_1).

For the displayed family this becomes

    h = (2,2a+2,b+3,0,2,2a+3,2a+3,2,0,b+2).

Pairing extremes gives, in order, two differences 9, b differences 8,
two differences 6, 2a-b differences 5, b+3 differences 4, two differences 1,
and a differences 0. This is exactly z. No extrapolation from sampled
lengths is involved.

Taking m=3t+r, r=0,1,2, a=t-3 and b=r supplies a fixed state for every
m>=12. A second set of fixed states is:

    r=0: (t-2,2,0,0,0,0,0,2,2t-4,2)
    r=1: (t-1,2,0,0,0,0,0,0,2t-2,2)
    r=2: (t-1,0,1,0,2,2t-2,0,0,1,1).

For every t>=4 each is fixed and differs from the first family. Exact affine
identities certify the tails; any initial branch-boundary value is checked
by ordinary integer arithmetic. Literal fixed pairs at n=19,21,23 extend the
two-fixed-point statement to every odd n>=19. Nontrivial cycles at the seven
odd widths 5,...,17 close the other cases. Even c=1 is excluded by
a persistent seven-cycle at n=2m,m>=4, and the fixed pair 081932,742875 at n=6.
Hence shift 1 is never universal for n>=5. All of these data are listed in Appendix B.

### Shift 4, both parities

For e in {0,1}, a>=1 and 1<=b<=2a+e, put d=2a-b+1+e. Then

    z = (a,2,b,d,b,d,b,0,2a-1+e,2)
    m = 7a+b+5+3e

is fixed. Its output digit histogram is

    h = (2,2a-1+e,b,2a+1+e,2a+3+e,
         2a+2+e,b,2a+1+e,2a+1+e,2a+1+e).

Pairing extremes successively gives multiplicities
z_9=2, z_8=2a-1+e, z_7=0, z_6=b, z_5=d, z_4=b, z_3=d, z_2=b, z_1=2, z_0=a.
All selected counts are nonnegative under the stated bounds.
The bound b<=2a+e (so d>=1) is needed: with d=0 the vector is not fixed.

Write B=5+3e. At each mass m, choose

    a=floor((m-B-1)/7), b=m-7a-B,

and also a-1,b+7. The latter has the same mass. Once both parameter pairs
meet the displayed inequalities they give distinct fixed points. Residue
arithmetic modulo 7 shows that this holds for every m>=62 when e=0 and
every m>=65 when e=1. The corresponding width cutoffs are 124 and 131.

### Shift 7, both parities

For a>=1-e and b>=max(1,2a-1+e),

    z = (a,b-2a+2-e,b,4,2a-1+e,b-2a+1-e,b,2,b,2)
    m = 5b-a+10-e

is fixed. Write q=b-2a+1-e and v=2a-1+e, so b=q+v. Its output histogram is

    h = (2,b+2,b,b,b+4,b+2,b+q+1,v+4,b+q+2,b+2).

Greedy pairing gives, in order, z_9=2, z_8=b, z_7=2, z_6=b, z_5=q, z_4=v,
z_3=4, z_2=b, z_1=q+1, and z_0=a. This is exactly the prescribed z.

At each m, choose a in one residue modulo 5 so that b=(m+a-10+e)/5 is
integral, then use a+5,b+1 as a second solution of the same mass. For e=0,
choose a in {1,...,5}; for e=1 choose a in {0,...,4}. Applying the parameter
inequalities in the five residue classes gives two distinct fixed points
at every m>=91 when e=0 and m>=86 when e=1. The width cutoffs are 182 and 173.

The machine certificate expresses these simple cones as 24 pairs of
affine rays: 14 pairs modulo 7 for shift 4, and ten pairs modulo 5 for shift 7.
The primary checker verifies each identity coefficient by coefficient over
its full unbounded tail, with ordinary checks for any preceding boundary.
The discovery's completeness is not required.

## Exhausting every negative case

Competing fixed families (Appendix A) exclude c=0,2,3,5,6,8,9 at all
widths n>=5. Their two-fixed-point tail cutoffs are:

| c | Even n at least | Odd n at least |
|---:|---:|---:|
| 0 | 10 | 19 |
| 2 | 20 | 21 |
| 3 | 28 | 23 |
| 5 | 10 | 11 |
| 6 | 12 | 13 |
| 8 | 22 | 19 |
| 9 | 10 | 5 |

All smaller n>=5 in these seven classes have 73 explicit negative witnesses.
Consequently, for every n>=5 a universal shift satisfies c in {1,4,7}, that is, c≡1 (mod 3). We do not have a conceptual explanation of this congruence; it follows from the families and witnesses.
Shift 1 adds ten finite odd-width cases and one even boundary case.
For c=4 and c=7 the cutoffs are:

| c | Even n at least | Odd n at least | Period in m |
|---:|---:|---:|---:|
| 4 | 124 | 131 | 7 |
| 7 | 182 | 173 | 5 |

Every smaller negative c4/c7 case has a literal cycle or a pair of fixed
points: 291 parameter cases, zero unresolved cases. Each is verified by
sorting its decimal digits and applying the exact original map. Completeness
is checked against the tail cutoffs, excluding exactly the three claimed
positive pairs. The full negative proof contains 375 finite parameter
witnesses. No assumption is made that a failed random search is a proof.
Each finite witness is either a non-repdigit cycle of length at least two
or two distinct non-repdigit fixed points, given as literal n-digit strings.
The counts are as follows.

- **Seven shifts c=0,2,3,5,6,8,9:** 73 witnesses, one for each width
  5<=n<cutoff.
- **Shift 1:** 11 cases, namely the odd widths 5,...,23 and n=6.
- **Shifts 4 and 7:** 291 cases. There are 122 widths below the c=4 cutoffs
  and 172 below the c=7 cutoffs. Removing the three positives leaves
  121+170=291.

In total 73+11+291=375. The 291 c4/c7 witnesses are in
remaining-finite-witnesses.json.

## Positive graphs and sharp bounds

The three positive cases have 219,5004,167959 non-repdigit quotient states
(those with z_1+...+z_9>0).
The verifier constructs every state, computes every edge, checks the stated
fixed point, and assigns hitting depth h(root)=0, h(z)=1+h(Phi(z)). It rejects
an escape to the repdigit state z=(m,0,...,0) or any competing cycle. The maximum depths are
21,26,48, yielding numeric bounds of 22,27,49 by the quotient factorization.
The explicit starts in the theorem table attain these bounds. For the unshifted
map, exact maximum step counts were determined for four digits in every base by
Devlin and Zeng [16] and for two digits by Yamagami [17].

The n=22 case also passed an independent full graph implementation using
weak compositions, column-count transitions checked against ordinary
integer arithmetic on every edge, and indegree peeling. Exact input coverage
is 10^n-10, not a claim that each numeric start was separately brute-forced.
The ten repdigits all map to cR, which is their one fixed point.

## Independent audit and reproducibility

The complete standalone Python verifier embeds the readable code and all
required certificates. It needs no external files, solver, or nonstandard
packages. Run with assertions enabled:

    python3 standalone_results_verifier.py

It rechecks 114 unbounded fixed identities, seven unbounded cycle edges,
375 finite negative cases, and all three positive graphs, and it enumerates
every start for n<=4 and every c, confirming that the only small-width
universal pairs are (3,0) and (4,0). It passed from an
unrelated working directory. The modular version is
verify_complete_classification.py; build_standalone.py rebuilds the embedded
file from the human-readable sources and JSON.

An optional second encoding uses cumulative digit counts H_j=sum_{b<j}h_b.
It computes the next difference multiplicity using index-interval intersections:

    z'_d = sum over a=0,...,9-d of max(0,
      min(H_{a+1}, n-H_{a+d}, m)
      - max(H_a, n-H_{a+d+1}, 0)).

This avoids the primary greedy pairing algorithm. All 199 unbounded
counterexample queries are UNSAT under Z3 4.13.3.0. They comprise 114 fixed-state queries, seven cycle-edge queries, and 78 distinctness queries. The exact integer models
are regenerated from the certificates by audit_complete_smt.py. Any small
parameters preceding a settled-carry tail are checked with ordinary decimal
integers. The primary checker and the independent symbolic audit agree.
These are reproducible computational checks, not external peer review.
Galochkin [19] proves that Kaprekar cycle lengths are unbounded in base 12,
using an explicit parametric family of cycles certified with digit-multiplicity
indices and exact affine arithmetic, a similar style of computer-assisted proof. Chen, Ono, Schwartz, and Thakur [20] describe
four-digit Kaprekar dynamics in odd bases and report Lean/mathlib
formalizations of their results.

## Scope and remaining questions

The all-width classification is complete for this exact decimal map and
repdigit shifts. A short conceptual account of why the finite exceptions
are exactly the three listed pairs remains desirable. Arbitrary additive
shifts, different bases, and altered overflow conventions are outside the
statement. The paired-difference reduction is standard in Kaprekar theory [3,4,5];
we do not claim that technique as new. For c=0 the result is consistent with the classical determination of all decadic Kaprekar constants [4]. For other bases and variants of the routine see [6,7,8]. Related c=0 counts and fixed points are in OEIS A164733, A164731, and A099009 [9]. Dolan [12] classifies all base-10 Kaprekar fixed points into five infinite families; Lapenta and Ludington [13] give an algorithm for fixed points at every width and base, and Ludington [14] bounds Kaprekar constants. Additive constants were studied by Young [11] for two digits and by Savić [10] for non-repdigit constants; see the scope note after the theorem. Targeted exact-number and operator
searches have not established prior publication or its absence. Novelty
and priority remain unconfirmed. AI assistance was used in the research,
implementation, and preparation.

## References

1. D. R. Kaprekar, Another solitaire game, *Scripta Mathematica* 15 (1949), 244–245.
2. D. R. Kaprekar, An interesting property of the number 6174, *Scripta Mathematica* 21 (1955), 304.
3. G. D. Prichett, Terminating cycles for iterated difference values of five digit integers, *J. Reine Angew. Math.* 303/304 (1978), 379–388. doi:10.1515/crll.1978.303-304.379
4. G. D. Prichett, A. L. Ludington, and J. F. Lapenta, The determination of all decadic Kaprekar constants, *Fibonacci Quart.* 19 (1981), no. 1, 45–52. doi:10.1080/00150517.1981.12430124
5. H. Hasse and G. D. Prichett, The determination of all four-digit Kaprekar constants, *J. Reine Angew. Math.* 299/300 (1978), 113–124. doi:10.1515/crll.1978.299-300.113
6. A. Yamagami and Y. Matsui, On some formulas for Kaprekar constants, *Symmetry* 11 (2019), no. 7, 885. doi:10.3390/sym11070885
7. A. Kay and K. Downes-Ward, Fixed points and cycles of the Kaprekar transformation: 1. Odd bases, *J. Integer Seq.* 25 (2022), Article 22.6.7.
8. B. Bajorska-Harapińska, M. Pleszczyński, M. Różański, M. Szweda, and R. Wituła, Generalizations of Kaprekar's transformations and Kaprekar-style transformations, in *Selected Problems on Experimental Mathematics*, Wydawnictwo Politechniki Śląskiej, Gliwice, 2017, 233–258.
9. OEIS Foundation Inc., The On-Line Encyclopedia of Integer Sequences, https://oeis.org: A099009 (fixed points of the Kaprekar mapping), A164731 (number of cycles of n-digit numbers under the Kaprekar map), A164733 (number of n-digit fixed points under the Kaprekar map).
10. N. Savić, A modified Kaprekar process with uniquely determined accumulation points, Zenodo preprint, 10 May 2026. doi:10.5281/zenodo.20101403, https://zenodo.org/records/20101403
11. A. L. Young, A variation on the two-digit Kaprekar routine, *Fibonacci Quart.* 31 (1993), no. 2, 138–144. doi:10.1080/00150517.1993.12429303
12. S. Dolan, A classification of Kaprekar constants, *Math. Gaz.* 95 (2011), no. 534, 437–443. doi:10.1017/S0025557200003533
13. J. F. Lapenta and A. L. Ludington, An algorithm to determine self-producing r-digit g-adic integers, *J. Reine Angew. Math.* 310 (1979), 100–110. doi:10.1515/crll.1979.310.100
14. A. L. Ludington, A bound on Kaprekar constants, *J. Reine Angew. Math.* 310 (1979), 196–203. doi:10.1515/crll.1979.310.196
15. K. E. Eldridge and S. Sagong, The determination of Kaprekar convergence and loop convergence of all three-digit numbers, *Amer. Math. Monthly* 95 (1988), no. 2, 105–112. doi:10.1080/00029890.1988.11971976
16. P. Devlin and T. Zeng, Maximum distances in the four-digit Kaprekar process, *Integers* 21 (2021), Paper A97. arXiv:2010.11756
17. A. Yamagami, On 2-adic Kaprekar constants and 2-digit Kaprekar distances, *J. Number Theory* 185 (2018), 257–280. doi:10.1016/j.jnt.2017.09.004
18. M. Kahramanlar, An ordered-gap simplex reduction for Kaprekar dynamics in arbitrary digit length and base, Zenodo preprint, 21 July 2026. doi:10.5281/zenodo.21472305, https://zenodo.org/records/21472305
19. D. A. Galochkin, Unbounded periods for the Kaprekar transformation in base twelve, Zenodo preprint, 16 October 2026. doi:10.5281/zenodo.23410427, https://zenodo.org/records/23410427
20. E. Chen, K. Ono, R. E. Schwartz, and D. Thakur, Four-digit Kaprekar dynamics in odd bases, *J. Integer Seq.* 29 (2026), Article 26.4.7. https://cs.uwaterloo.ca/journals/JIS/VOL29/Ono/ono3.html (preprint: arXiv:2606.20439).

## Appendix A. Families and witnesses for c=0,2,3,5,6,8,9

Each row gives two distinct affine fixed states of Phi_{c,e} with mass
m=Lt+r, valid for every t from the stated value. Together, for each (c,e),
the rows cover every m from the tail cutoff onward. Data from
global-mod3-obstruction-certificate.json.

| c | parity e | m = | from t ≥ | fixed vector 1 | fixed vector 2 |
|---:|---:|---|---:|---|---|
| 0 | 0 | 3t | 1 | (t,0,0,0,0,2t,0,0,0,0) | (0,0,1,3t-2,0,0,1,0,0,0) |
| 0 | 0 | 3t+1 | 2 | (0,1,0,3t-3,0,1,0,1,0,1) | (0,0,1,3t-1,0,0,1,0,0,0) |
| 0 | 0 | 3t+2 | 1 | (0,1,0,3t-2,0,1,0,1,0,1) | (0,0,1,3t,0,0,1,0,0,0) |
| 0 | 1 | 3t | 3 | (0,1,1,3t-8,1,1,1,1,1,1) | (0,0,1,3t-4,1,0,1,0,1,0) |
| 0 | 1 | 3t+1 | 2 | (0,0,1,3t-3,1,0,1,0,1,0) | (t,0,0,0,0,2t+1,0,0,0,0) |
| 0 | 1 | 3t+2 | 3 | (0,1,1,3t-6,1,1,1,1,1,1) | (0,0,1,3t-2,1,0,1,0,1,0) |
| 2 | 0 | 3t | 4 | (t-2,0,2,0,2,2t-4,0,0,1,1) | (0,0,1,3t-2,0,0,1,0,0,0) |
| 2 | 0 | 3t+1 | 3 | (t-2,1,1,1,1,0,2t-3,0,1,1) | (0,0,1,3t-1,0,0,1,0,0,0) |
| 2 | 0 | 3t+2 | 2 | (t-1,1,0,1,1,0,2t-2,1,0,1) | (0,0,1,3t,0,0,1,0,0,0) |
| 2 | 1 | 3t | 4 | (t-3,1,1,1,2,2t-4,0,0,1,1) | (t-2,1,0,1,1,0,2t-3,1,0,1) |
| 2 | 1 | 3t+1 | 3 | (0,0,t,0,t,0,1,0,t-1,1) | (0,0,t,0,t,1,0,0,t-1,1) |
| 2 | 1 | 3t+2 | 3 | (0,0,t,1,t-1,1,0,1,t-1,1) | (t-2,1,1,1,1,0,2t-2,0,1,1) |
| 3 | 0 | 3t | 4 | (t-2,0,1,2,0,3,2t-6,0,1,1) | (0,t,0,0,0,t,0,t-1,1,0) |
| 3 | 0 | 3t+1 | 5 | (2,t-3,0,0,4,t-3,0,t,1,0) | (1,t-2,2,1,0,t-1,0,t-2,1,1) |
| 3 | 0 | 3t+2 | 4 | (t-2,1,0,3,0,3,2t-6,1,1,1) | (1,t-1,0,0,2,t-1,0,t,1,0) |
| 3 | 1 | 3t | 4 | (t-3,1,0,3,0,3,2t-7,1,1,1) | (0,t-2,2,2,0,t-2,0,t-2,0,2) |
| 3 | 1 | 3t+1 | 4 | (t-2,0,1,2,0,3,2t-5,0,1,1) | (1,t-2,0,0,3,t-2,0,t,1,0) |
| 3 | 1 | 3t+2 | 2 | (0,t,0,1,1,t-1,0,t,0,1) | (0,t,0,0,1,t,0,t,1,0) |
| 5 | 0 | t | 5 | (t-4,1,1,0,0,1,0,0,0,1) | (t-3,0,1,0,1,0,0,0,0,1) |
| 5 | 1 | t | 5 | (t-4,1,1,0,0,1,0,0,0,1) | (t-3,0,1,0,1,0,0,0,0,1) |
| 6 | 0 | t | 6 | (t-5,1,0,1,1,0,0,1,0,1) | (t-4,1,0,0,1,0,1,0,0,1) |
| 6 | 1 | t | 6 | (t-5,1,0,1,1,0,0,1,0,1) | (t-4,1,0,0,1,0,1,0,0,1) |
| 8 | 0 | 3t | 4 | (t-3,1,2,0,1,1,2t-5,1,0,2) | (t-2,1,2,0,0,0,0,2t-3,0,2) |
| 8 | 0 | 3t+1 | 4 | (t-3,2,1,1,0,1,2t-4,1,0,2) | (t-2,1,0,2,0,2,2t-5,1,1,1) |
| 8 | 0 | 3t+2 | 3 | (t-1,0,1,1,0,2,2t-3,0,1,1) | (t,0,0,1,0,0,0,2t,0,1) |
| 8 | 1 | 3t | 2 | (t-1,0,0,1,0,0,0,2t-1,0,1) | (0,0,0,3t-2,0,0,1,0,1,0) |
| 8 | 1 | 3t+1 | 3 | (t-2,1,2,0,0,0,0,2t-2,0,2) | (0,0,0,3t-1,0,0,1,0,1,0) |
| 8 | 1 | 3t+2 | 3 | (t-2,1,0,2,0,2,2t-4,1,1,1) | (0,0,0,3t,0,0,1,0,1,0) |
| 9 | 0 | t | 5 | (0,1,0,0,0,1,0,1,1,t-4) | (0,1,0,t-4,0,1,0,1,1,0) |
| 9 | 1 | t | 2 | (0,0,0,0,0,0,1,0,0,t-1) | (0,0,0,0,0,1,0,0,0,t-1) |

Finite witnesses below the cutoffs (73):

| n | c | Witness |
|---:|---:|---|
| 5 | 0 | cycle of length 4 through 74943 |
| 6 | 0 | fixed points 549945 and 631764 |
| 7 | 0 | cycle of length 8 through 8649432 |
| 8 | 0 | fixed points 63317664 and 97508421 |
| 9 | 0 | fixed points 554999445 and 864197532 |
| 11 | 0 | cycle of length 5 through 96641975331 |
| 13 | 0 | cycle of length 5 through 9766419753321 |
| 15 | 0 | fixed points 555549999944445 and 864333197666532 |
| 17 | 0 | fixed points 86433331976666532 and 98765420987543211 |
| 5 | 2 | cycle of length 3 through 04194 |
| 6 | 2 | cycle of length 3 through 062174 |
| 7 | 2 | cycle of length 3 through 0851854 |
| 8 | 2 | cycle of length 4 through 07421964 |
| 9 | 2 | cycle of length 9 through 055419884 |
| 10 | 2 | fixed points 1965308743 and 2044219933 |
| 11 | 2 | cycle of length 2 through 09543209844 |
| 12 | 2 | fixed points 205432209833 and 207543098633 |
| 13 | 2 | fixed points 1986532087543 and 2085432098533 |
| 14 | 2 | fixed points 20865430987533 and 20884421995533 |
| 15 | 2 | fixed points 207664419977633 and 208664419977533 |
| 16 | 2 | fixed points 1988653220875543 and 2076654309877633 |
| 17 | 2 | fixed points 20886543209875533 and 20976544199876433 |
| 18 | 2 | fixed points 207766442199776633 and 208866442199775533 |
| 19 | 2 | fixed points 1988865322208755543 and 2077665432098776633 |
| 5 | 3 | cycle of length 2 through 08276 |
| 6 | 3 | cycle of length 2 through 175085 |
| 7 | 3 | cycle of length 3 through 1853075 |
| 8 | 3 | cycle of length 3 through 19750865 |
| 9 | 3 | cycle of length 5 through 054432206 |
| 10 | 3 | cycle of length 8 through 1086329756 |
| 11 | 3 | fixed points 20874318755 and 30764319854 |
| 12 | 3 | fixed points 208844217755 and 316653309944 |
| 13 | 3 | cycle of length 2 through 2088543207755 |
| 14 | 3 | cycle of length 2 through 20985433207655 |
| 15 | 3 | cycle of length 2 through 309775432088654 |
| 16 | 3 | fixed points 2108774331887555 and 3206664331999544 |
| 17 | 3 | fixed points 21088744321877555 and 31087644321987554 |
| 18 | 3 | fixed points 210888444221777555 and 318886653309977744 |
| 19 | 3 | fixed points 3308665543210997534 and 3309666543209996534 |
| 20 | 3 | fixed points 32088655433210977544 and 33097665442209986534 |
| 21 | 3 | fixed points 211087774333188875555 and 319888665333099777644 |
| 22 | 3 | fixed points 2110887744332188775555 and 3208886664331999777544 |
| 24 | 3 | fixed points 211088884444222177775555 and 319988866533330997776644 |
| 26 | 3 | fixed points 21110877774333318888755555 and 32108886554433221097775544 |
| 5 | 5 | cycle of length 3 through 19509 |
| 6 | 5 | cycle of length 3 through 195509 |
| 7 | 5 | cycle of length 3 through 1955509 |
| 8 | 5 | fixed points 49755306 and 50764296 |
| 9 | 5 | fixed points 497555306 and 507654296 |
| 5 | 6 | cycle of length 2 through 41609 |
| 6 | 6 | cycle of length 2 through 330200 |
| 7 | 6 | cycle of length 2 through 4176509 |
| 8 | 6 | cycle of length 2 through 33302000 |
| 9 | 6 | fixed points 540864188 and 630765197 |
| 10 | 6 | fixed points 6307665197 and 6409753187 |
| 11 | 6 | fixed points 63076665197 and 64097653187 |
| 5 | 8 | cycle of length 2 through 61851 |
| 6 | 8 | cycle of length 2 through 539732 |
| 7 | 8 | fixed points 7518520 and 8618509 |
| 8 | 8 | cycle of length 4 through 31997754 |
| 9 | 8 | cycle of length 2 through 753987320 |
| 10 | 8 | fixed points 7742884300 and 8661885109 |
| 11 | 8 | fixed points 75221855520 and 87520865199 |
| 12 | 8 | fixed points 875309764199 and 886109766089 |
| 13 | 8 | fixed points 7522218555520 and 8666188851109 |
| 14 | 8 | cycle of length 2 through 77552088652200 |
| 15 | 8 | fixed points 752222185555520 and 777432888443000 |
| 16 | 8 | fixed points 8666618888511109 and 8754420886533199 |
| 17 | 8 | fixed points 75222221855555520 and 87644219875533099 |
| 18 | 8 | fixed points 877552108866521999 and 886543109766432089 |
| 20 | 8 | fixed points 77774332888844430000 and 87654421988755332099 |
| 6 | 9 | cycle of length 2 through 991700 |
| 8 | 9 | cycle of length 2 through 99917000 |

## Appendix B. Shift 1 data

Odd widths, m=3t+r, valid for t>=4 (n>=25). The first column is the second
set of states above; the second is the two-parameter family with a=t-3, b=r.

| m = | from t ≥ | fixed vector 1 | fixed vector 2 |
|---|---:|---|---|
| 3t | 4 | (t-2,2,0,0,0,0,0,2,2t-4,2) | (t-3,2,0,0,3,2t-6,2,0,0,2) |
| 3t+1 | 4 | (t-1,2,0,0,0,0,0,0,2t-2,2) | (t-3,2,0,0,4,2t-7,2,0,1,2) |
| 3t+2 | 4 | (t-1,0,1,0,2,2t-2,0,0,1,1) | (t-3,2,0,0,5,2t-8,2,0,2,2) |

Finite odd widths:

| n | c | Witness |
|---:|---:|---|
| 5 | 1 | cycle of length 6 through 06052 |
| 7 | 1 | cycle of length 2 through 0880332 |
| 9 | 1 | cycle of length 2 through 065308652 |
| 11 | 1 | cycle of length 2 through 08653086532 |
| 13 | 1 | cycle of length 3 through 1022211099912 |
| 15 | 1 | cycle of length 3 through 087654209765432 |
| 17 | 1 | cycle of length 2 through 09775532098664422 |
| 19 | 1 | fixed points 1077555220996664412 and 1099882211099332212 |
| 21 | 1 | fixed points 108765542209976654312 and 109999221111099222212 |
| 23 | 1 | fixed points 09666655311110866555522 and 10886654422099776553312 |

Even widths: the seven-cycle, with mass m=t for every t>=4 (n=2t>=8), is

1. (0,0,0,t-2,0,0,1,0,1,0)
2. (0,0,0,t-2,1,0,1,0,0,0)
3. (0,1,1,t-3,1,0,0,0,0,0)
4. (0,0,1,t-3,0,1,0,0,1,0)
5. (0,1,0,t-3,0,1,0,1,0,0)
6. (0,1,0,t-3,1,0,0,0,1,0)
7. (0,1,0,t-3,0,0,1,0,1,0)

At n=6, 081932 and 742875 are both fixed.
