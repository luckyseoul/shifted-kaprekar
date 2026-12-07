# Why so few shift-7 widths capture

At odd widths $n=2m+1\ge49$ the merged shift-7 orbit ($2P_n=S_n$ from step six) reaches a fixed point only at 87, 119, 339 and 1,275 through 40,001. This note accounts for that set without any arithmetic rule. After the deterministic opening, the gap orbit passes the standard tests for a random mapping. A capture needs one exact landing on an entrance target: a point in three cone coordinates or in four $W$ coordinates. The density of near misses around those targets predicts 3.7–4.0 captures among the 5,977 widths through 12,001, and four occur. It predicts 0.27–0.40 captures among 12,003–40,001, and none occur. On 124 decoy targets the same estimator is unbiased, and the true target is unremarkable among them. Orbit length grows like $m^{1.2}$ while the near-target visit density per state falls like $m^{-2.6}$, so expected captures per width fall like $m^{-1.42}$ to $m^{-1.45}$ and their sum converges. The extrapolated remainder beyond 40,001 is 0.31–0.38 captures. [Entrance theorem](shift7-fixed-entry.md) · [Census and parity formula](shift7-width-parity.md) · [Scanner](scripts/shift7_near_miss.c) · [Verifier](scripts/verify_shift7_capture_statistics.py)

## Targets

Write $z$ for the gap vector, $T$ for one step on gap vectors and $s_i=z_i+z_{9-i}$ for the mirror sums, so $s_0+\dots+s_4=m$. The orbit is followed from the fourth gap state $g(m)=(6,m-23,4,2,3,2,2,2,0,2)$. Let $\rho$ be its number of distinct gap states (tail plus cycle) and $\lambda$ its period.

By the entrance theorem, $T(z)$ is a fixed point $r$ exactly when $z_3,z_6,z_9>0$ and $s(z)=s(r)$. The merged starts never reach $7D$, so only two targets matter:

- **Cone.** $d(z)=(s_3-s_2-2,\ s_3-s_4-4,\ s_1-2s_2+2s_0-1)=0$, with $a=s_0-2\ge0$ and $b=s_4\ge\max(1,2a)$. At fixed $m$ this is a line in the four-dimensional space of mirror sums, codimension three. The map $s\mapsto d$ is onto $\mathbb Z^3$, so unlike $W$ this target carries no lattice restriction.
- **$W$.** $w(z)=(s_1-s_2,\ s_3-s_4,\ s_3-s_2-1,\ s_1-2s_0+1)=0$, with $j=s_0-1\ge2$. This is a single point, codimension four. The map $s\mapsto w$ has determinant 9, so each width sees one coset of an index-9 sublattice. The coset contains 0 only when $n\equiv15\pmod{18}$.

A width captures exactly when one of its $\rho$ states lands on one of these targets with $z_3,z_6,z_9>0$. The scan confirms this at every tabulated width: a state on a target occurs at 87 ($W$), 119, 339 and 1,275 (cone), and nowhere else.

## The irregular phase looks like a random mapping

The opening is deterministic. While the three-step return runs, its mirror sums exclude both targets, and an all-width proof leaves only 87 and 119 captured by step 53 ([return obstruction](shift7-width-parity.md)). After the first adjacent change of pairing, no closed form is known.

For a random mapping of a finite set, the period of a random start is uniform on $1,\dots,\rho$ given $\rho$, and $\rho$ follows a Rayleigh law. Both hold for the merged orbit across the 5,977 widths from 49 to 12,001.

| Test | Sample | KS distance | 5% critical value |
|---|---:|---:|---:|
| $\lambda/\rho$ against uniform on $(0,1)$ | 5,977 | 0.0079 | 0.0176 |
| $\rho$ over its mean on the 201 nearest widths, against Rayleigh with mean 1 | 5,801 ($n\ge401$) | 0.0113 | 0.0178 |
| The same ratio against an exponential with mean 1 | 5,801 | 0.220 | 0.0178 |

The 0.5, 0.9 and 0.99 quantiles of the normalized $\rho$ are 0.934, 1.720 and 2.469; the Rayleigh values are 0.939, 1.712 and 2.421. These tests do not say which states the orbit visits, so capture odds need the visit density at the targets.

## Near-miss estimator

For each width the scanner visits every distinct state once. Among states with $z_3,z_6,z_9>0$ it counts $C_k$, the states with valid cone parameters and $\max|d_i|\le k$, and $W_k$, the states with $j\ge2$ and $\max|w_i|\le k$. If visits are locally uniform around a target, the expected count at the target is the average over the surrounding shell:

$$E_k(n)=\frac{C_k-C_0}{(2k+1)^3-1}+\frac{W_k-W_0}{(2k+1)^4-1}.$$

Subtracting $C_0$ and $W_0$ removes the hits themselves; a captured width has two states on its target, the entrance and the root. The $W$ term ignores the coset restriction. On widths with $n\equiv15\pmod{18}$ the reachable density is nine times the shell average, and on the others it is zero, so the plain average is right when summed over widths.

| Widths | $k=2$ | $k=3$ | $k=5$ | Observed |
|---|---:|---:|---:|---|
| 49–399 | 2.15 | 1.86 | 1.62 | 3 (87, 119, 339) |
| 401–1,299 | 1.02 | 1.08 | 1.16 | 1 (1,275) |
| 1,301–3,999 | 0.43 | 0.47 | 0.58 | 0 |
| 4,001–12,001 | 0.41 | 0.30 | 0.35 | 0 |
| Total | 4.01 | 3.71 | 3.71 | 4 |
| of which $W$ | 0.30 | 0.21 | 0.15 | 1 (87) |

For 12,003–40,001 the table samples every 25th odd width. Scaled by 25 the sample predicts 0.40 ($k=2$), 0.29 ($k=5$) or 0.27 ($k=8$) captures. The full census of that range has none, which has probability 0.67–0.76 under these means.

## Calibration on decoys

Each cone offset $d\in[-2,2]^3$ other than 0 serves as a decoy target. Its count is predicted from the radius-2 shell around it, using the offset histogram over $[-4,4]^3$ for widths 49–12,001, and compared with the actual count.

| Quantity | Value |
|---|---:|
| Widths hitting a decoy, observed / predicted | 456 / 469.0 (ratio 0.972) |
| Visits to a decoy, observed / predicted | 460 / 469.0 (ratio 0.981) |
| $\chi^2$ over 124 decoys (widths) | 544 |
| Quartiles of observed/predicted per decoy | 0.29, 0.73, 1.27 |
| True target, observed / predicted | 3 / 3.71 (ratio 0.81) |

The estimator is unbiased to within 3%. Its scatter is about $\sqrt{544/124}\approx2.1$ times the Poisson value, so a single target's prediction is good to about a factor of two at these counts. The true target sits between the median and upper quartile of the decoys. Nothing about the real entrance attracts or repels the orbit.

## Scaling and the tail

Binned by $3\ln m$ for $m>250$, with sampled widths above 12,001 weighted 25:

- mean $\rho\approx4.96\,m^{1.199}$;
- visits per state per lattice point near the cone target (radius-12 shell) $\approx2.05\,m^{-2.619}$;
- their product gives expected captures per width $\approx10.2\,m^{-1.421}$.

Fitting $E_k$ per width directly for $m\ge300$ gives exponents 1.447, 1.447 and 1.451 at $k=5,8,12$, with coefficients 12.2–12.8. The density exponent is shallower than the $m^{-3}$ of states spread evenly over a box whose sides grow in proportion to $m$.

Rarity is a dimension count. The orbit gains states like $m^{1.2}$, but a codimension-three target loses density faster. Summing $Am^{-\alpha}$ over $m\ge20{,}001$:

| Fit | $\alpha$ | Expected beyond 40,001 | P(at least one) | Half of it beyond | Expected in 40,003–200,001 |
|---|---:|---:|---:|---:|---:|
| $E_5$ | 1.447 | 0.33 | 0.28 | 188,718 | 0.17 |
| $E_8$ | 1.447 | 0.34 | 0.29 | 188,673 | 0.18 |
| $E_{12}$ | 1.451 | 0.31 | 0.27 | 186,002 | 0.16 |
| Product | 1.421 | 0.38 | 0.31 | 207,909 | 0.18 |

A census of all odd widths up to 200,001 would more likely than not find nothing new.

## The four captures

Mirror sums relative to the root for the last four states before it; + marks $z_3,z_6,z_9>0$.

| Width | Root | Steps after merger | Approach |
|---:|---|---:|---|
| 87 | $W(4)$ | 11 | (−2,4,3,−6,1)+ → (−2,3,1,−3,1)+ → (−1,1,1,−2,1) → 0+ |
| 119 | cone (0,10) | 24 | (6,−10,9,−13,8) → (−1,−10,16,−11,6)+ → (6,−9,6,−3,0)+ → 0+ |
| 339 | cone (10,34) | 320 | (8,−13,16,−15,4)+ → (−6,8,0,−6,4)+ → (−4,4,0,−2,2)+ → 0+ |
| 1,275 | cone (7,127) | 8,260 | (53,−79,61,−39,4)+ → (−6,8,0,−6,4)+ → (−4,4,0,−2,2)+ → 0+ |

Widths 339 and 1,275 share their last three states before the root exactly. In both, the state before those three is generic: at 1,275 it is off by up to 79 in a mirror sum, at $m=637$. Capture is decided by one landing in a small funnel, as the estimator assumes. Widths 87 and 119 fall inside the step-53 proof and need no statistics. They are counted anyway, and the first band's 3 against 1.6–2.2 is within the decoy scatter.

## What this settles

The number of captures through 40,001, and their spread across widths, match the visit density at the targets. The residue exclusions up to $q=19{,}957$ and the failure of three-progression unions need no hidden structure to explain them: a pseudo-random orbit with this density produces a capture set like this one.

Three limits remain. The random-mapping description is a fit, not a theorem; the parity formula is still the only exact criterion. The tail depends on extrapolating $m^{-1.42}$ to $m^{-1.45}$ beyond $m\approx20{,}000$. Over-dispersion limits any single prediction to about a factor of two. Whether a fifth width exists stays open; these numbers give it roughly a 30% chance, mostly at widths far beyond the census.

## Data and reproduction

`notes/data/shift7-near-miss.csv` has one row per width: steps from merger, period, $\rho$, then $C_k$ and $W_k$ for $k=0,1,2,3,5,8,12$. It covers every odd width 49–12,001 and every 25th odd width from 12,003 to 40,001. `notes/data/shift7-near-miss-offsets.csv` counts visits and widths hit at each cone offset in $[-4,4]^3$, in the bands 49–399, 401–1,299, 1,301–3,999 and 4,001–12,001.

The verifier checks the gap map against literal Kaprekar arithmetic along whole orbits from $2P_n$ at 79 widths. It recomputes the table at 278 widths, compares all 5,977 periods and entry times with the archived census, and reproduces every number above. `--full` also rebuilds both data files from the C scanner and requires identical bytes.

~~~sh
python3 -I notes/scripts/verify_shift7_capture_statistics.py
python3 -I notes/scripts/verify_shift7_capture_statistics.py --full
gcc -O2 -o /tmp/shift7_nm notes/scripts/shift7_near_miss.c
/tmp/shift7_nm table 49 12001 1 > /tmp/near-miss.csv
/tmp/shift7_nm table 12003 40001 25 | tail -n +2 >> /tmp/near-miss.csv
cmp /tmp/near-miss.csv notes/data/shift7-near-miss.csv
/tmp/shift7_nm offsets 49 12001 | cmp - notes/data/shift7-near-miss-offsets.csv
~~~
