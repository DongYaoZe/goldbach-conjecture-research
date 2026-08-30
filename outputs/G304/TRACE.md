# G304 TRACE — newest reciprocal-fraction theorem mining for Route125

Date: 2026-08-30  
Durable child: `goldbach-g304-260830`  
Logical session: `s_54cb0cec75ff13622eac076a`  
Session run: `r_dc7534ef66bcb2a628780357`

## T00 — scope, durability, and independence

Started a fresh Local Shell logical session in Goal mode and bound it to the durable child with

```powershell
$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g304-260830 --session-id s_54cb0cec75ff13622eac076a
```

The bind succeeded.

Read `tasks/G304.md` and `00_RESEARCH_PROTOCOL.md` before research. The user imposes the stricter write rule **only write under `outputs/G304`**, so I did not update any shared audit file. All source caches, code, trace, manifest, and final result created by this child are under `outputs/G304`.

No Lean or lake command was run. No git push was run. No sibling `RESULT.md` or `TRACE.md` was read. The project context was taken from current synthesis Routes116--126 and then all external theorem claims were checked independently in primary sources.

## T01 — task target

G304 asks for current 2024--2026 reciprocal/Kloosterman-fraction theorem mining beyond Bettin--Chandee, specifically for the Route125 unbalanced geometry, with exact coefficient class, incomplete/complete status, fixed multiplier, conductor, averaging variable, and exponent polygon.

The current parent Route125 leaves the smooth log-lift block

\[
\sum_{ab+mf=X}\mu(a)(\mu*\mu)(m)\frac{\log b\log f}{\log(mf)}W,
\]

where the Goldbach target `X` stays fixed. In a dyadic cell, put

\[
a\asymp A=X^\alpha,
\qquad m\asymp M=X^\beta,
\qquad (a,m)=g,
\]

and write `a=ga0`, `m=gm0`, `K=X/g`. Then

\[
a_0b+m_0f=K,\qquad (a_0,m_0)=1.
\]

Poisson in `f` has frequency

\[
H\asymp\frac{AM}{gX}
\]

and prefactor `1/H`. The nonzero mode has the exact reciprocal phase

\[
e\left(Kh\frac{\bar m_0}{a_0}\right).
\]

For exponent calculations it is enough to use the legal `g=1` cell:

\[
H=X^{\eta},\qquad \eta=\alpha+\beta-1.
\]

The current ordinary Bettin--Chandee endpoint on `alpha=1/2` is `beta<10/19`.

## T02 — current synthesis sources read

Read current project synthesis, not stale child summaries:

- Route116: hostile-certified reduction to `Lambda oplus nu_R`.
- Route117: transformed Type-I deletion and surviving unbalanced affine two-Mobius sectors.
- Route118: exact selector compression `nu_R=c_R*mu` and actual-modulus Type-I deletion.
- Route119: Baker exterior gap.
- Route120: selector zero reciprocal moment but nonzero first log moment.
- Route121: q=1 same-share isolation and smooth-localizer no-free-lunch.
- Route122: polynomial-Mobius near-miss.
- Route123: first-log-moment boundaryization candidate.
- Route124: quotient-isolating BC endpoint candidate.
- Route125: exact log lift and central off-zero BC region.
- Route126: current obstruction map, including the instruction not to hide q=1/b=2 by ordinary localization or positive Cauchy.

The research below preserves the fixed target `X` throughout.

## T03 — literature search procedure

Used Local Shell web access only to query the arXiv Atom API for combinations of

- `Kloosterman fractions`,
- `trilinear Kloosterman fractions`,
- `bilinear forms` + `Kloosterman fractions`,
- `incomplete Kloosterman`,
- `reciprocal` + `Kloosterman`,
- `partially fixed moduli`.

The current search returned, among others:

- Wright 2604.25177v2;
- Yang 2608.13299;
- Shen 2607.07710 and 2607.06575;
- Blomer--Pascadi 2607.24311;
- Dong--Robles--Zeindler 2601.00292;
- recent complete Kloosterman/trace-function papers including Milićević--Qin--Wu 2511.07550, Pascadi 2511.08445, and Fouvry--Kowalski--Michel--Sawin 2511.09459.

Downloaded primary source tarballs/PDFs into `outputs/G304/sources`. A SHA-256 manifest of the principal audited PDFs is in `outputs/G304/SOURCE_MANIFEST.txt`.

The current arXiv record for 2601.00292 was also cached as XML because the source itself is withdrawn. Its current comment says a missing factor `L^2` changes `L^5` to `L^7`, and the argument no longer yields the claimed improved bound.

## T04 — Wright 2604.25177v2, Theorem 2.1

Primary source checked both as local TeX `literature/wright_2604.25177/b-c_with_fixed_R_4.tex` and current PDF `outputs/G304/sources/2604.25177.pdf`, PDF p.4.

Wright defines

\[
\mathcal B(M,N,A;R)
=\sum_{a,m,n\atop(m,nR)=1}
\alpha_m\beta_n\nu_a
 e\left(\vartheta\frac{a\bar m}{nR}\right)
\]

and proves, for `M << N^2` and `R << M^C`,

\[
\begin{aligned}
\mathcal B\ll{}&M^\epsilon\|\alpha\|\|\nu\|\|\beta\|(AMN)^{1/2}R^{1/4}
\left(1+\frac{|\vartheta|A}{MN}\right)^{1/4}\\
&\times\left(
N^{-1/8}+R^{1/8}N^{1/8}M^{-1/4}
+M^{1/10}R^{-3/20}A^{-1/20}N^{-3/20}\\
&\hspace{34mm}+N^{3/20}A^{-3/20}M^{-1/5}
+N^{3/8}M^{-1/2}\right).
\end{aligned}
\]

The source explicitly states that `R=1` is Bettin--Chandee equation (7.2).

### T04a direct Route125 map

Use theorem variables

\[
M_W=M,\quad N_W=A,\quad A_W=H,\quad R=1,\quad\vartheta=K.
\]

The conductor is

\[
|K|H/(MA)\asymp1.
\]

After the theorem norm factors and the original Route125 `1/H` prefactor, the five exponents are

\[
D_1=7\alpha/8+\beta,
\]

\[
D_2=9\alpha/8+3\beta/4,
\]

\[
D_3=4\alpha/5+21\beta/20+1/20,
\]

\[
D_4=\alpha+13\beta/20+3/20,
\]

\[
D_5=11\alpha/8+\beta/2.
\]

Thus the direct polygon is

\[
7\alpha+8\beta<8,
\quad9\alpha+6\beta<8,
\quad16\alpha+21\beta<19,
\]

\[
20\alpha+13\beta<17,
\quad11\alpha+4\beta<8.
\]

At `alpha=1/2`, the thresholds are

\[
9/16,\ 7/12,\ 11/21,\ 7/13,\ 5/8,
\]

so the binding threshold is `11/21=0.523809...`, below `10/19`.

### T04b reciprocity-swapped grant

Grant the favorable standard reciprocity/partial-summation swap and use theorem variables `M_W=A`, `N_W=M`, `A_W=H`. The five inequalities become

\[
8\alpha+7\beta<8,
\quad6\alpha+9\beta<8,
\quad21\alpha+16\beta<19,
\]

\[
13\alpha+20\beta<17,
\quad4\alpha+11\beta<8.
\]

At `alpha=1/2` the binding threshold is `beta<21/40=0.525`, again below `10/19`.

This is a close near miss: at `beta=10/19`, the direct third term is exactly `381/380>1`; the swapped fourth term is `761/760>1`.

### T04c fixed R>1

Route125's exact reciprocal denominator is `a0`. There is no nontrivial fixed integer dividing every `a0`. Partitioning the modulus family by a chosen factor `R` creates an extra arithmetic factor family, and Wright's theorem does not average this `R` with the original `mu(a0)` sign. Therefore no whole-family `R>1` insertion was found.

## T05 — Pascadi incomplete Kloosterman Corollary

Primary source: A. Pascadi, arXiv:2404.04239v3 / Forum Math. Pi 14 (2026). Current PDF p.37, Corollary 18; later Yang cites the published result as Corollary 5.14. Assumption 14 is on PDF p.31.

The theorem bounds

\[
\sum_{r,s}w_{r,s}\sum_n a_{n,r,s}\sum_{c,d}\Phi\,e(\pm n\overline{rd}/sc)
\]

by

\[
(RSNCDZ)^{O(\epsilon)}\|wA\|_2\mathscr I,
\]

where

\[
\mathscr I^2
=D^2NR+
\left(1+\frac{C^2}{R^2S Y_N}\right)^{2\theta_{\max}}
CS(C+DR)(RS+N),
\quad \theta_{\max}=7/64.
\]

This is the closest exact phase structure found.

### T05a favorable exact mapping

Even grant a constant-scale singleton use of the smooth `c,d` variables. Put

\[
r=m_0,\quad s=a_0,\quad n=Kh,\quad c=d=1.
\]

Put the exact Route125 coefficients on `a0,m0` in the arbitrary joint weight `w_{r,s}`. No positive Cauchy is needed, and `(r,s)=1` is exactly the gcd-reduced primitive condition.

The fixed multiplier creates the scale identity

\[
N_{Pas}=KH=RS.
\]

The sparse `n=Kh` coefficient has `H` nonzero terms. Grant the sharper arbitrary-sequence normalization written explicitly in Yang's copy, so `A_{r,s}~sqrt H`. Then

\[
\|wA\|_2\ll\sqrt{RSH}X^{o(1)}.
\]

For fixed `C,D`, because `N=RS`,

\[
\mathscr I^2\asymp R^2S^2,
\]

independently of any possible improvement in `Y_N`; the non-spectral factor is already this large. Hence the theorem gives raw bound

\[
RS\sqrt{RSH}X^{o(1)}.
\]

Restoring the Route125 `1/H` prefactor gives

\[
RS\sqrt K X^{o(1)}.
\]

At `g=1`, this is exponent

\[
\alpha+\beta+1/2,
\]

which is worse than the trivial normalized scale by `X^{1/2}`. At the old endpoint it is `29/19`.

This is a sharp first quantitative obstruction for the newest incomplete theorem.

## T06 — Shen 2607.06575

Primary PDF `outputs/G304/sources/2607.06575.pdf`, p.2.

Theorems 2--3 study

\[
\Sigma_k(\alpha;R,N,q)
=\sum_{r\sim R}\alpha_r\sum_{n\le N}e(kr\bar n/q)
\]

for prime `q`, `(k,q)=1`. Theorem 3 still requires `N<q`; the inverse `n` variable is unweighted. Theorem 4 is a second-moment statement over moduli for a Lehmer-set discrepancy, not the Route125 signed trilinear form.

Hard Route125 mapping would require

\[
q=A=X^{1/2},\quad n=M=X^\beta,
\]

with `beta>1/2`, so `N<q` fails. The inverse variable also carries `(mu*mu)(m)`. The fixed multiplier coprimality `(K,q)=1` is not guaranteed in every fixed-target cell. Therefore no hard-slice polygon exists.

## T07 — Shen 2607.07710

Primary PDF p.2, Lemma 1. For squarefree `q` with every prime factor `<=q^eta`, it proves

\[
\sum_{n\in I,(n,q)=1}e(h\bar n/q)
\ll |I|q^{-1}(h,q)+q^{\kappa+\epsilon}|I|^{\lambda-\kappa+O(\eta)}(h,q)
\]

with the Wu--Xi arithmetic exponent-pair family. For general `q`, the paper notes only the classical `|I|>q^{1/2+epsilon}`-type range.

The sum is unweighted; Route125's inverse variable is not. Also not every `a0` has the required smooth squarefree prime-factor anatomy. This can only address a selected unsigned anatomy, not the whole signed family.

## T08 — completion to modern complete Kloosterman sums

For fixed primitive modulus `a=a0`, define the residue-collapsed coefficient

\[
C_a(r)=\sum_{m\asymp M,m\equiv r\pmod a}(\mu*\mu)(m)W(m).
\]

Fourier inversion modulo `a` yields

\[
U_a
=\frac1a\sum_{n\bmod a}\widehat C_a(n)
\sum_{h\asymp H}\nu_hS(n,Kh;a),
\]

in a favorable primitive multiplier cell after standard rescaling. Since the original coefficient is arithmetic rather than smooth, `\widehat C_a(n)` has no short dual support: the dual variable has full length `a`. Parseval/Cauchy only gives

\[
\|\widehat C_a\|_2\ll MX^{o(1)}
\]

when `M>=a`.

### T08a Blomer--Pascadi 2607.24311

Primary PDF p.1, Theorem 1.1: arbitrary coefficients, complete Kloosterman sums, `c^{-1/32}` saving at square-root length. The general unequal-length theorem is in the same current source; its function `H(M,N,c)` contains

\[
(N^2/c^2+\cdots)^{1/16}.
\]

For the Route125 completed dual length `N=c`, this term is `>=1`, so the modern complete theorem gives no fixed-modulus power saving in this geometry. The advertised critical improvement is therefore on the wrong side of completion.

### T08b Milićević--Qin--Wu 2511.07550

Primary PDF p.2, Theorem 1.1. With normalized Kloosterman sums it gives the three-term bracket

\[
M_K^{-1/2}q^{1/6}
+M_K^{-3/25}N_K^{-3/10}q^{1/5}
+(M_KN_K)^{-3/16}q^{11/64}
\]

under

\[
M_K\le N_Kq^{1/4},
\quad M_K^{7/5}N_K<q^{3/2},
\quad M_KN_K\le q^{5/4}.
\]

Completed Route125 at `alpha=1/2` has

\[
q=N_K=A,\qquad M_K=H=X^{\beta-1/2}.
\]

The product condition requires `H<=A^(1/4)`, i.e. `beta<=5/8`. But the first bracket term decays only if `H>A^(1/3)`, i.e. `beta>2/3`. These ranges are disjoint.

This exact empty interval was added to `exponent_ledger.py`.

### T08c Pascadi 2511.08445 / FKM-S 2511.09459 screen

Pascadi's non-abelian theorem and Fouvry--Kowalski--Michel--Sawin's trace-function theorem were source-screened because they are cited as current competitors by Blomer--Pascadi. They are complete fixed-modulus bilinear kernel estimates, not incomplete varying-modulus reciprocal theorems carrying the Route125 modulus sign. The later Blomer--Pascadi general theorem already incorporates/compares these modulus regimes, and the full-dual completion obstruction remains.

## T09 — Yang 2608.13299

Primary PDF p.3, Theorems 1.1--1.2. The paper proves convolution-type Bombieri--Vinogradov estimates with well-factorable modulus weights and explicit piecewise levels. It explicitly says its proof uses Pascadi's triply-well-factorable proposition and the incomplete-Kloosterman Corollary above. PDF p.8 prints that reciprocal lemma.

This is the newest search hit but not an exact Route125 object: replacing the `mu(a0)` modulus coefficient by a well-factorable sequence changes the signed fixed-target sum. Its strongest incomplete ingredient was already mapped in T05 and loses `sqrt K`.

## T10 — Dong--Robles--Zeindler withdrawal

Cached current arXiv metadata to `outputs/G304/sources/arxiv_2601.00292_metadata.xml`. The current comment explicitly says a missing `L^2` factor changes `L^5` to `L^7`; the rest of the argument is valid but no longer produces the claimed improved bound. Current e-print source is withdrawn/unavailable. Therefore this cannot be counted as a current improvement over BC.

## T11 — exact exponent checker

Created `outputs/G304/exponent_ledger.py` and ran it, saving output to `outputs/G304/exponent_ledger.txt`.

The checker uses `fractions.Fraction`, not floating-point inference. It confirms:

- Route125 BC endpoint `10/19`;
- Wright direct binding `11/21`;
- Wright swapped binding `21/40`;
- no R=1 Wright extension above `10/19` on the scanned rational grid;
- Milićević--Qin--Wu completed applicability `beta<=5/8` but first-term saving only `beta>2/3`;
- Pascadi incomplete normalization exponent `alpha+beta+1/2`.

At `beta=10/19` the script obtains exact

\[
(E_1,E_2)=(1,293/304),
\]

Wright direct has `D3=381/380`, and Wright swapped has `S4=761/760`.

## T12 — conclusion before freeze

No source audited in 2024--2026 produces a nonempty extension past the Route125 `alpha=1/2, beta=10/19` endpoint while retaining both arithmetic coefficients and every fixed target.

The two strongest opposing interfaces are now explicit:

1. **Incomplete theorem side:** Pascadi can carry joint arithmetic coefficients, but the large fixed multiplier `K=X/g` forces theorem frequency scale `N_P=KH=RS`, and the theorem loses `sqrt K`.
2. **Complete theorem side:** Fourier completion removes the short reciprocal presentation but creates a full-modulus dual coefficient array, for which the newest complete Kloosterman-sum theorems do not save in this unbalanced geometry.

Wright is the only audited arbitrary-three-coefficient trilinear fraction theorem that maps before completion. Its `R=1` intermediate polygons stop just before the already-certified standard BC endpoint, while `R>1` requires a common fixed denominator factor not present in the full Route125 family.

The Poisson zero mode remains untouched. Goldbach remains open.

## T13 — artifacts before final validation

Primary source provenance hashes are in `SOURCE_MANIFEST.txt`. All downloaded source files are under `outputs/G304/sources`.

Final project artifacts intended to remain are:

- `outputs/G304/RESULT.md`
- `outputs/G304/TRACE.md`
- `outputs/G304/exponent_ledger.py`
- `outputs/G304/exponent_ledger.txt`
- `outputs/G304/SOURCE_MANIFEST.txt`
- `outputs/G304/sources/...` primary-source caches

RESULT will be frozen and SHA-256 hashed only after final scope validation/re-read. TRACE may then receive terminal completion metadata; RESULT will not be modified after freeze.
