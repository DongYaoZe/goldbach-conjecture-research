# G412 TRACE — finite-depth Route166 recursion integrator

Date: 2026-08-30
Durable child: `goldbach-g412-260830`
Logical session: `s_3b5a521d0416afbb194b9a35`

## T00 — scope and prerequisite state

Task: build the exact end-to-end consequence of a fixed depth `k` low/high prime recursion on the Route166 reflected squarefree Möbius share. The requested deliverable is a residual theorem/map, not a Goldbach claim.

Read independently:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G412.md`;
- Routes102, 106, 107, 111, 119, 166;
- the frozen independent source behind Route166, `outputs/I29D/{RESULT,TRACE}.md` in the independent workspace;
- candidate Routes167 and 168 only as non-certified parent inputs;
- the task contracts for G410 and G411.

At initial intake, neither G410 nor G411 had a frozen result. Before G412 freeze, G410's `RESULT.md` became read-only and was then read as required. G410 gives a **mathematical PASS** for the all-low absolute lemma, including the exact floor `+1` budget and a separate small-`y` collar; it records a procedural caveat that its intended blind fence was technically contaminated by a grep leak. G411 still has no output. Therefore the all-low lemma may now be used as a frozen mathematical prerequisite, while the end-to-end recursion remains conditional on G411's high-exit prefix-stability audit.

No Lean/lake command was used. No push was performed. Project writes are confined to `outputs/G412`.

## T01 — certified Route166 theorem being inherited

Put

\[
R=\exp((\log\log(3N))^3).
\]

On the Route166 full-`Q_R` post-root reflected component,

\[
Q_R(pt)=-\sum_{d\mid t,\ d\le R}\mu(d)\log(pt/d),
\qquad p=P^+(pt)>\sqrt N,
\]

and the squarefree reflected prime peel gives a local equation

\[
dpb+\ell s=N
\]

with coefficient

\[
+\mu(d)\mu(\ell)
\frac{\log(pb)\log s}{\log(\ell s)}
\]

up to inherited fixed smooth weights.

Certified Route166/I29D scope:

1. on every fixed compact post-root cell
   \[
   \frac12+\delta_\alpha\le \alpha\le\frac{17}{33}-\delta_1,
   \]
   every subpower prime block `S=N^{o(1)}` whose support lies pointwise in `s>R` is `O_A(N log^{-A}N)` for every fixed `A`; this includes `R<s<=2R` with no `S/R -> infinity` condition;
2. for `s=N^\nu` with fixed `\nu>0`, the component is fixed-power saving only inside
   \[
   33\alpha+36\nu<17,
   \qquad \alpha+\nu<8/15,
   \]
   with fixed margin;
3. positive-power cells outside that polygon remain outside Route166;
4. Route166 is a weighted reflected-prime component theorem, not a physical least-prime partition and not Route119.

The I29D proof-level pieces were independently reread: aggregate all-residue Möbius-BV principal deletion; harmonic `[d_1,d_2]` diagonal; exact compatibility `g|N(s_1-s_2)` including `(g,N)>1`; pointwise centered zero-mode cancellation; Bettin–Chandee off-zero phase; exact `s^2`/`NR/S^2` repair of `s\nmid\ell`; and fixed-target exceptional giant-prime sectors.

## T02 — exact recursion and the missing early-terminal guardrail

For squarefree `y>1`,

\[
\mu(y)=-\sum_{q\mid y,\ q\ {
m prime}}
\frac{\log q}{\log y}\mu(y/q).
\tag{G412.1}
\]

Fix depth `k`. A recursion path is continued only when the selected prime is low (`q<=R`); if the selected prime is high (`q>R`) the branch exits. For a squarefree low prefix

\[
c=q_1\cdots q_j,
\qquad \omega(c)=j,
\qquad P^+(c)\le R,
\]

define the grouped ordered-path weight

\[
\boxed{
A_j(c;y)=
\sum_{(q_1,\ldots,q_j):\ \prod q_i=c}
\prod_{i=1}^j
\frac{\log q_i}
{\log\!\left(y/(q_1\cdots q_{i-1})\right)},
\qquad A_0=1.
}
\tag{G412.2}
\]

The sum is over all `j!` orderings of the distinct prime set of `c`.

There is one correction to the unqualified Route167 display. If all prime factors of `y` are low and `omega(y)<k`, the recursion reaches `1` before depth `k`; that terminal leaf must be retained. Put

\[
E_{<k}(y):=
\mu(y)\,1_{\{P^+(y)\le R,\ \omega(y)<k\}}.
\tag{G412.3}
\]

Then the globally exact grouped identity is

\[
\boxed{
\begin{aligned}
\mu(y)={}&E_{<k}(y)\\
&+\sum_{0\le j<k}
\sum_{\substack{c\mid y\\\omega(c)=j\\P^+(c)\le R}}
\sum_{\substack{s\mid y/c\\s>R\ {
m prime}}}
(-1)^{j+1}A_j(c;y)
\frac{\log s}{\log(y/c)}
\mu(y/(cs))\\
&+\sum_{\substack{c\mid y\\\omega(c)=k\\P^+(c)\le R}}
(-1)^kA_k(c;y)\mu(y/c).
\end{aligned}}
\tag{G412.4}
\]

`E_{<k}` is the only early terminal correction. Indeed, for an all-low set `c=y`, one has exactly `A_{omega(y)}(y;y)=1` (the sum of all sequential size-biased ordering probabilities).

A rational-weight exact checker tested 1,270 finite low/high/depth configurations. The corrected identity (G412.4) had zero failures. The Route167 display without `E_{<k}` failed exactly on early all-low terminals; on the no-early-termination domain it had zero failures.

On a fixed macroscopic Route166 reflected-share support `y>=Y_0` and fixed `k`, if

\[
Y_0>R^k,
\tag{G412.5}
\]

then `E_{<k}=0`: a squarefree integer with fewer than `k` prime factors all `<=R` is at most `R^{k-1}`. Since `R^k=N^{o(1)}`, every fixed-positive-power lower support eventually satisfies (G412.5). Thus the correction is irrelevant on the intended compact macroscopic Route166 cells, but it matters for any attempted global/end-point formulation.

The decomposition is disjoint in **recursion-path space** (ordered low prefix, then a high exit, or a depth/early leaf). It is not a disjoint physical partition of the integers `y`: the same `y` can support several different selected high-prime terms. This is a weighted prime-divisor identity, exactly as Route166 is; no least-prime interpretation is inserted.

## T03 — exact high-exit normalization

Take a depth-`j<k` high-exit term and write

\[
y=c s\ell,
\qquad L=c\ell.
\]

Squarefreeness gives `(c,s)=(c,ell)=(s,ell)=1`, `c|L`, and `s\nmid L`. Since `mu(c)=(-1)^j`,

\[
(-1)^{j+1}\mu(\ell)=-\mu(L).
\tag{G412.6}
\]

The branch weight becomes

\[
\Psi_{j,c}(s,L)
:=A_j(c;sL)
\frac{\log s}{\log(sL/c)}.
\tag{G412.7}
\]

Multiplying by the outer full-`Q_R` sign `-mu(d) log(pb)` shows that the local Route166 high-exit branch has the exact sign

\[
\boxed{+\mu(d)\mu(L)}
\]

and equation

\[
\boxed{dpb+sL=N,\qquad c\mid L,\qquad s>R.}
\tag{G412.8}
\]

Apart from inherited smooth factors, its coefficient is

\[
\mu(d)\mu(L)\log(pb)\Psi_{j,c}(s,L).
\tag{G412.9}
\]

For fixed `j`, `c<=R^j=N^{o(1)}`. On inherited macroscopic support all denominators in (G412.2), (G412.7) are `asymp log N`. Differentiating in logarithmic variables costs only fixed powers of `log N`; hence the grouped coefficient is compatible with the same smooth/Mellin decomposition philosophy as Route166. This changes no fixed N-exponent.

A useful complete-prefix harmonic estimate is

\[
\boxed{
\sum_{\substack{\omega(c)=j\\P^+(c)\le R}}
\frac{|A_j(c;y)|}{c}
\ll_j
\left(\frac{\log R}{\log N}\right)^j
}
\tag{G412.10}
\]

uniformly on a fixed macroscopic share. It follows by bounding every denominator below by a fixed multiple of `log N`, then using

\[
\sum_{q\le R}\frac{\log q}{q}\ll\log R
\]

and the elementary symmetric-sum inequality. Therefore the complete prefix family is not restored as `R^j` at principal/diagonal level.

## T04 — high-exit principal term and fixed-target gcds

For fixed `c`, write `L=cm`. Since `mu(L)` is squarefree, `(m,c)=1`; expanding this condition costs at most `2^j` divisor choices.

The retained low congruence is

\[
scm\equiv N\pmod d.
\]

Let

\[
e=(c,d).
\]

There is no solution unless

\[
\boxed{e\mid N.}
\tag{G412.11}
\]

When compatible, after dividing by `e`, `sc/e` is a unit modulo `d/e` because `s>R>=d`. Thus `m` lies in one (possibly nonprimitive) residue class modulo `d/e`.

The map `d -> d/(c,d)` has multiplicity at most `tau(c)=2^j`. The Route166 principal theorem uses an aggregate maximal Möbius Bombieri–Vinogradov estimate over **all residue classes**, so fixed-target nonprimitivity causes no problem and no `R^j` restoration. Combining this with (G412.10) gives the same arbitrary-log principal deletion for the complete prefix family.

This principal-prefix statement can be rederived from certified Route111/I29D inputs and does not require the unresolved off-zero CRT.

## T05 — diagonal and zero frequency with the prefix

Keep one fixed prefix `c` inside the long-variable Cauchy step. For `s_1=s_2=s`, the conditions

\[
L\equiv0\pmod c,
\qquad Ls\equiv N\pmod{d_i}
\]

are compatible iff `(c,d_i)|N` for both `i`; the two `d_i` prescriptions agree automatically on `(d_1,d_2)`. When compatible, `L` is one class modulo

\[
\operatorname{lcm}(c,d_1,d_2).
\]

For squarefree fixed-depth `c`, splitting the finitely many overlap patterns with `c` gives

\[
\boxed{
\sum_{d_1,d_2\le R}
\frac{|\mu(d_1)\mu(d_2)|}
{\operatorname{lcm}(c,d_1,d_2)}
\ll_j\frac{(\log R)^3}{c}.
}
\tag{G412.12}
\]

Hence the fixed-prefix endpoint diagonal has the scale

\[
D_{\rm diag}(c)
\ll |A_j(c)|
\left[
\frac{N}{c\sqrt S}(\log N)^C(\log R)^{3/2}
+R\sqrt{N/c}(\log N)^C
\right].
\tag{G412.13}
\]

The first term sums by (G412.10). The second is `N^{1/2+o(1)}` for fixed `j`. Thus the literal `S asy R` diagonal remains arbitrary-log small at parent-proof level.

For unequal giant primes, the centered zero-frequency densities are all

\[
1/(\operatorname{lcm}(c,d_1,d_2)p_1p_2)
\]

when the congruence system is compatible. Therefore hard-hard, hard-mean, mean-hard and mean-mean still cancel pointwise as `1-1-1+1`. Incompatible systems contribute zero throughout. This zero-mode statement also does not require `(g,N)=1`.

## T06 — exact support compatibility before the unresolved off-zero map

For the paired hard-hard off-zero system in the distinct giant-prime sector,

\[
L\equiv0\pmod c,
\qquad Ls_i\equiv N\pmod{d_ip_i},
\]

put `g=(d_1,d_2)`. Since `p_i` is giant and `s_i>R`, all gcds with the fixed low prefix are through `d_i`. Pairwise CRT compatibility is exactly

\[
\boxed{
(c,d_1)\mid N,
\qquad (c,d_2)\mid N,
\qquad g\mid N(s_1-s_2).
}
\tag{G412.14}
\]

The last condition must not be simplified to `g|(s_1-s_2)` when `(g,N)>1`.

After (G412.14), however, the literal Poisson/ABL/Drappeau common-modulus normalization now contains the extra common modulus from `c`; overlaps `(c,d_i)>1` must be normalized without introducing a moving inverse or a new determinant-zero family. This exact three-modulus/noncoprime phase is precisely the theorem-facing gate assigned to G411.

G411 is not frozen. Therefore **G412 does not certify the off-zero prefix-stability theorem**. The parent expectation that every new factor is only `R^{O(j)}=N^{o(1)}` is exponent-plausible on strict Route166 cells, but exponent plausibility is not a theorem interface.

The same guardrail covers the complete squarefree restoration `s\nmid L`: at the literal subpower endpoint I29D uses an unrestricted `s^2` secondary component plus an `NR/S^2` remainder. With `c|L`, the prefix must remain stable through that secondary paired theorem and its overlap bookkeeping. For fixed positive-power `s`, one must inherit the already certified I29B squarefree treatment rather than naively replace `nu` by `2nu`. Hence squarefree restoration is included in the G411-dependent high-exit gate.

Equal giant primes, `p|N`, `p|L`, the exact `b=0` removal, `b=1` absence on fixed-share support, floors and fixed exceptional families are inherited from I29D and acquire only fixed-depth subpower prefix factors. None enlarges the exponent polygon once the off-zero prefix theorem itself is legal.

## T07 — all-low depth-k branch: independent reconstruction

A depth-`k` all-low branch has

\[
y=c\ell,
\qquad \omega(c)=k,
\qquad P^+(c)\le R,
\]

and local equation

\[
\boxed{dpb+c\ell=N,\qquad d\le R,\quad p>\sqrt N.}
\tag{G412.15}
\]

On macroscopic support `y>=Y_0>R^k`, every denominator in `A_k` is at least `log(Y_0/R^k)`. Therefore

\[
|A_k(c;y)|\le
B_k(c):=
\frac{k!\prod_{q\mid c}\log q}
{\log^k(Y_0/R^k)}.
\tag{G412.16}
\]

Fix `(c,d,ell)` and remove `b=0`. Put

\[
n=(N-c\ell)/d.
\]

Any admissible `p>sqrt N` divides the fixed nonzero integer `n` with `|n|<N`, so there is at most one such prime; then `b=n/p` is determined. Thus the giant-prime family may be bounded absolutely.

Let `e=(c,d)`. The congruence `c ell = N (mod d)` has no solution unless `e|N`; if compatible it is one class modulo `d/e`. Hence on a macroscopic interval

\[
\#\ell\ll \frac{N(c,d)}{cd}+1.
\tag{G412.17}
\]

For squarefree `c` with `omega(c)=k`,

\[
\begin{aligned}
\sum_{d\le R}\mu^2(d)\frac{(c,d)}d
&=\sum_{a\mid c}\varphi(a)
\sum_{d\le R,\ a\mid d}\frac{\mu^2(d)}d\\
&\ll (1+\log R)
\sum_{a\mid c}\frac{\varphi(a)}a\\
&\le 2^k(1+\log R).
\end{aligned}
\tag{G412.18}
\]

The two elementary symmetric sums give

\[
\sum_c\frac{B_k(c)}c
\ll_k\left(\frac{\log R}{\log N}\right)^k,
\qquad
\sum_c B_k(c)
\ll_k\left(\frac{R}{\log N}\right)^k.
\tag{G412.19}
\]

After restoring every inherited logarithmic/smooth factor as `(log N)^{C_*}`,

\[
\boxed{
|\mathcal C_{\rm low,k}|
\ll_k
N(\log N)^{C_*}\log R
\left(\frac{\log R}{\log N}\right)^k
+ (\log N)^{C_*}R
\left(\frac{R}{\log N}\right)^k.
}
\tag{G412.20}
\]

The second term is `N^{o(1)}` for fixed `k`, hence much smaller than the parent's already sufficient `N^{1/2+o(1)}` allowance. Since

\[
\log R=(\log\log(3N))^3,
\]

for a requested final logarithmic power `A`, one safe explicit fixed choice is

\[
\boxed{k(A)=\lceil A+C_*\rceil+3.}
\tag{G412.21}
\]

For fixed `k`, `(log R)^{k+1}=o(log^2 N)`, so (G412.20) is then `O_A(N log^{-A}N)` for sufficiently large `N`.

Thus G412 independently reconstructs the all-low absolute lemma and finds no hidden `R^k` restoration. Before G412 freeze, G410's frozen mathematical verdict became available and independently **PASSed** the same lemma. G410 also proves a small-share collar `y<=N^{1/4}` of size `N^{1/4+o(1)}` and confirms that the floor `+1` contribution is only `N^{o(1)}`. Its strict blindness was procedurally contaminated, but its RESULT explicitly certifies the mathematical lemma.

## T08 — exact conditional end-to-end theorem map

Fix a compact Route166 post-root/additive-share cell and a desired `A`. Choose `k=k(A)` as in (G412.21), after including every fixed external log-loss in `C_*`.

Use the now-frozen G410 mathematical PASS for the all-low branch, and assume the single remaining pending prerequisite:

- **H_pref(j), 0<=j<k:** the complete high-exit prefix family, including principal, diagonal, zero/off-zero, squarefree repair, smooth coefficients and exceptional gcds, is Route166-stable with no changed N-exponent (the role of G411; only its off-zero/common-modulus gate is currently genuinely unresolved).

Then the exact recursion gives the following exhaustive map on the selected macroscopic Route166 component.

### A. All-low leaf

Deleted at `O_A(N log^{-A}N)` by the frozen G410 mathematical PASS (also independently rederived in G412).

### B. First-high exit, subpower scale

For every `j<k`, every smooth `S=N^{o(1)}` block whose support lies pointwise in

\[
s>R,
\]

including the literal `(R,2R]` block, is `O_A(N log^{-A}N)` by H_pref(j) + certified Route166/I29D. No `S/R -> infinity` condition appears.

### C. First-high exit, fixed positive-power scale

If `s=N^nu` and

\[
\boxed{33\alpha+36\nu<17,
\qquad \alpha+\nu<8/15}
\tag{G412.22}
\]

with fixed margin, H_pref(j) + Route166 gives fixed-power saving, hence arbitrary-log saving. For the post-root alpha interval the first inequality is the binding upper band; under `alpha<=17/33-delta_1`, a uniform band may take any fixed

\[
0<\nu<11\delta_1/12
\]

with spare margin.

### D. First-high exit outside the positive-power Route166 polygon

**Not deleted by this recursion.** Any fixed positive-power exit outside (G412.22), any approach to its boundary without a fixed reserve, and giant-prime/additive-share cells outside Route166's inherited compact hypotheses remain theorem gaps unless another route handles them.

Therefore finite depth does not enlarge the Route166 exponent polygon. It only removes the need to stop at the literal low cutoff once the high-exit prefix theorem is certified.

## T09 — what “the s<=R core is gone” can and cannot mean

The phrase is valid only in the following restricted sense:

> Conditional only on H_pref/G411, on a fixed component already lying inside the inherited Route166 theorem region, the **pure recursive low-prime obstruction** is gone: the all-low leaf is already G410-certified arbitrary-log small and every theorem-eligible high exit is reduced to Route166.

It is false as a global statement for three independent reasons.

1. The exact recursion of a low-starting term produces fixed-positive-power first-high exits. Those outside (G412.22) remain.
2. Route166 excludes alpha/share boundary cells; the recursion does not create an estimate there.
3. Algebraically, the early terminal `E_{<k}` must still be present in a global identity. Analytically, however, G410 now supplies a separate small-`y` absolute collar (`y<=N^{1/4}` gives `N^{1/4+o(1)}`), so this early leaf is not a surviving obstruction once the G410 lemma is imported.

So the safe slogan is **“the all-low recursive leaf is removable inside the inherited Route166 cell (conditional on the pending audits)”**, not “all s<=R material is globally gone.”

## T10 — Route119 is a different branch and remains open

Route119 concerns the ordinary central Route106 giant-boundary exterior

\[
\boxed{
17/33<\sigma_-\le\sigma_+<9/17,
\qquad
\sigma_+ +\frac{11}{12}\sigma_-\ge1,
}
\tag{G412.23}
\]

where both crossing exponents are above `17/33`. Its theorem-facing object is an ordinary prime-reciprocal/Kloosterman boundary family; it does not carry the reflected squarefree `mu(y)` low/high recursion above.

Route166 instead fixes a post-root giant exponent

\[
\boxed{1/2<\alpha<17/33}
\]

and peels a reflected prime `s` from the other Möbius share. The two exponent regimes meet only at the excluded wall `17/33`, and the arithmetic coefficients are different. Hence neither the Route166 endpoint theorem nor a successful finite-depth low-prime recursion deletes any part of Route119 (119.1).

This is also consistent with Route107: full completion of the Route102/106 boundary reconstructs the original binary Goldbach / prime-Möbius obstruction. Local pre-completion progress must not be promoted to a global scalar theorem.

## T11 — current classification before freeze

- Route166/I29D subpower `s>R` endpoint: **CERTIFIED**.
- Route166 fixed-positive-power I29B polygon: **CERTIFIED local component theorem**.
- Corrected finite-depth grouped recursion (G412.4): **PROVED EXACT by G412**, with early-terminal guardrail.
- High-exit sign/prefix normalization: **PROVED EXACT**.
- Prefix harmonic mass, principal compatibility/BV, diagonal harmonic lcm, zero-mode cancellation: **G412 RE-DERIVED POSITIVE**.
- Prefix off-zero noncoprime ABL/BC map + complete squarefree repair: **OPEN / G411-PENDING**.
- All-low absolute lemma: **G410 FROZEN MATHEMATICAL PASS + G412 independent rederivation**; G410 records a procedural blind-fence contamination caveat.
- End-to-end deletion of the recursive `s<=R` sector: **CONDITIONAL only on G411 high-exit prefix stability, and only inside inherited Route166 theorem cells**.
- Fixed-positive-power first-high exits outside I29B: **OPEN**.
- Route119 exterior: **OPEN and disjoint from this recursion**.
- Goldbach conjecture: **OPEN**.


## T12 — pre-freeze import of frozen G410

G410 became frozen during the G412 run and was read only after its `RESULT.md` was read-only, exactly as requested by the task. Its mathematical verdict is PASS:

\[
\mathcal C_{\rm all-low,k}=O_A(N(\log N)^{-A})
\]

for fixed `k=k(A)`, with no Bettin–Chandee input. It independently confirms the same mechanisms as T07:

- at most one `p>sqrt N` for fixed `(c,d,ell)`;
- exact modulus `d/(c,d)` and exact floor `+1` count;
- an exact gcd-harmonic decomposition giving `O_k(log R)`;
- harmonic/plain elementary-symmetric low-prefix sums;
- the `+1` contribution is only `N^{o(1)}`, not `N R^k`;
- one may take `k>A+C_0+2` after inherited fixed logarithmic losses.

G410 adds a useful small-share safeguard: for `y<=N^{1/4}`, the total grouped all-low probability is at most one and the whole contribution is `N^{1/4+o(1)}`. Thus G412's early-terminal correction is needed for the **global exact identity**, but it is analytically harmless once the frozen G410 lemma is imported.

G410 records that a pre-provisional grep accidentally leaked a few Route167/168 lines. Its strict procedural blindness is therefore imperfect, but its frozen RESULT explicitly classifies the **mathematical all-low lemma as certified PASS**. G412 preserves that qualification rather than hiding it.

G411 still has no output at G412 freeze. The only remaining prerequisite for the conditional end-to-end Route166 recursion is therefore the complete high-exit prefix-stability theorem, especially its off-zero/common-modulus and squarefree-restoration interface.

## T13 — frozen RESULT hash

Final frozen `RESULT.md` SHA-256:

`56a166bafb0052b78d3067df6315a0cd82825068967ac5b5ab7c31343e6b6756`

G411 still had no output at the freeze point. Goldbach remains OPEN.
