# Complete classification of decimal repdigit-shifted Kaprekar maps

Nicholas Perry, Independent Researcher. 15 November 2026.
Computer-assisted theorem. Novelty and priority remain unconfirmed.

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

The previous n<=32 restriction has been removed. The proof below is
unbounded: infinite fixed-point and cycle families exclude every sufficiently
large width, and explicit witnesses close every remaining negative case.
The three positive cases are proved by complete exact quotient graphs.

## Exact quotient and uniform map

Let m=floor(n/2), e=n mod 2, and sort the input digits as a_0>=...>=a_{n-1}.
The paired differences d_i=a_i-a_{n-1-i} satisfy
9>=d_0>=...>=d_{m-1}>=0, and

    K_n(x) = sum(d_i*(10^(n-1-i)-10^i), i=0,...,m-1).

Every such tuple is realized by the digits d_0,...,d_{m-1} followed by n-m
zeros. Thus this quotient is onto; it is deliberately many to one.
The nonzero tuples correspond exactly to non-repdigit starts. There are
C(m+9,9)-1 nonzero tuples. Let z_j count the occurrences of difference j;
then z=(z_0,...,z_9) is equivalent to the sorted difference tuple.

Compute F directly by column arithmetic. From the units column upwards the
signed coefficients are

    c-d_0,...,c-d_{m-1}, [c when e=1], c+d_{m-1},...,c+d_0.

Start with carry zero. Output (coefficient+carry) mod 10 and replace the carry
by floor((coefficient+carry)/10). Discard the last carry. The resulting digit
histogram h is converted to the next difference counts by pairing its
smallest and largest remaining digits. This defines the width-uniform map
Phi_{c,e}(z). A constant-coefficient run settles after at most two carry
changes. The boundary A=10, incoming carry=-1 needs both changes.

If Q is the difference-count quotient and U(z) the numeric output from a
realizer, then F=U composed with Q and Q(F(x))=Phi(Q(x)). A fixed z lifts to
the numeric fixed point U(z), and distinct fixed z lift to distinct numeric
fixed points. A nontrivial quotient cycle lifts to a numeric cycle of the
same length. Consequently two fixed states or one nontrivial cycle exclude
a universal fixed attractor.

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
odd widths 5,...,17 close the other cases. Even c=1 is excluded by the
previous seven-cycle at n=2m,m>=4, and the fixed pair 081932,742875 at n=6.
Hence shift 1 is never universal for n>=5.

### Shift 4, both parities

For e in {0,1}, a>=1 and 1<=b<=2a+e, put d=2a-b+1+e. Then

    z = (a,2,b,d,b,d,b,0,2a-1+e,2)
    m = 7a+b+5+3e

is fixed. Its output digit histogram is

    h = (2,2a-1+e,b,2a+1+e,2a+3+e,
         2a+2+e,b,2a+1+e,2a+1+e,2a+1+e).

Pairing extremes successively gives multiplicities
z_9=2, z_8=2a-1+e, z_6=b, z_5=d, z_4=b, z_3=d, z_2=b, z_1=2, z_0=a.
All selected counts are nonnegative under the stated bounds.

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

Previously certified competing fixed families exclude c=0,2,3,5,6,8,9 at all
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
Shift 1 adds ten finite odd-width cases and one even boundary case.
For c4/c7 the new cutoffs are:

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

## Positive graphs and sharp bounds

The three positive cases have 219,5004,167959 nonzero quotient states.
The verifier constructs every state, computes every edge, checks the stated
fixed point, and assigns hitting depth h(root)=0, h(z)=1+h(Phi(z)). It rejects
an escape to the zero tuple or any competing cycle. The maximum depths are
21,26,48, yielding numeric bounds of 22,27,49 by the quotient factorization.
The explicit starts in the theorem table attain these bounds.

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
375 finite negative cases, and all three positive graphs. It passed from an
unrelated working directory. The modular version is
verify_complete_classification.py; build_standalone.py rebuilds the embedded
file from the human-readable sources and JSON.

An optional second encoding uses cumulative digit counts H_j=sum_{b<j}h_b.
It computes the next difference multiplicity using index-interval intersections:

    z'_d = sum over a=0,...,9-d of max(0,
      min(H_{a+1}, n-H_{a+d}, m)
      - max(H_a, n-H_{a+d+1}, 0)).

This avoids the primary greedy pairing algorithm. All 199 unbounded
counterexample queries are UNSAT under Z3 4.13.3.0. The exact integer models
are regenerated from the certificates by audit_complete_smt.py. Any small
parameters preceding a settled-carry tail are checked with ordinary decimal
integers. The primary checker and the independent symbolic audit agree.
These are reproducible computational checks, not external peer review.

## Scope and remaining questions

The all-width classification is complete for this exact decimal map and
repdigit shifts. A short conceptual account of why the finite exceptions
are exactly the three listed pairs remains desirable. Arbitrary additive
shifts, different bases, and altered overflow conventions are outside the
statement. The paired-difference reduction is standard in Kaprekar theory;
we do not claim that technique as new. Targeted exact-number and operator
searches have not established prior publication or its absence. Novelty
and priority remain unconfirmed. AI assistance was used in the research,
implementation, and preparation.
