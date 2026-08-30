# G407 TRACE — Route162 M1: first-crossing inside the long tiny residual

Date: 2026-08-30
Durable child: `goldbach-g407-260830`
Logical session: `s_99656c0803d5b749ad478b6d`

## Task

Audit the Route162 M1 survivor in
\[
\frac47<\beta<\frac7{12},
\qquad
u=pr,
\qquad
m_-:=2-3\beta\le \tau:=\log_Np\le m_+:=4\beta-2,
\]
with residual exponent
\[
\rho:=\log_Nr=\beta-\tau\in[m_-,m_+],
\]
where every prime divisor of squarefree `r` is tiny,
\[
P^+(r)\le N^{a+o(1)},\qquad a:=3\beta-\frac32,
\]
and `r` has at least two tiny prime factors.

The requested experiment was to apply the exact G395 random-permutation first-crossing selector *inside `r`*, then try to combine the resulting separated factors with the distinguished middle prime using Fouvry--Shparlinski (FS) Lemma 2.4/2.7 or another reciprocal theorem, while restoring the Route125 weight/frequency/descent ledger.

## Sources read

Project/protocol:
- `00_RESEARCH_PROTOCOL.md`.
- `tasks/G407.md`.
- Routes 153, 156, 158, 160, 161, 162, 165.
- G381, G386, G387, G395, G365.

Primary source independently inspected:
- Étienne Fouvry and Igor E. Shparlinski, *On a ternary quadratic form over primes*, Acta Arith. 150.3 (2011), 285--314.
- cached PDF `outputs/G355/sources/fouvry_shparlinski_2011.pdf`.
- SHA-256 `dff49b00d5e506a73ecfeab2fd4ab3ccfdc8ed6f5774c939538ebfedae707cff`.
- printed pp.294--296: Lemmas 2.3--2.4, Corollaries 2.5--2.6, Lemma 2.7.

Additional literature search:
- Bettin--Chandee, *Trilinear forms with Kloosterman fractions*, arXiv:1502.00769 / published version: this is the already-used Route125 type of trilinear reciprocal input and does not by itself create a new M1 theorem after the BC exterior is reached.
- Igor Shparlinski, *On short products of primes in arithmetic progressions*, arXiv:1705.06087, especially Section 5. The paper contains generic bilinear reciprocal bounds and equal-cutoff products of several primes, but I found no literal theorem matching the present unequal middle-prime + arbitrary tiny-supported signed residual coefficient with the full Route125 modulus/frequency ledger. It is therefore not used as a positive proof input.
- withdrawn/unusable DRZ v1 was not used.

## Primary FS interface

FS defines
\[
S(a,q,\beta,L,M,(M_\ell))
=
\sum_{\substack{\ell\le L\\(\ell,q)=1}}
\left|
\sum_{\substack{m\le M_\ell\\(m,q)=1}
\beta_m e_q(a\bar\ell\bar m)
\right|,
\]
with `(a,q)=1`, `L,M<=q`, arbitrary complex one-variable inner sequence `beta_m`, and arbitrary terminal cutoffs `1<=M_l<=M`.

Lemma 2.3:
\[
\sum_{q\sim Q}J_K(q)\ll(K^2Q+K^4)K^\varepsilon.
\]

Corollary 2.6, from the third branch of Lemma 2.4:
\[
\sum_{q\sim Q}\max_{(a,q)=1} S
\ll Q^\varepsilon
\left(Q^{5/4}L^{1/2}M^{3/4}+QLM^{3/4}\right).
\]
The symmetric second-branch derivation gives
\[
Q^{5/4}L^{3/4}M^{1/2}+QL^{3/4}M.
\]

Lemma 2.7:
\[
S\ll q^\varepsilon
\left(LM^{1/2}+q^{1/4}L^{1/2}M\right).
\]

Corollary 2.5(a): if `q^(1/3)<=L,M<=q`,
\[
S\ll q^\varepsilon L^{15/16}M^{15/16}.
\]

All coefficient norms below are `N^{o(1)}` and are suppressed in power ledgers.

## Geometry identities on M1

Besides `a,m_-,m_+`, put
\[
b:=\frac32-2\beta.
\]
Throughout the open M1 range,
\[
0<a<m_-<m_+<b<\beta.
\]
Useful exact identities/inequalities are
\[
\beta-a=b,
\qquad
\beta-m_-=m_+,
\qquad
\beta-m_+=m_-,
\]
\[
m_--a=\frac72-6\beta>0,
\qquad
m_+-a=\beta-\frac12,
\]
\[
m_+<2a.
\]
The last inequality means a residual with only two tiny prime factors is arithmetically possible throughout the whole M1 region; there is no forced `3+` residual multiplicity analogous to the lower-beta ultra-smooth branch.

## Exact G395 selector inside r

For squarefree `r`, choose a fixed physical threshold `Y=N^T`. Randomly permute the prime factors of `r` and stop when the running product first exceeds `Y`. If the selected prefix is `d`, the complement is `e=r/d`, and `s=omega(d)`, G395 proved the exact deterministic weight
\[
\lambda_Y(d,e)
=\frac{c_Y(d)}{s\binom{s+\omega(e)}s}
=\frac{c_Y(d)}s\binom{s+\omega(e)}s^{-1}.
\]
Thus
\[
\kappa(r)
=\sum_s\sum_{de=r,(d,e)=1} A_{Y,s}(d)B_s(e),
\]
with `A` a d-only coefficient, `B` an e-only coefficient, and both bounded by `N^{o(1)}`.

### New G407 interface lemma: outer p does not recouple the selector

On M1, the distinguished `p` is the unique prime divisor in the middle interval `[m_-,m_+]`, while every prime of `d,e` has exponent at most `a<m_-`.

For fixed `s`, define a grouped one-variable sequence on `n=pe`, schematically
\[
C_s(n)=\sum_{pe=n\atop p\in M,\ e\text{ tiny-supported}} B_s(e)\,w_p(p).
\]
Because a valid `n` has a unique middle-prime factor, this convolution has at most one relevant `(p,e)` representation up to harmless dyadic boundary multiplicity. Hence
\[
|C_s(n)|\le N^{o(1)}.
\]
The selector identity becomes a literal two-reciprocal-variable family
\[
\sum_d A_{Y,s}(d)
\sum_n C_s(n)e_q(K\bar d\bar n),
\qquad dn=pr=u.
\]
After the signed inner absolute value is formed, `|A_{Y,s}(d)|<=N^{o(1)}` may be paid in the outer FS sum. The alternative grouping `n=pd` is symmetric.

Therefore **the distinguished middle prime does not reintroduce selector coupling**, provided the threshold is frozen on the physical `(beta,tau)` dyadic cell. A threshold depending on the exact outer `p` would be illegal/unnecessary and can recreate coupling, but the fixed-threshold architecture itself is clean.

The squarefree coprimality `(d,e)=1` can be expanded exactly as in G395,
\[
1_{(d,e)=1}=\sum_{c|d,e}\mu(c),
\]
and the FS powers in `c` are summable. `p` is separated from all tiny prime factors by scale, so `p|de` is absent on strict M1 cells.

## Route125 exact-weight and frequency ledger after grouping

At the square-root root,
\[
Q=A=N^{1/2},\qquad M=N^\beta,
\qquad H\asymp M/Q=N^{\beta-1/2}.
\]
The Route125 Poisson prefactor is `H^{-1}` at power scale. Thus the material `j`-frequency count and prefactor cancel, up to an arbitrarily small fixed slack; the Fourier tail is arbitrary-power small by smooth decay.

G381's bounded-variation/Abel lemma applies after grouping because the arithmetic coefficient is kept fixed and the exact Route125 analytic amplitude is a bounded-variation function of the inner reciprocal product variable. The source's moving `M_l` cutoffs encode the maximizing partial sum. The fixed adversarial `N` remains only in the primitive phase numerator and is handled by FS's maximum over primitive numerators; no target averaging occurs.

This shows that, **if the grouped factor lengths land inside an FS saving window**, there is no hidden weight/frequency/selector loss preventing application.

## Exact Corollary-2.6 two-block windows

Let one factor of the grouped split `u=xy` have exponent `x`, so the other has exponent `beta-x`.

Using published Corollary 2.6 gives
\[
E_1=\frac58+\frac34\beta-\frac14x,
\qquad
E_2=\frac12+\frac34\beta+\frac14x.
\]
Both are `<1` iff
\[
\boxed{a<x<m_-.}
\]

Using the symmetric Lemma-2.4 orientation gives
\[
\boxed{m_+<x<b.}
\]
These are complementary under `x -> beta-x`. Thus the exact Corollary-2.6 good split set is
\[
\boxed{
C_{26}=(a,m_-)\cup(m_+,b).
}
\]
For a residual divisor `d|r`, only the lower interval `(a,m_-)` is relevant; the grouped complement `p(r/d)` then automatically lies in `(m_+,b)`.

Both lengths are `<Q` by a fixed power because `b<1/2`.

## Exact Lemma-2.7 two-block window

Summing Lemma 2.7 over `q~Q`, if the outer factor has exponent `x` and the inner factor `beta-x`, the two physical exponents are
\[
E_{7,1}=\frac12+\frac12\beta+\frac12x,
\qquad
E_{7,2}=\frac58+\beta-\frac12x.
\]
Both are `<1` iff
\[
\boxed{2\beta-\frac34<x<1-\beta.}
\]
Equivalently the complementary *small residual divisor* has exponent in
\[
\boxed{
J_7=(2\beta-1,\frac34-\beta).
}
\]
The width is
\[
|J_7|=\frac74-3\beta.
\]
This is only half the Corollary-2.6 lower-window width
\[
|a,m_-|=m_--a=\frac72-6\beta.
\]
Hence Corollary 2.6 is the stronger first-crossing target for M1.

## First-crossing threshold optimization

Under only the Route162 cap `P^+(r)<=N^{a+o(1)}`, a first crossing at exponent `T` yields
\[
T<\lambda:=\log_Nd\le T+a+o(1).
\]
To force the *entire* connected interval into `(a,m_-)`, one needs
\[
T>a,\qquad T+a<m_-.
\]
Such a `T` exists iff
\[
2a<m_-\iff \beta<\frac59.
\]
But M1 begins at `beta>4/7>5/9`. Therefore **no threshold can force all first-crossing outputs into the Corollary-2.6 window on any M1 beta cell**.

For Lemma 2.7 the analogous cap condition is even stronger.

### Positive stronger-ultrasmooth subfamily

If one assumes the stronger residual cap
\[
P^+(r)\le N^{\gamma}
\]
with fixed margin and
\[
\boxed{\gamma<m_--a=\frac72-6\beta,}
\]
then choose `T` with
\[
a<T<m_--\gamma.
\]
Every first-crossing divisor lies in `(a,m_-)`, and the exact separated selector + grouped FS Corollary 2.6 gives fixed-power deletion of that primitive M1 subfamily.

Lemma 2.7 would require the stricter
\[
\gamma<\frac74-3\beta.
\]

This is a real component/subfamily theorem, but it is **not a beta/tau-only M1 deletion**, because Route162 guarantees only `gamma<=a`, and `a` is much larger than the required cap throughout M1.

## Universal two-tiny-prime obstruction in every M1 cell

The threshold failure is not an artifact of using a connected first-crossing interval. There is an explicit admissible residual scale whose *all possible two-block partitions* miss both FS saving regions.

Fix any fixed-margin M1 cell `(beta,tau)` and `rho=beta-tau`. Choose sufficiently small fixed `epsilon>0` and two tiny prime scales
\[
\sigma_1=a-\varepsilon,
\qquad
\sigma_2=\rho-a+\varepsilon=b-\tau+\varepsilon.
\]
Because
\[
0<b-\tau\le b-m_- =\beta-\frac12<a,
\]
small enough `epsilon` gives
\[
0<\sigma_1,\sigma_2<a.
\]
Thus a squarefree two-prime residual `r=t_1t_2` with these scales is fully legal inside the strict tiny-support region. Standard prime existence in fixed-power dyadic intervals supplies such scale boxes for large `N`.

There are exactly three unordered two-block partitions of
\[
u=p t_1t_2.
\]

### Partition 1: `p | t1 t2`
Its exponents are
\[
(\tau,\rho)\in[m_-,m_+]^2,
\]
which is exactly the Route153 M1 middle gap. It is outside Corollary 2.6 and Lemma 2.7.

### Partition 2: `t1 | p t2`
At `epsilon=0`, the exponents are exactly
\[
(a,b).
\]
With the robust perturbation they become
\[
(a-\varepsilon,b+\varepsilon),
\]
strictly *outside* both sides of the Corollary-2.6 open window. They also miss the Lemma-2.7 windows.

### Partition 3: `t2 | p t1`
The small factor obeys
\[
\sigma_2\le\beta-\frac12+\varepsilon<2\beta-1
\]
for sufficiently small fixed `epsilon`, so it lies below the Lemma-2.7 small window and below the Corollary-2.6 lower window. Its complement is correspondingly above the legal complementary windows. At `epsilon=0`,
\[
\tau+a\ge m_-+a=\frac12,
\]
so the complementary group is already on/above the literal FS `L,M<=Q` source boundary; the perturbation may move it slightly below `1/2`, but it remains above `b` by a fixed margin if `epsilon` is chosen smaller than `2beta-1`.

Hence **none of the three two-block partitions is current-FS-good**.

A two-prime residual has no other nontrivial divisors. Therefore no choice of first-crossing threshold, no mixture of first-crossing thresholds, and no alternative divisor selector that eventually feeds a *two-block* FS Lemma-2.4/2.7 theorem can uniformly delete all Route162 M1 fibers in any `(beta,tau)` cell.

This is the decisive G407 no-go. It is an obstruction already on the primitive reduced layer, so no numerator-descent bookkeeping can repair a whole-cell claim.

## Direct two-residual Cayley-energy comparisons

### First Lemma-2.4 branch on a full two-block split

G387 derived from the first Lemma-2.4 branch + Lemma 2.3 on both Cayley energies the averaged term
\[
Q^{7/8}LM
\]
among others. Since `LM=N^beta`, its physical exponent at `Q=N^{1/2}` is
\[
\boxed{\frac7{16}+\beta.}
\]
Throughout M1,
\[
\frac7{16}+\beta>1
\]
(the margin is already `1/112` at `beta=4/7`). Thus the direct two-Cayley-energy route is supercritical independently of how the residual is split.

### Fixed-q Corollary 2.5(a)

After summing q, its split-independent exponent is
\[
\boxed{\frac12+\frac{15}{16}\beta>1}
\]
throughout M1; at `beta=4/7` it is `29/28`.

### FS only on d,e and restore p absolutely

If `r=de`, using Corollary 2.6 on `d,e` and paying the distinguished prime family absolutely produces a term whose saving would require either
\[
\tau+\lambda<m_-
\]
or, in the symmetric orientation,
\[
\lambda>m_+.
\]
Both are impossible because `tau>=m_-`, `lambda>0`, and `lambda<=rho<=m_+`.

### FS only on p,d and restore e absolutely

For one Corollary-2.6 orientation an unavoidable term is
\[
E=\frac12+\beta-\frac14\tau,
\]
which would require
\[
\tau>4\beta-2=m_+,
\]
impossible on M1. Swapping the orientation produces the analogous requirement `lambda>m_+`, also impossible.

Lemma 2.7 has the same qualitative failure: one term forces the middle prime or tiny residual divisor above the available M1 scale. The first Cayley branch retains the split-independent fatal exponent `7/16+beta` after the third family is restored.

Thus **all three factors must be monetized simultaneously**. Paying either a residual factor or the distinguished middle-prime family absolutely is quantitatively fatal.

## Generic product-residue energy comparison

G365's product-residue compression gives, after restoring the complete q and h/frequency families,
\[
|\mathcal T|\ll \frac{Q}{\sqrt H}\mathcal E^{1/2},
\qquad H=M/Q.
\]
Even a hypothetical diagonal-scale energy `mathcal E << Q M N^{o(1)}` gives only
\[
Q^2N^{o(1)}=N^{1+o(1)}.
\]
Thus generic Cauchy/large-sieve/character orthogonality cannot cross the theorem boundary. The needed new input remains a genuinely sub-diagonal signed joint energy or a true three-factor reciprocal theorem.

The G395 selector helps coefficient architecture, but it does not by itself produce that new arithmetic gain.

## Nonprimitive numerator descent ledger

The whole-cell negative result is already primitive, so nonprimitive descent cannot rescue it.

For the positive stronger-cap subfamily, the usual Route156 exact numerator descent is compatible with the grouped two-factor FS form if the physical first-crossing threshold is frozen before descent. On good descent layers, replacing `Q` by `Q/D` contributes only negative powers of the exact numerator gcd `D`; divisor values are `N^{o(1)}`. When a grouped reciprocal length exceeds the descended modulus, isolate that sector and sum absolutely. For a Corollary-2.6-good split `x in (a,m_-)`, the larger complementary exponent is `<b`, so the Route156-type large-gcd mass
\[
M\max(X,Y)
\]
has exponent `< beta+b=3/2-beta<1`. For a Lemma-2.7-good split the complementary exponent is `<1-beta`, again giving total exponent `<1`.

Therefore exact numerator nonprimitivity does not create a new positive-power loss on those already-legal subfamilies. This statement concerns numerator descent only; it does not silently resolve every original nonreduced physical-modulus overlap outside the Route153/156 reciprocal root.

## Literature search beyond current FS

A search for multi-prime reciprocal results found Shparlinski's arXiv:1705.06087. Section 5 studies products of two, three and four primes and uses a generic bilinear reciprocal inequality. The clean multi-prime displayed applications are formulated with common prime cutoff `x` (and in Lemma 5.3 the simplified statement assumes `x>=m^(1/2)`). That does not literally match the present unequal M1 scales with one middle prime, multiple much smaller residual prime factors, signed first-crossing coefficients, modulus average, and Route125 moving weights/frequencies.

Grouping variables and applying the generic bilinear estimate returns the same coefficient-blind/diagonal product-energy scale already diagnosed by G365, not a sub-diagonal gain. No audited published theorem was found that turns the present three-factor structure into a new beta/tau deletion region.

This is a literature-search negative, not a proof that no future theorem can exist.

## Exact checker

`outputs/G407/checker.py` uses exact rational arithmetic. It verifies on 35,779 rational M1 `(beta,tau)` cells:
- the M1 ordering identities;
- legality of the two-tiny-prime obstruction scales;
- failure of all three two-block partitions for both Corollary 2.6 and Lemma 2.7;
- exact boundary identities;
- first-crossing window widths;
- supercritical first-Cayley and Corollary-2.5 exponents.

Output:
```text
exact rational M1 cells checked: 35779
ALL ASSERTIONS PASSED
```

## Final research classification

- exact G395 selector applied inside `r`: **proved/imported exact lemma**;
- selector remains separable after adjoining the unique middle prime and compressing `p*e` or `p*d`: **proved G407 interface lemma**;
- exact Corollary-2.6 two-block good set `(a,m_-)∪(m_+,b)`: **proved exponent lemma from primary FS**;
- exact Lemma-2.7 small residual window `(2beta-1,3/4-beta)`: **proved exponent lemma from primary FS**;
- Route162 cap `a` allows a universal first-crossing threshold into either window: **NO**;
- stronger cap `gamma<7/2-6beta` gives a Corollary-2.6 first-crossing subfamily deletion: **proved component/subfamily lemma**;
- every M1 `(beta,tau)` cell admits a strict two-tiny-prime residual scale whose all two-block partitions miss current FS windows: **proved structural no-go**;
- direct two-Cayley, fixed-q Corollary-2.5, or paying one of the three factors absolutely closes M1: **NO, explicit exponent no-gos**;
- nonprimitive numerator descent changes the primitive no-go: **NO**;
- current audited literature supplies a legal three-factor theorem deleting a nonempty full M1 beta/tau cell: **NO theorem identified**;
- complete M1: **OPEN**;
- complete H5 / Goldbach: **OPEN**.

Goldbach remains OPEN.

## Freeze / completion metadata

`RESULT.md` was frozen read-only after finalization.
SHA-256: `d2dab4bfe48f6ceb849ae9343f47e07074985bc3668c0f027e3ed6ec991d5506`.
`checker.py` was rerun after freeze: 35,779 exact rational M1 cells, all assertions passed.
Project-side writes are confined to `outputs/G407/`.
