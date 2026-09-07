# G909 RESULT — hostile endpoint integration for prescribed-J=7 U1 at beta=4/7

Date: 2026-09-01
Durable child: `goldbach-g909-260901`
Logical session: `s_a291a6a4c403aa3fb3e60ed7`

## Verdict

\[
\boxed{\textbf{HOSTILE PASS — PROMOTE THE PRESCRIBED-J=7, }\beta=4/7\textbf{ ENDPOINT COMPONENT.}}
\]

G909 independently integrated frozen G817, strict-blind duplicate G859, hostile interior audit G858, the actual one-copy equality packet, and the primary Irving / Fouvry--Shparlinski proofs. The endpoint survives every fixed logarithmic and subpower cost that is actually present on the deterministic prescribed-seven-window component.

The sharpest audited Vaughan choice is the asymmetric one found independently in G859:

\[
\boxed{U=L^{12/5},\qquad V=L^{4/5}},\qquad L:=\log N.
\tag{909.1}
\]

At the literal endpoint

\[
\beta=\frac47,
\]
the restored component satisfies

\[
\boxed{
|\mathcal U^{\rm eq}_{J=7,\beta=4/7}(N)|
\ll
N L^{-8/5+o(1)}+N^{1-c}
=o(N/L)
}
\tag{909.2}
\]

for some fixed `c>0` on the nonbinding branches. Thus the final margin beyond the physical `N/L` target is

\[
\boxed{L^{-3/5+o(1)}}.
\tag{909.3}
\]

The main endpoint issue not settled by the compact-interior G858 audit was grouped Vaughan multiplicity: G858 correctly charged a general grouped coefficient by `N^{o(1)}`, which is harmless with fixed power margin but is not automatically harmless at beta=4/7. G909 closes that gap for the prescribed-J=7 endpoint. In the only logarithmically critical collar the synthetic Vaughan factor is polylogarithmic, while every physical residual prime lies in a prescribed fixed positive-power window. Hence the physical residual and synthetic factor are scale-separated; deterministic one-count gives constant representation multiplicity (and the weaker statement `L^{o(1)}` would already suffice). Outside the polylog collar, the Irving critical factor `S^{-1/4}` absorbs fixed-depth divisor/subpower multiplicity.

No target average is used. No physical Mobius/kappa/root-number sign is reused after positivity. The result is only the deterministic prescribed-seven-window equality endpoint component; it does not cover unrestricted `Omega(r)=7`, beta>4/7, later Stage-B moving-Gram packets, the whole U1 equality problem, or binary Goldbach.

\[
\boxed{\textbf{Goldbach remains OPEN.}}
\]

---

## 1. Fixed-target endpoint geometry

Fix one adversarial sufficiently large even target `N`. Put

\[
P=N^{4/7},\qquad Q_0=N^{1/2},\qquad H=P/Q_0=N^{1/14},
\]

\[
R=H^2=N^{1/7},\qquad G=Q_0/R=N^{5/14},\qquad RG=Q_0.
\tag{909.4}
\]

The endpoint power identity binding Type I is

\[
\boxed{P^{3/2}R=N.}
\tag{909.5}
\]

The deterministic physical residual is

\[
r=t_1\cdots t_7\asymp R,
\]
where the seven prime variables occupy prescribed fixed positive-power windows and the component has a deterministic one-count rule. Route291 therefore gives

\[
\boxed{
\sum_{r\in\mathcal R_7}|a_r|
\ll R L^{-7+o(1)}.
}
\tag{909.6}
\]

Route301 / hostile G635 give the complete concrete linear equality restoration budget

\[
\boxed{B_{\rm lin,eq}\le3,}
\tag{909.7}
\]
coming from two global arithmetic scale families and one safe Route125 lift logarithm. Smooth/Abel/material/gcd/bounded-shift restoration carries no additional fixed logarithmic exponent in this implementation.

The unique physical giant prime has scale `G`. Replace its indicator by `Lambda/log`, keeping the global factor

\[
\frac1{\log G}=L^{-1+o(1)}
\tag{909.8}
\]
visible through Vaughan's identity.

---

## 2. Exact two-parameter Vaughan identity

The asymmetric use of `U,V` does not require a new analytic theorem. It follows from the standard exact convolution identity. Write

\[
\mu=\mu_{\le U}+\mu_{>U},
\qquad
\Lambda=\Lambda_{\le V}+\Lambda_{>V}.
\]

Using `Lambda=mu*log`, `log=1*Lambda`, and `mu*1=epsilon`, one obtains exactly

\[
\boxed{
\Lambda
=
\mu_{\le U}*\log
-
\mu_{\le U}*1*\Lambda_{\le V}
+
1*\mu_{>U}*\Lambda_{>V}
+
\Lambda_{\le V}.
}
\tag{909.9}
\]

This is valid for independent parameters `U,V>1`. In the usual absolute decomposition it gives the same four `W1--W4` shapes displayed by Fouvry--Shparlinski: `W2` has a short coordinate up to `UV`, `W3` has one up to `V`, and `W4` has the `Lambda` coordinate above `U` and the complementary coefficient above `V`.

For G909 take

\[
U=L^u,\qquad V=L^v.
\tag{909.10}
\]

Every fixed `u,v>0` is source-admissible for sufficiently large `N`; in particular `UV\ll G^{1/3}` and all required Vaughan overlap ranges are available.

The overlap `U<s<=UV` in `W2` is promoted to Type II whenever its complementary variable is also above `V`. Thus the genuinely Type-I `W2` range may be restricted to `s<=U`; the genuinely Type-I `W3` range is `s<=V`.

**Classification:** exact algebra / proved lemma.

---

## 3. Legal hard-modulus coefficient interface

G858 hostile-certified the equality-specific G815 Abel/Stieltjes repair on every compact interior strip. G909 rechecks the ingredients that matter at the endpoint rather than importing the phrase `N^{o(1)}` wholesale.

The one-copy pre-Irving packet retains

\[
e_n(-Nh\overline{rsm})
\]
as Irving's reciprocal kernel. Outside this kernel:

1. deterministic prescribed-J one-count is a physical `(r,s,m)` selector, not a moving hard-`n` arithmetic mask;
2. on physical prime hard moduli, `rsm\asymp Q_0<P\asymp n`, hence `(n,rsm)=1` automatically;
3. `n|Nh` forces `n|N` on the material range, producing at most one hard prime; the exact nonprincipal reassembly vanishes there;
4. root numbers have already been reassembled into the centered reciprocal kernel and are not a reusable sign;
5. numerator gcd descents are source-internal and carry absolutely summable weights on the binding branch;
6. the remaining joint `n,r,s,m` dependence is the Route125 smooth/local amplitude and reciprocity factor.

After extracting the one Route125 lift logarithm, frozen G583/G603 give an exact multidimensional Abel/Stieltjes decomposition of this smooth remainder with total variation `O(1)`. The material derivative factor is summable against the `C^12` Poisson coefficients. Each Stieltjes atom therefore has an interval weight in `n` and a theorem-facing pair coefficient independent of `n`, with no new fixed log.

Irving's primary proof is uniform for arbitrary modulus prefix/end points after summation by parts, so these interval atoms are source-legal.

Thus

\[
\boxed{B_{\rm Abel}=B_{\rm smooth}=B_{\rm freq}=0}
\tag{909.11}
\]
at fixed-log level after the already-counted Route125 lift.

**Classification:** hostile-certified project input plus direct endpoint integration.

---

## 4. Endpoint repair of grouped Vaughan multiplicity

This is the main new hostile-integration point.

G858 correctly repaired a too-strong interior statement by allowing grouped `(r,s)->ell` representation growth of size `N^{o(1)}`. That is harmless with a fixed power margin, but beta=4/7 is log-critical, so `N^{o(1)}` cannot simply be inserted into (909.2).

### Lemma G909.A — critical-collar scale separation

Let the seven prescribed physical residual prime windows have fixed positive exponents `rho_j>0`. Thus every physical residual prime satisfies

\[
t_j\gg N^{\rho_*}
\]
for some fixed `rho_*>0`, up to fixed cell constants. On a logarithmically critical Vaughan cell let the synthetic factor satisfy

\[
s\le L^B
\]
for fixed `B`.

For sufficiently large `N`, every prime divisor of `s` is `<N^{rho_*}/10`, whereas every prime divisor belonging to the physical residual is `>N^{rho_*}/10`. Hence from

\[
ell=rs
\]
the physical residual `r` is uniquely recovered as the product of the seven prescribed macroscopic prime factors, and `s=ell/r` is then forced. Under deterministic labeled one-count there is no additional permutation multiplicity.

Therefore

\[
\boxed{\text{critical-collar grouped multiplicity}=O(1).}
\tag{909.12}
\]

The weaker `L^{o(1)}` statement is more than sufficient.

### Outside the fixed-polylog collar

If `s` is larger, fixed-depth Vaughan/grouping coefficients are divisor-bounded. Their multiplicity is `s^{o(1)}`. The binding Irving branch carries

\[
S^{-1/4},
\]
so

\[
S^{-1/4}\,S^{o(1)}=S^{-1/4+o(1)}.
\tag{909.13}
\]

Thus once `S` leaves the bottom polylog collar, this geometric decay absorbs the divisor-subpower growth. One may choose a fixed polylog cutoff sufficiently high to absorb all remaining fixed source logarithms; beyond it there is no endpoint logarithmic obstruction.

This is exactly why the general G858 `N^{o(1)}` warning does not invalidate the endpoint ledger.

**Classification:** proved endpoint lemma.

---

## 5. Hard-Lambda(n) normalization

The difficult hard family is a genuine von-Mangoldt family. Its prime density cannot be spent a second time.

### Type I

Fouvry--Shparlinski Lemma 2.1 gives an incomplete reciprocal completion term with an explicit `log(2q) q^{1/2}` factor. On prime hard moduli `n~P`, restoring the physical hard weight yields

\[
\sum_{n\sim P\atop n\ {\mathrm{prime}}}
\Lambda(n)n^{1/2}\log n
\ll P^{3/2}L.
\tag{909.14}
\]

Thus Type I has a genuine

\[
\boxed{+1}
\tag{909.15}
\]
source logarithm.

### Type II

Irving's proof begins with Cauchy over the running modulus. With the physical hard weight,

\[
\left(\sum_{p\sim P}(\log p)^2\right)^{1/2}
\le
L^{1/2}\left(\sum_{p\sim P}\log p\right)^{1/2}
\ll P^{1/2}L^{1/2}.
\tag{909.16}
\]

Hence the physical hard family costs exactly a safe

\[
\boxed{+1/2}
\tag{909.17}
\]
on the log-critical Type-II branch.

No cancellation is credited from this positive weight.

---

## 6. Type-I ledger with independent U,V

### W2

After promoting `U<s<=UV` to Type II, the remaining Type-I short factor has `s<=U`. Its coefficient contains

\[
\frac{\log s}{\log G}=L^{-1+o(1)}
\]
on the polylog range. Combining

- residual one-count `-7`;
- linear restoration `+3`;
- hard-modulus Type-I completion `+1`;
- physical giant-prime projector `-1` on the polylog short logarithm;
- short length `U=L^u`;

one gets

\[
\boxed{e_{I,2}(u)=u-4.}
\tag{909.18}
\]

### W3

Here the short factor has length `V=L^v`, while the long coefficient is `log m`. Since `m` is at positive-power scale, `log m/log G=O(1)`; the physical projector is consumed by that long logarithm rather than giving a negative credit. Thus

\[
\boxed{e_{I,3}(v)=v-3.}
\tag{909.19}
\]

The endpoint power (909.5) is exactly critical, so these are genuine fixed-log exponents, not fixed-power estimates.

---

## 7. Type-II source replay

Only the lower synthetic-factor collar is logarithmically critical. If the smaller synthetic factor has scale `S`, the second Irving branch contributes

\[
\boxed{S^{-1/4}.}
\tag{909.20}
\]

The other Irving branch has a fixed positive power margin at beta=4/7.

### 7.1 Worst W4 orientation: short factor carries Lambda

The long coefficient satisfies `|beta_m|<=tau(m)`. After Cauchy, additive reciprocity and Fouvry--Shparlinski completion produce one explicit completion logarithm and two `tau(m)^2` second moments. The elementary fixed moment

\[
\sum_{m\sim M}\tau(m)^2\ll ML^3
\]
gives `L^6` from the two long variables; the explicit completion logarithm gives another `L`. Numerator-gcd support removal is absolutely summable on the critical branch, and the prescribed physical residual has constant divisor complexity. Thus the squared moment costs

\[
L^{7+o(1)},
\]
and after the Irving square root the source amplitude cost is

\[
\boxed{L^{7/2+o(1)}}.
\tag{909.21}
\]

The physical giant-prime projector remains present. On `s~S`, Chebyshev gives

\[
\frac1{\log G}\sum_{s\sim S}\Lambda(s)
\ll S L^{-1}.
\tag{909.22}
\]

At the bottom `S>=U=L^u`, the restored exponent is therefore

\[
\boxed{
e_{II,\Lambda}(u)
=-7+3+\frac72+\frac12-1-\frac u4
=-1-\frac u4.
}
\tag{909.23}
\]

### 7.2 Opposite W4 orientation

If the smaller factor carries the divisor coefficient, allocate the external `1/log G` to the long `Lambda` factor, so `Lambda(m)/log G` is bounded on prime support; proper powers are fixed-power sparse. The constant-long-variable source replay costs at most `L^{3/2+o(1)}` before the hard-modulus half-log. With `S>=V=L^v`,

\[
\boxed{
e_{II,\beta}(v)
\le -7+3+\frac32+\frac12-\frac v4
=-2-\frac v4.
}
\tag{909.24}
\]

Promoted `W2/W3` Type-II cells are no worse.

### 7.3 No hidden Vaughan-window full logarithm

The critical term decreases geometrically as `S^{-1/4}` over factor-two dyadic scales. Hence

\[
\sum_{S\ge S_0}^{\rm dyadic} S^{-1/4}
\ll S_0^{-1/4}.
\tag{909.25}
\]

The sum over the truly polylogarithmic collar has only `O(log log N)=L^{o(1)}` cells. Therefore Vaughan scale restoration contributes no full `+1` logarithm.

The seven prescribed physical windows are fixed component data, not seven moving dyadic families. They contribute the explicit `L^{-7+o(1)}` density already in (909.6) and no additional window entropy.

---

## 8. Optimization

The four potentially binding fixed-log exponents are

\[
F(u,v)=\max\left\{
u-4,
 v-3,
 -1-\frac u4,
 -2-\frac v4
\right\}.
\tag{909.26}
\]

The `u` pair optimizes independently at

\[
u-4=-1-u/4,
\]
so

\[
\boxed{u=12/5,\qquad F_u=-8/5.}
\tag{909.27}
\]

The `v` pair optimizes at

\[
v-3=-2-v/4,
\]
so

\[
\boxed{v=4/5,\qquad F_v=-11/5.}
\tag{909.28}
\]

Therefore

\[
\boxed{F(12/5,4/5)=-8/5.}
\tag{909.29}
\]

This gives (909.2). The symmetric choice `U=V=L^{8/5}` from G817 is also positive and gives `-7/5`; it is simply not the optimal two-parameter endpoint ledger.

---

## 9. Remaining restoration and exceptional layers

Every remaining visible cost is below the `3/5` endpoint margin.

1. **Abel/Stieltjes atoms:** exact `O(1)` total variation after the already-counted Route125 lift; no atom cardinality is summed positively.
2. **Material frequencies:** the weighted Poisson moment is `O(1)`; there is no `H` or full-log frequency count.
3. **Outer/numerator gcd states:** critical reciprocal powers are absolutely summable. Singular `log log N` factors are `L^{o(1)}`.
4. **Grouped critical multiplicity:** constant by Lemma G909.A; outside the collar it is absorbed by `S^{-1/4}`.
5. **Prescribed-window entropy:** none; windows are fixed component labels.
6. **Hard proper prime powers:** fixed-power smaller.
7. **Giant-prime proper powers from the `Lambda/log` replacement:** fixed-power smaller; the inherited endpoint exponent is `25/28<1`.
8. **Principal centering `1/(n-1)`:** loses a hard-modulus factor and is fixed-power smaller.
9. **Hard primes dividing N:** at most one hard prime; exact nonprincipal reassembly vanishes there.
10. **Target averaging:** none.

Thus no omitted factor consumes the strict `L^{-3/5+o(1)}` margin.

---

## 10. Sign chronology

The physical sign chronology was audited against the one-copy packet.

- residual Mobius/kappa signs remain in the physical linear coefficient through deterministic one-count and the exact Abel transfer;
- normalized root-number data are exactly reassembled into the centered reciprocal kernel before Irving theorem use;
- Vaughan is applied to the positive giant-prime von-Mangoldt projector, not by reusing a previously discarded physical sign;
- when Irving's opening triangle / Cauchy / absolute estimates erase residual signs, G909 takes no later cancellation credit from those signs;
- the Type-II hard-`Lambda(n)` half-log is obtained by a positive weighted Cauchy estimate.

Therefore the endpoint gain in (909.2) is entirely density / source-geometry / Vaughan-range bookkeeping. It does not depend on resurrecting a sign after positivity.

---

## 11. Primary-source audit and current status

Primary sources read at the exact used steps:

1. A. J. Irving, *Average Bounds for Kloosterman Sums Over Primes*, arXiv:1301.6372. Cached primary TeX SHA-256:
   `23b836b587bc53733baa04a97f37615cf9c96ad5095e58e7e00642f9ca2f4c8e`.
   The proof was checked at the modulus Cauchy, summation-by-parts, Type-I incomplete-reciprocal, and Vaughan reduction steps.
2. E. Fouvry and I. E. Shparlinski, *On a ternary quadratic form over primes*, Acta Arith. 150.3 (2011), especially Lemma 2.1 and the explicit `W1--W4` Vaughan calculation. Cached extracted text SHA-256:
   `ee518550a217e35647e0a74e8b1dcc57aca96c1b70573013e2d4626e420f9bf6`.

A fresh web status check on 2026-09-01 found Irving's arXiv record live and the Fouvry--Shparlinski Acta Arithmetica paper live at the Institute of Mathematics of the Polish Academy of Sciences. No withdrawal or correction affecting the statements used here surfaced.

No printed `(aQ)^epsilon` is converted into a guessed fixed logarithmic power on the binding branch; the literal divisor/completion structure is replayed instead.

---

## 12. Provenance

Directly checked frozen/project inputs include:

```text
67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3  00_RESEARCH_PROTOCOL.md
a06f37c7a080d2805fa7de85af25588e716b94f006583c721bf492f7f9fef736  tasks/G909.md
ef6da458cb8833a00fd5019f82699d3804a4ad25bbf486cd67b390dda513883a  outputs/G817/RESULT.md
5b3aa09fd20b030e7bbe4c858fd45ceb2e562c91e8210393210e7bf5f847e5f6  outputs/G859/RESULT.md
62572c7698d43f8f00a927d3c7c8678613ac815e6e888b05e32e0d714b25667f  outputs/G858/RESULT.md
1f1eefde0135d60fc54cc808a6537a4d8d8335046310532979dcaa3cb2b80099  outputs/G815/RESULT.md
2d82c0ac2a75b93abf491e56df239f7e915c9fa065d7eaf02e0c32c2f91cfb06  outputs/G816/RESULT.md
aeb72105248476edf0e7797958b521a4145756a0c97fca6692184ef8b71fa371  outputs/G747/RESULT.md
6c99d57d7eeb1eb3a689a5eb508e13ea616acd435f92117d6c034875c983de1b  outputs/G583/RESULT.md
be2f902e0fb0f679a983375b9b856cdf2f73c3e13c788ff52b1b60439ab43044  outputs/G603/RESULT.md
ce31e12307500c74de6a9a9efec3d9e9ff699711b186b336a9abebeb2673a621  outputs/G635/RESULT.md
d6eba859159655b9aef5df38c9c175a18a751f3367aa1fc9422dc906f17a18e2  Route291
a4ab7bbfc7d9932fccb6975177ac4d176247ec023b1a7c6227792cc0123ebf38  Route301
23b836b587bc53733baa04a97f37615cf9c96ad5095e58e7e00642f9ca2f4c8e  Irving primary TeX
ee518550a217e35647e0a74e8b1dcc57aca96c1b70573013e2d4626e420f9bf6  Fouvry-Shparlinski primary text
```

No Lean/lake command was used. No push was performed. G909 writes only under `outputs/G909`.

---

## 13. Claim table

| G909 item | verdict |
|---|---|
| fixed adversarial target | **PASS** |
| exact beta=4/7 geometry | **PASS** |
| deterministic prescribed-seven-window density `L^-7+o(1)` | **PASS / frozen Route291** |
| complete linear restoration `<=L^3` | **PASS / hostile Route301/G635** |
| equality-specific Abel/Stieltjes hard-modulus separation | **PASS** |
| endpoint Abel/material fixed-log cost | **`L^0` after counted lift** |
| hard `Lambda(n)` Type-I surcharge | **`+1`** |
| hard `Lambda(n)` Type-II surcharge | **`+1/2`** |
| worst W4 source amplitude cost | **`+7/2+o(1)`** |
| short `Lambda(s)/log G` projector credit | **`-1+o(1)`** |
| arbitrary `N^{o(1)}` grouped multiplicity at endpoint | **NOT USED** |
| critical-collar grouped multiplicity | **`O(1)` under deterministic prescribed windows** |
| off-collar divisor subpower | **absorbed by `S^-1/4`** |
| hidden prescribed-window entropy | **none** |
| hidden Vaughan dyadic full log | **none; geometric / `L^{o(1)}`** |
| exact independent-parameter Vaughan identity | **PROVED** |
| optimal endpoint cutoffs | **`U=L^(12/5), V=L^(4/5)`** |
| final restored exponent | **`-8/5+o(1)`** |
| strict margin beyond `N/L` | **`L^-3/5+o(1)`** |
| prescribed-J=7 beta=4/7 equality component | **HOSTILE-PROMOTE** |
| beta>4/7 | **not covered** |
| unrestricted `Omega(r)=7` | **not covered** |
| Stage-B moving Gram | **not covered** |
| whole U1 equality | **OPEN** |
| binary Goldbach | **OPEN** |

## Parent-facing statement

> **G909 hostile endpoint promotion.** On the literal maintained one-copy deterministic prescribed-seven-window U1 equality packet at `beta=4/7`, the equality-specific Abel/Stieltjes modulus separation is source-legal and costs no additional fixed logarithm after the already-counted Route125 lift. The hard `Lambda(n)` family costs `+1` in Type I and `+1/2` in Type II; the worst W4 source replay costs `+7/2`, while the physical giant-prime projector gives `-1` on the short-Lambda orientation. The endpoint-specific grouped-multiplicity gap left by G858 is harmless: in the critical polylog collar the synthetic factor is scale-separated from all seven prescribed macroscopic residual primes, giving constant deterministic multiplicity; outside the collar `S^-1/4` absorbs divisor subpower. No additional prescribed-window or Vaughan-dyad full-log entropy occurs. The legal asymmetric Vaughan choice `U=L^(12/5), V=L^(4/5)` yields `N L^(-8/5+o(1))+N^(1-c)=o(N/L)`. Promote only this prescribed-J=7 beta=4/7 component. Unrestricted `Omega(r)=7`, beta>4/7, Stage B, whole U1 and Goldbach remain open.

\[
\boxed{\textbf{Goldbach remains OPEN.}}
\]
