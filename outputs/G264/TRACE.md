# G264 TRACE — independent hostile dispersion reconstruction

Date: 2026-08-30
Role: adversarial independent duplicate B
Durable child: `goldbach-g264-260830`
Logical session: `s_a0fd3dea949839d5cd5d3c01`

## Scope / independence guard

Read the task packet `tasks/G264.md`, the project protocol, and parent Routes 111, 116, 117, 118, 120, 121, 122 (plus older Route067 for the Wright interface). I did **not** read any file under `outputs/G263` and did not use G263's RESULT/TRACE.

No Lean/lake command was run. No push was run. This child writes only below `outputs/G264`.

## Inherited fixed-N object

Write the Goldbach target as `N0` in this trace when needed to avoid collision with the short convolution length called `N` in Fouvry--Radziwill/Wright. Let `L=log N0`.

Route111 leaves, after the Möbius-BV collar,

\[
\mathcal R(N_0)=
\sum_{2\le b\le N_0^{1/2}L^{B_0}}(\log b)
\sum_{Q_0<a<(N_0-R)/b}\mu(a)\mu(N_0-ba),
\qquad Q_0=N_0^{1/2}L^{-B_0}.
\]

Route117 permits removal of endpoint shares at arbitrary logarithmic cost: for any requested fixed saving exponent one may restrict to a central region

\[
x:=ab>N_0/L^{C},\qquad y:=N_0-ab>N_0/L^{C}
\]

for a fixed constant `C`, with an `O_A(N0 L^{-A})` error. The hard target remains `o(N0/L)`.

I dyadically localize `a\asymp A`, `b\asymp B`, `y\asymp Y`. The central conditions imply

\[
AB\ll N_0,\qquad Y\gg N_0/L^C.
\]

The logarithmic `b` weight costs only `log(2B)` on a dyadic block and can be handled by partial summation; it is not the obstruction below.

## Attempt 1 — make the additive complement itself the dispersion modulus

The equation

\[
ab+y=N_0
\]

has a legal congruence shadow

\[
ab\equiv N_0\pmod y.
\]

This is the cleanest way to obtain a genuine modulus average without averaging the target `N0`.

Take a dyadic complement block `Y<=y<2Y` and a product cutoff forcing `N0-2Y<ab<=N0-Y`. For `q\in[Y,2Y)` the conjunction

\[
q\mid N_0-ab,\qquad Y\le N_0-ab<2Y
\]

forces `q=N0-ab` (apart from immaterial endpoint conventions), because a positive integer `<2Y` has no distinct divisor in `[Y,2Y)`. Hence the fixed-target block has the exact representation

\[
\sum_{\substack{a\asymp A,b\asymp B\\Y\le N_0-ab<2Y}}
\mu(a)\mu(N_0-ab)\log b
=
\sum_{q\asymp Y}\mu(q)
\sum_{\substack{a\asymp A,b\asymp B\\N_0-2Y<ab\le N_0-Y\\ab\equiv N_0\,(q)}}
\mu(a)\log b.
\tag{T1}
\]

Thus the averaging source is real: it is the complement/modulus `q=y`, while `N0` remains fixed. No target average has been introduced.

### First obstruction: the modulus is almost the full Goldbach scale

Let `X=AB` denote the multiplicative convolution scale, `S=min(A,B)` and `M=max(A,B)`, so `M\ll X/S` up to dyadic constants. Since `X\ll N0` and the central block has `Q\asymp Y\gg N0/L^C`,

\[
\frac{Q}{M}
\gg
\frac{N_0/L^C}{X/S}
\gg \frac{S}{L^C}.
\tag{T2}
\]

Fouvry--Radziwill Theorem 1.1 and Wright Theorem 2.3 both require, for a fixed `epsilon>0`,

\[
M>Q(MS)^\epsilon=QX^\epsilon.
\tag{T3}
\]

Equations (T2)--(T3) are incompatible for every fixed `epsilon>0` once `N0` is large: even for `S=O(1)`, `M/Q` is at most a power of `log N0`, never `X^epsilon`. If `S` grows, (T2) is worse.

The corollary interfaces fail even more visibly. Wright Corollary 2.2 reaches only `Q<=X^{45/89-epsilon}` in its widest displayed root-modulus regime; the Fouvry--Radziwill predecessor reaches `Q<=X^{53/105-epsilon}` in comparable cases. Our exact complement modulus has `Q>=N0/L^C` while `X<=N0`, hence

\[
Q=X^{1-o(1)}
\]

when `X\asymp N0`, and is even larger relative to `X` when `X` is smaller. This is an exponent mismatch, not a cutoff-constant issue.

### Cauchy/diagonal ledger in the published dispersion theorem

Wright Theorem 2.3 has, inside the square root, the term

\[
(\log X)^\kappa S^2Q.
\]

After using `||alpha||_2\ll M^{1/2}` this contributes at the level

\[
\Delta_{\rm basic}\ll (\log X)^{O(1)} S\sqrt{MQ}
= (\log X)^{O(1)} X\sqrt{Q/M}.
\tag{T4}
\]

This is the explicit Cauchy/basic (diagonal-scale) cost. Combining (T2) with (T4),

\[
\frac{\Delta_{\rm basic}}{X}
\gg (\log X)^{-O(1)}\sqrt{S/L^C}.
\]

For the corollary regime the short Siegel--Walfisz factor must satisfy at least

\[
S\ge \exp((\log X)^\epsilon),
\]

so the factor `sqrt(S/L^C)` tends to infinity. The basic term alone gives no saving there. If `S=O(1)`, this lower-length hypothesis fails, while the raw power-separation hypothesis (T3) still fails. Therefore no choice between the published raw theorem and its corollary fixes the complement-modulus geometry.

Important logical point: (T4) is not asserted as a lower bound for the true arithmetic sum. It quantifies the loss of **this theorem/proof interface** after Cauchy. It shows that plugging the G264 geometry into the available dispersion estimate cannot reach `o(N0/L)`.

### Fixed residue and reduced-residue mismatches (secondary, not the main no-go)

In (T1) the fixed residue is `a_FR=N0`. Fouvry--Radziwill Theorem 1.1 and Wright Theorem 2.3 are stated for `1<=|a_FR|<=X/3`; their main corollaries allow `<=X/12` in the large-residue cases. Since here `X=AB<N0`, the literal published size hypothesis also fails.

Moreover their modulus average is restricted to `(q,a_FR)=1`. For the exact choice `q=y=N0-ab`, this asks `(y,N0)=1`, equivalently `(y,ab)=1`, which is not automatic. Thus the theorem only sees the reduced-residue subfamily. One could further split by `g=(y,N0)` and attempt to divide out `g`, but that introduces a target-divisor decomposition and changes the product coefficients; no such reduction is part of the published theorem. In any event the `g=1` subfamily still has the near-full modulus geometry (T2), so repairing nonprimitive residues does not remove the main exponent mismatch.

I do **not** use the constant-ratio residue restriction as the decisive obstruction: the proofs expose only bounded dependence such as `(1+|a_FR|/(MS))^{1/4}` at one point, so a future theorem might improve the constant range. The power-scale modulus failure (T2)--(T3) survives any such repair.

### Product-strip and discrepancy-main-term caveats

Equation (T1) requires a target-dependent short product strip `N0-2Y<ab<=N0-Y`, whereas the clean published corollary is stated for a broad dyadic product interval. Since central `Y>=N0/L^C`, converting smooth strip cutoffs by partial summation would cost at most polylogarithmically in the most favorable case; I therefore do not freeze this as the first obstruction.

Also, the dispersion theorem controls a discrepancy, not the raw residue-class sum. Applying it to (T1) would leave the principal term

\[
\sum_{q\asymp Y}\frac{\mu(q)}{\varphi(q)}
\sum_{(ab,q)=1}\mu(a)\log b
\]

with the same product cutoff. This term would need separate signed control. I did not take termwise absolute values here; the theorem geometry already fails before this additional issue matters.

## Attempt 2 — complementary-divisor switching of q=y

A tempting response to `q=y\asymp N0` is to switch to a complementary divisor. But on the exact target slice

\[
q=y=N_0-ab,
\]

so its complementary quotient is exactly

\[
\frac{N_0-ab}{q}=1.
\tag{T5}
\]

Thus divisor switching turns the only exact modulus family into the singleton quotient `1`: the averaging variable disappears. Taking instead a proper divisor `q<y` no longer isolates the equality `y=N0-ab`; it admits all multiples of q and requires a new inversion/selector, returning a signed divisor problem rather than the original exact slice.

This is a fixed-N structural obstruction: the large exact modulus cannot be reduced by complementary-divisor switching while retaining an averaging family.

## Attempt 3 — use b as the modulus

For fixed `b`,

\[
y=N_0-ba\equiv N_0\pmod b.
\]

But the coefficient of the progression variable is

\[
\mu(a)=\mu((N_0-y)/b),
\]

which depends on the modulus `b`. A standard BV/FR/Wright discrepancy theorem requires one underlying sequence (or admissible multiplicative convolution) independent of the modulus. Freezing `b` removes the modulus average entirely and leaves the pointwise affine correlation

\[
\sum_a\mu(a)\mu(N_0-ba),
\]

including the diagnostic fixed `b=2` slice already isolated by Route121. This is the fixed-target two-Möbius obstruction, not an AP-distribution problem with a legal q-average.

### What direct Cauchy costs here

For a dyadic block `a\asymp A`, `b\asymp B`, with `AB\asymp X`, apply Cauchy in the `a`-variable before obtaining any new arithmetic cancellation. The diagonal `b_1=b_2` has scale `AB(log(2B))^2`, and the outer Cauchy factor gives the diagonal-only upper-bound scale

\[
A\sqrt{B}\log(2B)=\frac{X\log(2B)}{\sqrt B}.
\tag{T6}
\]

For the surviving `B=2` sector this is `\asymp X`, while the required global theorem scale is `o(N0/L)` and `X\asymp N0` is allowed. Thus this Cauchy orientation loses at least a factor comparable to `L` against the target on the unbalanced hard slice, even before off-diagonal terms are bounded.

Cauchy in the *other* orientation has a smaller diagonal for `B=O(1)`; that observation is not enough to close anything, because its off-diagonal expansion is again a family of fixed-target two-Möbius correlations. I therefore do not claim “all Cauchy is impossible”; only the quantified orientation (T6) is ruled out at theorem scale.

## Attempt 4 — use a (or transformed bd) as modulus

This is precisely where the already-certified one-variable machinery works. Route111 fixes `a` and uses the all-residue maximal Möbius BV theorem for

\[
a\le N_0^{1/2}L^{-B},
\]

then leaves `a` above that collar. Route117's proper-divisor expansion changes the actual modulus to `bd` and deletes `bd<=N0^{1/2}L^{-B_*}`. What survives has `bd` above the square-root collar, including sectors with `m=2` and `bd\asymp N0`.

Trying a classical modulus-average dispersion theorem after that point does not manufacture a new long q-family of an admissible fixed sequence: either one freezes the large modulus and recovers the fixed-target affine two-sign correlation, or one averages the actual large moduli whose coefficients contain the reflected Möbius value/quotient and do not fit the published convolution discrepancy interface. This is consistent with the older Route067 Wright audit.

## Target averaging audit

No valid step above averages the Goldbach target `N0`. The only honest average found at fixed `N0` is the complement modulus average `q=y` in (T1), and it fails by modulus geometry. If one instead averages `N0` itself over an interval, then common-shift correlation and Barban--Davenport--Halberstam-style technology becomes relevant, but such an almost-all-target statement cannot be specialized to every fixed even `N0`; that would violate the G264 mandate and matches Route122's common-shift near-miss.

## Primary sources checked directly

1. Étienne Fouvry and Maksym Radziwiłł, *Level of distribution of unbalanced convolutions*, arXiv:1811.08672; Ann. Sci. Éc. Norm. Supér. 55 (2022), 537--568. Primary TeX archived locally as `outputs/G55/fouvry_radziwill_primary.tex` and primary arXiv PDF checked independently. Corollary 1.1 is on arXiv PDF p.3; Theorem 1.1 is on pp.7--8. Theorem 1.1: divisor-bounded dyadic coefficients, `X=MS`, fixed reduced residue `1<=|a|<=X/3`, modulus sum `q\asymp Q`, hypotheses `M>QX^epsilon`, `M>S>D^10`; the small-modulus error is expressed through `E^*`. The corollary additionally assumes the short sequence is Siegel--Walfisz and imposes the quoted short-length/modulus ranges. This theorem averages **moduli q**, not target shifts.

2. Thomas Wright, *Trilinear Kloosterman fractions I: partially fixed moduli and unbalanced convolutions*, arXiv:2604.25177 (2026 preprint). Primary TeX archived as `literature/wright_2604.25177/b-c_with_fixed_R_4.tex` and primary arXiv PDF checked independently. Corollary 2.2 is on arXiv PDF p.4; Theorem 2.3 on p.5; the Cauchy setup is on p.8 and the post-Siegel--Walfisz bound with `S sqrt(MQ)` on p.9. Theorem 2.3 imports the previous corollary's divisor-bounded and short-sequence Siegel--Walfisz hypotheses, and keeps `M>QX^epsilon`, `M>S>D^10` and fixed reduced residue `|a|<=X/3`, while improving the Kloosterman-error exponents. Its corollary still averages **moduli q** and requires a short Siegel--Walfisz factor.

No external theorem is asserted beyond these two dispersion interfaces in this child; the Möbius-BV collar is inherited parent context rather than re-imported as a new theorem here.

## Reusable no-go statement obtained

**Complement-modulus dispersion barrier (proved interface lemma).** Fix `C>0` and a fixed target `N0`. Consider any dyadic central block of

\[
\sum_{a,b}\mu(a)\mu(N_0-ab)w_b
\]

with `a\asymp A`, `b\asymp B`, `y=N0-ab\asymp Y`, `ab,y>=N0/L^C`, `AB\ll N0`, and divisor-bounded/logarithmic `w_b`. The exact equality can be embedded into a fixed-residue modulus average by choosing `q=y`, but then `Q\asymp Y` and, with `S=min(A,B)`, `M=max(A,B)`,

\[
Q/M\gg S/L^C.
\]

Consequently, for every fixed `epsilon>0`, the Fouvry--Radziwill Theorem 1.1 / Wright Theorem 2.3 hypothesis `M>Q(AB)^epsilon` fails for all sufficiently large `N0`. Their corollary ranges fail a fortiori. Complementary-divisor switching sends the exact modulus to quotient `1` and removes the modulus average. Choosing `b` instead as modulus makes the Möbius coefficient modulus-dependent; freezing it returns the fixed-target affine two-Möbius slice. Therefore those published unbalanced-convolution dispersion theorems cannot close any full central Route111/117 block at fixed target, even before handling their discrepancy main term.

Classification: **negative certificate / theorem near-miss**, not an impossibility theorem for all conceivable dispersion methods. A genuinely new theorem would have to tolerate near-full complement moduli (or exploit the signed complement coefficient before Cauchy), preserve fixed `N0`, and retain enough two-Möbius cancellation to beat `N0/log N0`.

Goldbach remains OPEN.


