# G189 TRACE — current-theorem audit of the fixed d=3 Möbius–prime packet

Date: 2026-08-30
Durable child: `goldbach-g189-260830`
Logical session: `s_0283f0b3ed39b37a2b210d60`
Active run: `r_0e9ad049d3b89540ffc6150c`

## 0. Session, protocol, and scope

A new durable Local Shell logical session was started in Goal mode and bound from the LWS repository with

```powershell
$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g189-260830 --session-id s_0283f0b3ed39b37a2b210d60
```

The command returned

```text
goldbach-g189-260830 session=s_0283f0b3ed39b37a2b210d60
```

Read before writing:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G189.md`;
- `synthesis/PARENT_ROUTE_085_full_centered_minor_only_reduction.md`;
- `synthesis/PARENT_ROUTE_086_symmetric_two_Mobius_coupled_minor_coordinate.md`;
- `synthesis/PARENT_ROUTE_093_shell_vs_cumulative_zero_mode_deletion_rule.md`;
- `synthesis/PARENT_ROUTE_094_certified_symmetric_coordinate_phase_diagram.md`;
- `outputs/G162/RESULT.md`, `outputs/G162/TRACE.md`;
- `outputs/G164/RESULT.md`, `outputs/G164/TRACE.md`;
- `outputs/G169/RESULT.md`, `outputs/G169/TRACE.md`.

For the requested current trace-function cross-check I also read `outputs/G178/RESULT.md` and `TRACE.md`, then checked the primary/current sources listed below independently.

Hard constraints followed: no Lean/lake command, no push, no edit outside `outputs/G189/` in the Goldbach workspace.

The object audited is the fixed-
`d=3` packet

\[
S_3(N):=\sum_c \mu(c)\Lambda(N-3c)w(c/N),
\tag{0.1}
\]

for a fixed bounded smooth interior weight `w` (the Route086/094 small-factor packet). The theorem target specified by G189 is

\[
S_3(N)=o(N/\log N)
\tag{0.2}
\]

uniformly for every sufficiently large even `N`, not merely for almost every target, shift, interval start, or outer scale.

## 1. Primary/current sources checked

### 1.1 Matomäki–Radziwiłł–Shao–Tao–Teräväinen 2026

K. Matomäki, M. Radziwiłł, X. Shao, T. Tao, J. Teräväinen,
*Higher uniformity of arithmetic functions in short intervals II. Almost all intervals*, Invent. Math. 244 (2026), 967–1091, DOI `10.1007/s00222-026-01408-6`, published 26 Jan 2026.

Theorem 1.1(i), in the linear-phase specialization relevant to Möbius, gives very strong Fourier uniformity in short intervals of length between fixed powers roughly `X^(1/3+delta)` and `X^(1-delta)`, but only for **almost all interval starts**; the exceptional starts have arbitrarily strong logarithmic density savings. This is not a theorem at one prescribed start/target.

### 1.2 Lichtman, shifted primes

Jared Duker Lichtman, *Averages of the Möbius function on shifted primes*, Q. J. Math. 73 (2022), arXiv:2009.08969. Primary author TeX read locally at

`outputs/G112/sources/lichtman/Lichtman_Mobius_shifted_QJM3.tex`.

Relevant primary statements:

- Theorem `thm:main`:
  \[
  \sum_{h\le H}\left|\sum_{p\le X}\mu(p+h)\right|=o(H\pi(X))
  \]
  when `log H/log_2 X -> infinity`, with a quantitative logarithmic saving for `H=X^theta`.
- Theorem `thm:Chowktuple`: higher Hardy–Littlewood–Chowla correlations with the Möbius shifts averaged.
- Corollary `cor:exceptmu`: almost-all shift tuples after Markov.
- Theorem `cor:divisorcorr`: again averages the additive shift entering Möbius; the prime/divisor shifts may be fixed.
- Theorem `thm:pretend`: qualitative shifted-prime cancellation after averaging `h` for nonpretentious multiplicative functions.

The source itself explicitly emphasizes the need to average the shift entering Möbius. No theorem here is pointwise in one prescribed affine reflection target.

### 1.3 Tao–Teräväinen 2026

T. Tao and J. Teräväinen, *Quantitative correlations and some problems on prime factors of consecutive integers*, arXiv:2512.01739v2, revised 25 Apr 2026.

Theorem 3.1 gives quantitative **natural/Cesàro two-point correlations** for 1-bounded multiplicative functions on dyadic scales outside a common exceptional set of outer scales of small logarithmic density, with small shifts/moduli. The displayed affine Liouville specialization has small positive affine coefficients/intercepts (polylogarithmic on the scale in question), again outside the exceptional scale set.

This is real progress beyond purely logarithmic correlation statements, but it has three fatal mismatches for (0.1): the wrong coefficient pair (`mu` versus a prime/von-Mangoldt detector), the wrong opposite-slope/growing-intercept geometry, and the exceptional-scale quantifier.

### 1.4 Guo current v3, 26 Aug 2026

Jizhou Guo, *Quantitative Logarithmic Chowla Correlations over Growing Shift Ranges*, arXiv:2608.23500v3, 26 Aug 2026.

The current version was used, not the older v1 packet.

Relevant statements checked:

- Theorem 1.1: logarithmically weighted two-point Liouville correlations for stretched-logarithmic growing shifts, outside a sparse exceptional shift set.
- Theorem 1.6: all fixed-polylogarithmic shifts `h <= (log x)^A`, no shift exceptions, but still **logarithmically weighted**.
- Theorem 1.2: fixed `L^p` moments averaged over a shift window for an arbitrary 1-bounded second sequence `b`.
- Theorem 1.3: for `H >= x^theta`, `theta>1/3`, the high-tail harmonic moment over the shift window is arbitrarily power-log small, again for arbitrary 1-bounded `b`.

The current introduction still states that ordinary/Cesàro fixed-shift two-point Chowla remains open even for shift `1`.

G164 already observed the key flexibility: the arbitrary-`b` theorem can encode reflected sequences, but the strong norm then averages the reflection target. For the present packet the same obstruction can be seen even more directly. Fix a large `T` and, schematically after normalizing `Lambda` by `log T`, take

\[
b_T(m)=\Lambda(T-3m)/(\log T).
\]

Then

\[
b_T(n+h)=\Lambda((T-3h)-3n)/(\log T).
\]

Thus averaging Guo's translation variable `h` moves the Goldbach target through

\[
N_h=T-3h.
\]

A smooth `w(n/N_h)` changes only slowly over a polynomial window `h=o(T)`, so this is a genuine near-match after the same kind of localization/Abel bookkeeping as in G164. But it is still an **average over targets**. At one prescribed `N`, the strong Theorem 1.3 gain is unavailable. The pointwise fixed-polylog theorem is harmonic and parallel-shift, not (0.1).

### 1.5 Current trace-function / reciprocal-phase cross-check

The direct reciprocal/trace-function literature audited independently against the current project normalization includes:

- É. Fouvry, E. Kowalski, P. Michel, *Algebraic trace functions over the primes*, Duke Math. J. 163 (2014), 1683–1736;
- M. A. Korolev, *On Kloosterman sums with multiplicative coefficients*, Izv. Math. 82 (2018), 647–661;
- M. A. Korolev and I. E. Shparlinski, *Sums of algebraic trace functions twisted by arithmetic functions*, Pacific J. Math. 304 (2020), 505–522;
- X. Shao, I. E. Shparlinski, L. P. Wijaya, *Sums of Kloosterman sums over square-free and smooth integers*, Bull. Aust. Math. Soc. 113 (2026), 404–416, DOI `10.1017/S0004972725100609`.

The 2026 Shao–Shparlinski–Wijaya paper treats Kloosterman/trace-function sums modulo a prime with the summation parameter restricted to square-free or smooth integers. It is not a theorem for a fixed additive relation `p+3c=N` with a Möbius coefficient on `c`. The older FKM/Korolev/Korolev–Shparlinski results likewise require a finite-field trace/reciprocal phase, typically after a Poisson/dispersion transformation and often with prime modulus. The fixed `d=3` packet has no outer modulus family or reciprocal phase before such transformations. Manufacturing one by Cauchy/dispersion occurs after the linear Möbius sign has already been converted to an energy norm, which is precisely the Route086/G162 obstruction.

Therefore no trace-function theorem read supplies (0.2) pointwise in every target.

## 2. First independent simplification: targets divisible by 3 are trivial

This small congruence observation sharpens G162's fixed-`d=3` diagnosis.

Suppose `3|N`, say `N=3M`. Then

\[
N-3c=3(M-c)
\]

is divisible by `3`. If `Lambda(N-3c)` is nonzero, `N-3c` must be a prime power. A prime power divisible by `3` is a power of `3`, so

\[
N-3c=3^j.
\]

Each `j` determines at most one `c`, there are `O(log N)` possible `j`, `Lambda(3^j)=log 3`, and `|mu(c)|<=1`. Hence for bounded `w`,

\[
\boxed{S_3(N)=O_w(\log N)\qquad(3\mid N).}
\tag{2.1}
\]

Thus the only genuinely hard even targets are

\[
N\equiv2,4\pmod6,
\qquad (N,3)=1.
\tag{2.2}
\]

This does not solve any nontrivial Goldbach class, but it lets the missing theorem be stated on the exact necessary residue classes instead of all even `N`.

## 3. Prime-power removal

For `(N,3)=1`, put `p=N-3c`. Every prime power `q^j`, `j>=2`, determines at most one `c`. There are `O(N^{1/2})` such prime-power values up to `N`, and each has von Mangoldt weight at most `log N`. Therefore

\[
S_3(N)
=\sum_{\substack{p\ \mathrm{prime}\\p\equiv N\ (3)}}
(\log p)\mu\!\left(\frac{N-p}{3}\right)
 w\!\left(\frac{N-p}{3N}\right)
+O_w(N^{1/2}\log N).
\tag{3.1}
\]

Since `N^(1/2) log N=o(N/log N)`, the fixed-target theorem question is unchanged if the `Lambda` factor is replaced by the corresponding log-weighted prime sum. This makes comparison with shifted-prime theorems legitimate without hiding a prime-power issue.

## 4. Exhaustion of the legal elementary reparameterizations

The task asks to distinguish additive shift, reflection, growing intercept, arithmetic progression, and slope averaging. The same invariant appears in all one-dimensional legal changes: the two affine forms have opposite slopes, and the intercept encoding the Goldbach target grows like `N`.

### 4.1 Native additive-affine form

Equation (0.1) is

\[
\mu(c)\,\Lambda(N-3c).
\]

The two affine forms in `c` have slopes `+1` and `-3`. This is not a parallel fixed-shift pair.

Any common invertible affine reparameterization `c=c_0+qt` multiplies both slopes by the same nonzero `q`, giving slopes `+q` and `-3q`. Their ratio remains `-3`. A published pair `f(t+h_1)g(t+h_2)` has equal slopes and ratio `+1`. No common affine change converts one geometry into the other.

### 4.2 Reflection/growing-intercept form

Write

\[
N=3M+r,\qquad r\in\{1,2\}
\]

for the hard residue classes and set `n=M-c`. Then exactly

\[
\boxed{
S_3(N)=\sum_n \mu(M-n)\Lambda(3n+r)
 w\!\left(\frac{M-n}{N}\right).
}
\tag{4.1}
\]

This is the clean theorem-facing form: Möbius is evaluated at a **reflection with growing intercept** `M~N/3`, while the prime detector is on the fixed linear progression `3n+r`.

The difference between the arguments is not fixed; it is

\[
(3n+r)-(M-n)=4n+(r-M),
\]

which varies over the full summation interval. Calling (4.1) a “shifted-prime” correlation therefore changes the problem.

### 4.3 Prime/arithmetic-progression form

Set `p=N-3c`. Then `p≡N (mod 3)` and

\[
\boxed{
S_3(N)=\sum_{p\equiv N\ (3)}
\Lambda(p)\mu\!\left(\frac{N-p}{3}\right)
 w\!\left(\frac{N-p}{3N}\right).
}
\tag{4.2}
\]

The modulus `3` is fixed and harmless. But ordinary prime-distribution theorems in the progression `p≡N (mod3)` cannot retain the signed reflected weight `mu((N-p)/3)`. Bombieri–Vinogradov or Siegel–Walfisz only controls the prime discrepancy against much simpler progression weights; it does not average this Möbius reflection away.

Splitting `c` into further residue classes `c=a+qt` produces

\[
\mu(a+qt)\Lambda(N-3a-3qt),
\]

with the same opposite-slope geometry and the same target-sized intercept. Character orthogonality can enforce a progression but does not turn the pulled-back Möbius sequence into a multiplicative function of `t`, nor does it create a target average.

### 4.4 Fourier coefficient form

Ignoring the fixed smooth localization for notation,

\[
\sum_c\mu(c)\Lambda(N-3c)
=\int_0^1 S_\mu(3\alpha)S_\Lambda(\alpha)e(-N\alpha)\,d\alpha.
\tag{4.3}
\]

Thus `S_3(N)` is one prescribed Fourier coefficient of a Möbius–prime product. Davenport makes the standard major-arc Möbius piece arbitrarily log-small, as already used in Route085/G162, but the minor coefficient is the unresolved fixed-target object. One-variable `L^infinity` Möbius cancellation plus Parseval/Cauchy has the wrong normalization and loses the sign.

### 4.5 Slope averaging is a different theorem

If one enlarges the packet to

\[
\sum_{d\in\mathcal D}\gamma_d\sum_c\mu(c)\Lambda(N-dc)w_d(c/N),
\]

then a genuine average over slopes/moduli `d` may allow dispersion or AP technology. G189 fixes `d=3`; there is no such family to spend. Isolating one term of a signed slope average has no positivity principle giving the same bound.

At the Route086 level, summing **all** `d` with the exact `mu*log=Lambda` coefficients reconstructs the second von Mangoldt convolution and returns to binary Goldbach. That is a legal recombination, but it does not prove the isolated `d=3` packet is small.

Therefore an internal slope average cannot be substituted for the required fixed-slope theorem.

## 5. Theorem-interface classification

| Source/interface | What it averages or controls | Why it does not give fixed `S_3(N)` |
|---|---|---|
| Lichtman shifted primes | `sum_{h<=H}|sum_{p<=X} mu(p+h)|`; higher versions also average Möbius shifts | our Möbius argument is `(N-p)/3`, slope `-1/3`, with intercept `N/3`; there is no fixed additive `h`, and the useful theorem averages `h` |
| MRT / classical averaged Chowla | additive shifts averaged over a box | fixed `d=3` gives one opposite-slope target, not an averaged shift family; logarithmic relative gains do not create pointwise control |
| MRSTT 2026 short-interval Fourier uniformity | almost all interval starts | a prescribed Goldbach target/interval start may be exceptional; no every-target conclusion |
| Tao–Teräväinen 2026 | natural two-point multiplicative correlations, outside exceptional outer scales, with small affine parameters | wrong coefficient class and opposite-slope, target-sized intercept; one prescribed `N` may also be an exceptional scale |
| Guo v3 pointwise polylog-shift | harmonic parallel-shift correlation | wrong weight and geometry; no unweighted fixed reflection theorem |
| Guo v3 arbitrary-`b` long-window moment | averages translation `h` | when encoded against `Lambda(T-3m)`, changing `h` changes target `N=T-3h`; the strong gain is target-averaged |
| AP distribution / BV / SW | primes averaged over residues/moduli or fixed simple progression | modulus `3` is easy, but the reflected Möbius quotient remains an arbitrary signed weight |
| FKM/Korolev/trace functions | finite-field trace/reciprocal phases, usually after Poisson/dispersion; often prime modulus | fixed `d=3` has no such phase/family before a Cauchy step that destroys the linear Möbius sign; 2026 square-free/smooth trace-function results concern a different parameter |
| slope/modulus averaging | average over `d` or `q` | G189 has `d=3` fixed; summing all `d` simply recombines to the original Goldbach convolution |

No audited theorem crosses all three requirements simultaneously:

1. **ordinary/Cesàro strength at `o(N/log N)`**;
2. **one prescribed fixed target `N` with no exceptional target/scale**;
3. **the opposite-slope Möbius–prime geometry** of (4.1)/(4.2).

## 6. Exact quantifier obstruction

The strongest current near-matches fail primarily by quantifier, not by a missing logarithm.

- MRSTT 2026 permits an exceptionally sparse set of interval starts, but G189 needs the one deterministic start/target tied to `N`.
- Tao–Teräväinen permits an exceptionally sparse set of outer scales, but every sufficiently large even `N` is required.
- Lichtman averages the shift entering Möbius.
- Guo Theorem 1.3 averages a translation variable; under the natural encoding of `Lambda(N-3c)` this is literally an average over `N` in one congruence class modulo `3`.

An exceptional set of density `log^{-A}N` for every fixed `A` cannot be silently discarded in a pointwise Goldbach proof. A single prescribed `N` may remain exceptional at every stage.

## 7. Weakest missing fixed-target theorem

Because (2.1) already handles `3|N`, no theorem is needed there. For the **specific fixed weight `w` of the packet**, the weakest local statement that exactly removes this first robust Route086 `d>1` strip is:

> For every sufficiently large even `N` with `(N,3)=1`,
> \[
> \boxed{
> \sum_c\mu(c)\Lambda(N-3c)w(c/N)=o(N/\log N),
> }
> \tag{7.1}
> \]
> uniformly in those `N`.

Equivalently, for `N=3M+r`, `r in {1,2}`, in the compatible parity classes,

\[
\sum_n\mu(M-n)\Lambda(3n+r)w((M-n)/N)=o(N/\log N).
\tag{7.2}
\]

Nothing stronger is logically required for G189's packet:

- `d` need not vary;
- no average over `N` is allowed or needed;
- one does not need all smooth weights, only the fixed packet weight (a theorem uniform over a fixed class of interior smooth weights would be more reusable but stronger);
- no power saving is required;
- no statement is needed for `3|N` because of (2.1).

This theorem is only a **local strip-removal theorem**, not a proof of Goldbach. Route085 still has the `d=1` centered atom/coupled minor and Route094 still has other transition/high-high regions unless separately eliminated.

## 8. Audit verdict

- **PROVED (elementary):** if `3|N`, then `S_3(N)=O_w(log N)`.
- **PROVED (algebraic):** for `(N,3)=1`, the packet has exactly equivalent native affine, growing-intercept reflection, and fixed-AP prime forms (4.1)/(4.2); common affine changes preserve the opposite-slope invariant.
- **LITERATURE AUDIT:** Lichtman, MRSTT 2026, Tao–Teräväinen 2026, Guo v3, and current trace-function results do not supply `o(N/log N)` for every fixed even target in the hard residue classes.
- **OPEN:** the fixed-target theorem (7.1).
- **NOT CLAIMED:** a lower bound for `S_3(N)`, impossibility of future methods, or closure of the other Route085/094 regions.

Goldbach remains open.

## 9. Completion integrity

Independent filesystem SHA-256 of `RESULT.md`:

```text
9a8639107d571bf175456126a50919847d076ba33d91cad922b35f3147b38594
```

Scoped `git diff --check -- outputs/G189` returned clean. Scoped `git status --short -- outputs/G189` showed only the new untracked `outputs/G189/` directory. No Lean/lake and no push were run.
