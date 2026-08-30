# G264 RESULT — Dispersion attack B

## Verdict

**Negative certificate / theorem near-miss.**

A fixed-target dispersion reformulation does exist, but the only exact natural modulus average uses the additive complement itself,

\[
q=y=N-ab.
\]

After Route117's central endpoint removal this modulus is `N/log^C N` or larger. Fouvry--Radziwill Theorem 1.1 and Wright Theorem 2.3 require a power separation `M>QX^epsilon` between the long convolution factor and the modulus; the G264 geometry gives only a polylogarithmic separation in the best case and usually the reverse. Complementary-divisor switching does not repair this: on the exact slice `(N-ab)/q=1`, so the modulus family collapses to a singleton. Choosing `b` as modulus instead makes the Möbius coefficient depend on that modulus, and fixing `b` returns the pointwise two-Möbius correlation.

This breaks the currently available FR/Wright dispersion route at a structural exponent/interface level. It is **not** an impossibility result for every future dispersion method.

## Averaging source

Let the fixed even Goldbach target be `N0` and `L=log N0`. On a dyadic Route111/117 block write

\[
a\asymp A,\qquad b\asymp B,\qquad y=N_0-ab\asymp Y.
\]

Route117 allows restriction, with arbitrary-logarithmic endpoint error, to

\[
ab>N_0/L^C,\qquad y>N_0/L^C
\tag{1}
\]

for a fixed `C` chosen from the desired error exponent.

The exact legal averaging variable is the **complement modulus** `q=y`. Indeed, after imposing `Y<=N0-ab<2Y`,

\[
\boxed{
\sum_{\substack{a\asymp A,b\asymp B\\Y\le N_0-ab<2Y}}
\mu(a)\mu(N_0-ab)\log b
=
\sum_{q\asymp Y}\mu(q)
\sum_{\substack{a\asymp A,b\asymp B\\N_0-2Y<ab\le N_0-Y\\ab\equiv N_0\pmod q}}
\mu(a)\log b .
}
\tag{2}
\]

For `q,y in [Y,2Y)`, `q|y` forces `q=y` (up to endpoint convention), so (2) is exact. The average is over **moduli `q`**, not over the target `N0`.

No other tested choice produces an equally clean legal average:

- `q=b`: the progression coefficient becomes `mu((N0-y)/b)`, hence depends on the modulus; fixing `b` removes the average and returns `sum_a mu(a)mu(N0-ba)`.
- `q=a` or transformed `q=bd`: this is exactly the already-used Möbius-BV collar; beyond the square-root collar the hard two-sign core survives.
- averaging `N0`: potentially useful for almost-all-shift technology, but illegal for the every-fixed-target task.

## Fixed-N audit

Equation (2) preserves `N0` throughout, so fixed `N0` is **not** fatal merely because dispersion normally averages something. The fatal point for the published unbalanced-convolution theorems is instead the size of the only exact modulus.

Let

\[
X:=AB,\qquad S:=\min(A,B),\qquad M:=\max(A,B).
\]

Since `X<<N0`, `M<<X/S`, while (1) gives `Q\asymp Y>>N0/L^C`. Therefore

\[
\boxed{
\frac{Q}{M}\gg \frac{S}{L^C}.
}
\tag{3}
\]

Fouvry--Radziwill Theorem 1.1 and Wright Theorem 2.3 both assume, for a fixed `epsilon>0`,

\[
M>Q(MS)^\epsilon=QX^\epsilon.
\tag{4}
\]

But (3) gives `M/Q << L^C/S <= L^C`, whereas (4) requires `M/Q>X^epsilon`. For every fixed positive `epsilon`, `X^epsilon` eventually dominates every fixed power of `log N0`. Thus (3)--(4) are incompatible on every central dyadic block for sufficiently large `N0`.

A complementary-divisor switch of (2) is exact but useless:

\[
\boxed{
\frac{N_0-ab}{q}=1
}
\tag{5}
\]

because `q=N0-ab`. The switched variable has no family to average over. Using a proper divisor of `N0-ab` instead ceases to isolate the equality and requires a new signed divisor inversion.

The published theorems also require `(q,a_FR)=1` for their fixed residue `a_FR`; here `a_FR=N0`, so `(y,N0)=1` is not automatic. A gcd decomposition might address that secondary issue, but even its `g=1` piece still obeys the exponent obstruction (3). Their literal residue-size hypotheses `|a_FR|<=X/3` (raw theorem) or `<=X/12` in the relevant corollary cases also fail because `N0>X`; I do not use these constant-ratio restrictions as the main no-go.

Finally, the FR/Wright object is a **discrepancy**, while (2) is a raw residue sum. Even if the exponent mismatch vanished, one would still have to control the signed principal term

\[
\sum_{q\asymp Y}\frac{\mu(q)}{\varphi(q)}
\sum_{(ab,q)=1}\mu(a)\log b
\]

with the target-dependent product cutoff. The negative certificate above occurs earlier, so no unsupported absolute-value estimate of this main term is used.

## Quantitative ledger

The hard target is

\[
\boxed{o(N_0/L)}.
\]

The relevant scales and theorem losses are:

| item | scale / condition | audit |
|---|---|---|
| Goldbach target | `N0`, fixed even | never averaged |
| central product | `x=ab`, `x>N0/L^C` | Route117 endpoint removal |
| central complement | `y=N0-ab`, `y>N0/L^C` | Route117 endpoint removal |
| dyadic factors | `a~A`, `b~B`, `X=AB<<N0` | `b` may remain highly unbalanced, including `B=2` |
| exact dispersion modulus | `Q~Y~y` | hence `Q>>N0/L^C` |
| long/short factors | `M=max(A,B)`, `S=min(A,B)` | `M<<X/S` |
| key ratio | `Q/M >> S/L^C` | only polylog separation is possible even for `S=O(1)` |
| FR/Wright raw requirement | `M>QX^epsilon` | fails for every fixed `epsilon>0` |
| Wright Cor.2.2 displayed wide root range | `Q<=X^(45/89-epsilon)` in cases (ii)/(iii) | far below `Q=X^(1-o(1))` when `X~N0` |
| FR Cor.1.1 corresponding range | `Q<=X^(53/105-epsilon)` in cases (ii)/(iii) | same mismatch |
| coefficient bound | `|mu(a)|<=1`; dyadically `||mu||_2` is of order `A^(1/2)`; `log b<=log(2B)` | factor out `log(2B)` and normalize the dyadic `b`-weight to be `O(1)`; not the obstruction |
| short SW length in corollary | at least `exp((log X)^epsilon)` | makes the complement-modulus Cauchy term still worse |

Wright Theorem 2.3 contains inside its square root the nonnegative term

\[
(\log X)^\kappa S^2Q.
\]

With the natural `||alpha||_2` scale `M^{1/2}`, the corresponding numerical term on the theorem's right-hand side is

\[
\boxed{
(\log X)^{O(1)}S\sqrt{MQ}
=(\log X)^{O(1)}X\sqrt{Q/M}.
}
\tag{6}
\]

Using (3), its ratio to `X` has the scale at least `sqrt(S/L^C)` up to logarithms. In the corollary's admissible short-factor regime `S>=exp((log X)^epsilon)`, that numerical RHS term does not even give a power/log saving. For bounded `S`, the corollary's minimum-length hypothesis fails and the raw requirement (4) still fails. This quantifies the diagonal/basic Cauchy mismatch of this specific theorem interface; it is not a claimed lower bound for the true arithmetic correlation.

There is also a direct Cauchy warning independent of FR/Wright. If one Cauchy--Schwarzes the dyadic affine core in the `a` variable before obtaining new arithmetic cancellation, the `b1=b2` diagonal alone has resulting bound scale

\[
A\sqrt{B}\log(2B)=\frac{X\log(2B)}{\sqrt B}.
\tag{7}
\]

On the surviving `B=2`, `X\asymp N0` slice, (7) is `asymp N0`, missing the required `o(N0/L)` by a factor comparable to `L`. The opposite Cauchy orientation has a smaller diagonal there, but its off-diagonal expansion is again a fixed-target two-Möbius family; no claim is made that every possible Cauchy orientation is impossible.

## Primary-source ledger

### Fouvry--Radziwill

Étienne Fouvry and Maksym Radziwiłł, *Level of distribution of unbalanced convolutions*, arXiv:1811.08672; Ann. Sci. Éc. Norm. Supér. **55** (2022), 537--568.

- Primary copies checked: local `outputs/G55/fouvry_radziwill_primary.tex` and the arXiv primary PDF.
- Corollary 1.1: arXiv PDF p.3. It assumes divisor-bounded dyadic coefficients, one short Siegel--Walfisz sequence, and sums absolute discrepancies over moduli `q~Q` with `(q,a)=1`; cases (ii)/(iii) use `Q<=X^(53/105-epsilon)` and the stated short-length ranges.
- Theorem 1.1: arXiv PDF pp.7--8. It sets `X=MN`, assumes `M>QX^epsilon`, `M>N>D^10`, divisor-bounded coefficients, fixed `1<=|a|<=X/3`, and controls the **modulus average** `Delta=sum_{q~Q,(q,a)=1}|E_q|`. The residue is reduced; no nonprimitive residue classes are included. The target/residue is fixed while `q` is averaged.
- The dyadic scales, `D`, residue, and arbitrary coefficient sequences may vary with the ambient problem subject to the displayed inequalities, so dependence on the fixed Goldbach target is not itself forbidden. However `epsilon` and `k` are fixed theorem parameters; one may not take `epsilon=epsilon(N0)->0` to turn the required power separation into a polylogarithmic one. The Siegel--Walfisz hypothesis is needed for Corollary 1.1, not for raw Theorem 1.1, which retains the `E^*` term.

### Wright

Thomas Wright, *Trilinear Kloosterman fractions I: partially fixed moduli and unbalanced convolutions*, arXiv:2604.25177 (2026 preprint).

- Primary copies checked: local `literature/wright_2604.25177/b-c_with_fixed_R_4.tex` and the arXiv primary PDF.
- Corollary 2.2: arXiv PDF p.4. Same basic divisor-bounded/Siegel--Walfisz modulus-average interface; cases (ii)/(iii) allow `Q<=X^(45/89-epsilon)`, while case (i) gives the known slight-above-root regime for very short factors.
- Theorem 2.3: arXiv PDF p.5. Its phrase `as in the previous corollary` imports the divisor-bounded coefficient hypotheses and the short-sequence Siegel--Walfisz condition; it retains `M>Q(MN)^epsilon`, `M>N>D^10`, fixed reduced residue `1<=|a|<=X/3`, and improves the Kloosterman-error exponents. The scales/coefficients may vary subject to these conditions, but `epsilon,k` are fixed.
- Its proof applies Cauchy--Schwarz after choosing phases for the modulus discrepancies (arXiv PDF p.8). After the Siegel--Walfisz input, the displayed bound contains the basic term `N sqrt(MQ)` (arXiv PDF p.9), which is the source of ledger (6).
- The theorem averages **moduli**, not Goldbach targets, and does not provide a reflected coefficient `mu(N0-mn)` or an exact quotient-1 complement selector.

No new external theorem beyond these two dispersion interfaces is used in the negative certificate. The square-root all-residue Möbius-BV deletion is inherited parent context from Route111/117, not re-proved here.

## Reusable statement

### Complement-modulus dispersion barrier

**Lemma (proved interface no-go).** Fix `C>0` and a fixed target `N0`. Consider a dyadic central block of

\[
\sum_{a,b}\mu(a)\mu(N_0-ab)w_b,
\]

where `a~A`, `b~B`, `y=N0-ab~Y`, `ab,y>=N0/(log N0)^C`, `AB<<N0`, and `w_b` is divisor-bounded up to a logarithmic weight. Then:

1. The equality has an exact fixed-target modulus-average encoding with `q=y`, as in (2).
2. For `X=AB`, `S=min(A,B)`, `M=max(A,B)`, that encoding satisfies
   \[
   Q/M\gg S/(\log N_0)^C.
   \]
3. Hence for every fixed `epsilon>0`, the hypothesis `M>QX^epsilon` of Fouvry--Radziwill Theorem 1.1 and Wright Theorem 2.3 fails for all sufficiently large `N0`; their corollary modulus ranges fail a fortiori.
4. Complementary-divisor switching of the exact modulus gives quotient `(N0-ab)/q=1`, so the modulus average disappears.
5. Replacing `q` by `b` makes the progression coefficient modulus-dependent; freezing `b` returns the pointwise fixed-target two-Möbius correlation.

Therefore the published FR/Wright unbalanced-convolution dispersion interfaces cannot close a full central Route111/117 fixed-target block. Any successful dispersion theorem here must be genuinely stronger in one of two ways: it must tolerate near-full complement moduli while preserving the signed complement coefficient, or it must create a different averaging family without localizing back to the `q=1`/fixed-`b` two-Möbius hard slice.

This is the first exact obstruction frozen by G264.

## Goldbach

**OPEN.** No closure is claimed.


