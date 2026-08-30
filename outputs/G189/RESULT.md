# G189 RESULT — no current theorem closes the fixed d=3 Möbius–prime packet

Date: 2026-08-30

## Executive verdict

**NO-MATCH for every fixed even target.** After independently checking Routes085/086/093/094, G162/G164/G169, and the relevant current theorem interfaces, I found no published/current preprint theorem implying

\[
S_3(N):=\sum_c\mu(c)\Lambda(N-3c)w(c/N)
=o(N/\log N)
\tag{G189.1}
\]

uniformly for every sufficiently large even `N` for the fixed interior smooth weight `w`.

There is one useful sharpening of the inherited G162 diagnosis:

\[
\boxed{3\mid N\quad\Longrightarrow\quad S_3(N)=O_w(\log N).}
\tag{G189.2}
\]

Indeed `N-3c` is then divisible by `3`, so `Lambda(N-3c)` can be nonzero only when `N-3c` is a power of `3`. Thus the genuinely unresolved targets are only

\[
\boxed{N\equiv2,4\pmod6.}
\tag{G189.3}
\]

For those targets, every legal one-dimensional reparameterization leaves the same essential object: a fixed-target, opposite-slope Möbius–prime correlation with a target-sized intercept. The strongest modern near-matches average precisely the variable that Goldbach requires to remain fixed: Lichtman averages additive shifts, MRSTT 2026 has almost-all interval starts, Tao–Teräväinen 2026 permits exceptional outer scales, and Guo v3 obtains its strongest arbitrary-sequence gain only after averaging a translation which, under the natural encoding of this packet, averages the target `N` itself. Current trace-function theorems control a different post-Poisson/reciprocal-phase geometry and do not attach directly to fixed `d=3` before a sign-destroying Cauchy/dispersion step.

Therefore the exact weakest new statement exposed by G189 is simply the fixed packet itself, restricted to the only hard residue classes:

> **Fixed-target `d=3` Möbius–prime cancellation.** For the one fixed smooth interior weight `w` occurring in the Route086 packet, uniformly for every sufficiently large even `N` with `(N,3)=1`,
> \[
> \boxed{
> \sum_c\mu(c)\Lambda(N-3c)w(c/N)=o(N/\log N).
> }
> \tag{G189.4}
> \]

No average over targets, scales, shifts, slopes, or moduli may replace the uniform quantifier in (G189.4). No power saving and no family of `d` or `w` is required for this minimal local statement.

This would remove the first robust fixed odd `d>1` strip from Route094, but **would not by itself prove Goldbach** or dispose of the `d=1` centered atom and other unresolved Route085/094 regions.

---

## 1. Exact simplifications

### 1.1 The class `3|N` is elementary

Let `N=3M`. Then

\[
N-3c=3(M-c).
\]

If `Lambda(N-3c)\ne0`, the integer `N-3c` is a prime power. Since it is divisible by `3`, that prime must be `3`; hence

\[
N-3c=3^j.
\]

There are `O(log N)` possible exponents, each contributes `Lambda(3^j)=log3`, and `|mu(c)|<=1`. Thus

\[
|S_3(N)|\ll_w\log N.
\]

So a future theorem need not cover the even class `N≡0 mod6` at all.

### 1.2 Prime powers beyond primes are negligible

When `(N,3)=1`, every prime power `q^j`, `j>=2`, occurring as `N-3c` determines one `c`; there are `O(N^{1/2})` such values and each has weight at most `log N`. Hence

\[
S_3(N)
=\sum_{\substack{p\ {m prime}\\p\equiv N\ (3)}}
(\log p)\mu\!\left(\frac{N-p}{3}\right)
 w\!\left(\frac{N-p}{3N}\right)
+O_w(N^{1/2}\log N).
\tag{1.1}
\]

The error is `o(N/log N)`. Thus the obstruction is genuinely a Möbius-on-primes correlation, not a prime-power artifact.

---

## 2. All legal elementary coordinates retain the obstruction

Write a hard target as

\[
N=3M+r,\qquad r\in\{1,2\}.
\]

### Native affine coordinate

The two arguments are

\[
c,\qquad N-3c,
\]

with slopes `+1` and `-3`.

### Reflection / growing-intercept coordinate

Put `n=M-c`. Then

\[
\boxed{
S_3(N)=\sum_n\mu(M-n)\Lambda(3n+r)
 w\!\left(\frac{M-n}{N}\right).
}
\tag{2.1}
\]

This is a fixed reflection of Möbius around a growing intercept `M~N/3` against primes in the fixed progression `3n+r`.

### Prime / arithmetic-progression coordinate

Put `p=N-3c`. Then

\[
\boxed{
S_3(N)=\sum_{p\equiv N\ (3)}
\Lambda(p)\mu\!\left(\frac{N-p}{3}\right)
 w\!\left(\frac{N-p}{3N}\right).
}
\tag{2.2}
\]

The modulus `3` is harmless; the hard part is the reflected Möbius weight on the affine quotient.

### Further progression splitting

For `c=a+qt`, the arguments become

\[
a+qt,\qquad N-3a-3qt.
\]

Their slopes are `+q` and `-3q`. A common invertible affine change multiplies both slopes by the same scalar, so their ratio remains `-3`. It can never become the parallel-shift geometry with slope ratio `+1`.

### Fourier coordinate

Without writing the fixed smooth cutoffs explicitly,

\[
\sum_c\mu(c)\Lambda(N-3c)
=\int_0^1 S_\mu(3\alpha)S_\Lambda(\alpha)e(-N\alpha)d\alpha.
\tag{2.3}
\]

The standard major contribution is harmless by Davenport-type Möbius cancellation; the unresolved part is one prescribed minor Fourier coefficient. Cauchy/Parseval loses the Möbius sign at exactly the wrong normalization, as already diagnosed by G162.

These are equivalent coordinates, not distinct cancellation mechanisms.

---

## 3. Current theorem audit

### Lichtman: additive-shift averaging, not a fixed reflection

Lichtman's primary theorem controls

\[
\sum_{h\le H}\left|\sum_{p\le X}\mu(p+h)\right|
=o(H\pi(X))
\]

in the stated growing-shift range, with quantitative variants and higher correlations. The shift entering Möbius is averaged.

In (1.1) the Möbius argument is `(N-p)/3`: as a function of the prime variable it has slope `-1/3` and intercept `N/3`. There is no fixed `h` for which it is `p+h` on a long interval. Reparameterizing to `p=3n+r` gives `mu(M-n)`, still a reflection. Thus Lichtman's theorem does not give (G189.1).

### MRSTT 2026: almost-all interval starts

The 2026 Inventiones theorem gives extremely strong Möbius Fourier uniformity in short intervals, but outside an exceptional set of interval starts. A pointwise Goldbach argument cannot assume that the deterministic interval/target associated to one prescribed `N` avoids that exceptional set.

Hence it is a powerful source for almost-all-target results, not (G189.4).

### Tao–Teräväinen 2026: natural correlations, but exceptional scales and wrong geometry

Tao–Teräväinen give genuine natural/Cesàro two-point multiplicative correlation estimates outside a common exceptional set of scales, including small-affine-form specializations. The packet (2.1) has a prime/von-Mangoldt detector, opposite slopes, and a growing intercept `M~N`, not a pair of small parallel multiplicative shifts. Moreover one prescribed Goldbach scale may lie in the exceptional scale set.

No theorem there gives (G189.4).

### Guo v3: strongest near-match spends a target average

Current Guo v3 is stronger than the older `1/700` packet: all fixed-polylog shifts are handled pointwise in a logarithmic average, while Theorem 1.3 gives arbitrarily strong logarithmic tails for an arbitrary 1-bounded second sequence when averaged over polynomial shift windows `H>=x^theta`, `theta>1/3`.

The arbitrary-sequence flexibility can see the present geometry only by spending the translation average. Schematically choose

\[
b_T(m)=\Lambda(T-3m)/(\log T).
\]

Then

\[
b_T(n+h)=\Lambda((T-3h)-3n)/(\log T).
\]

Thus the shift variable moves

\[
N=T-3h.
\]

So the strong `h`-average becomes a **target average in one residue class modulo 3**. This is a genuine almost-all-target near-match, analogous to G164's reflection result, but it cannot control one prescribed even `N`. At `H=1` the strong averaged theorem disappears; the remaining pointwise fixed-shift theorem is logarithmically weighted and has the wrong parallel-shift structure.

### Trace-function / reciprocal-phase theorems

Current trace-function results, including Shao–Shparlinski–Wijaya 2026, concern finite-field/Kloosterman trace functions, typically modulo a prime, sometimes summed over square-free or smooth parameters. Fouvry–Kowalski–Michel and Korolev-type results similarly become relevant to Route088 only after Poisson/reciprocal transformations.

The fixed `d=3` packet has neither an outer modulus family nor a reciprocal phase before dispersion. Introducing such a phase by Cauchy/dispersion first turns the Möbius sign into an energy norm, recreating the known normalization barrier. Therefore these theorems do not furnish (G189.4).

---

## 4. The distinction among the five requested geometries

| Geometry | Exact status for `S_3(N)` | Current theorem outcome |
|---|---|---|
| additive shift | cannot be obtained by a common affine change; slopes have ratio `-3` | shifted-prime/Chowla theorems do not attach |
| reflection | exact form `mu(M-n)Lambda(3n+r)` | current pointwise reflection theorem at this strength is absent |
| growing intercept | `M~N/3` in the reflected Möbius argument | small-affine-parameter theorems do not cover it uniformly |
| arithmetic progression | prime lies in fixed class `p≡N mod3` | AP distribution does not handle the signed quotient weight `mu((N-p)/3)` |
| slope averaging | would require averaging `d`; G189 fixes `d=3` | a `d`-average cannot be used to bound one signed slope term; summing all `d` reconstructs Goldbach |

The first irreparable feature is therefore not the fixed modulus `3`. It is the conjunction

\[
\boxed{
\text{fixed target} + \text{opposite slopes} + \text{Möbius sign against a prime detector}.
}
\]

---

## 5. Weakest missing theorem, stated without unnecessary strength

The inherited G162 statement can be weakened slightly because the residue class `3|N` is already elementary.

For the single packet weight `w`, it suffices to prove:

\[
\boxed{
\forall\ \text{sufficiently large even }N\equiv2,4\pmod6,
\qquad
\sum_c\mu(c)\Lambda(N-3c)w(c/N)=o(N/\log N)
}
\tag{5.1}
\]

uniformly in `N`.

Equivalent growing-intercept form:

\[
\sum_n\mu(M-n)\Lambda(3n+r)w((M-n)/N)
=o(N/\log N),
\quad N=3M+r,\ r\in\{1,2\}.
\tag{5.2}
\]

This is the **weakest exact fixed-target statement** needed to delete the first robust odd `d>1` Route094 strip:

- one fixed slope `3`;
- one fixed smooth weight;
- only the two hard even residue classes;
- little-`o(N/log N)`, not a power saving;
- no uniformity in a family of slopes, weights, shifts, or moduli;
- crucially, no exceptional target or scale.

No current theorem audited here supplies it.

---

## 6. Scope of any future success

Even a proof of (5.1) would not close Route085. It would remove the first certified fixed-small-`d` survivor and show that G162's `d=3` diagnostic is controllable, but Route094 still lists the product-macroscopic `d=1` centered atom and other transition/high-high material unless separately eliminated. The global centered minor remains the true Goldbach obstruction.

### Claim status

- **proved_lemma:** (G189.2), the `3|N` bound;
- **proved_lemma:** algebraic equivalence of the native, reflected, and AP coordinates and the opposite-slope invariant;
- **literature:** the theorem interfaces summarized above;
- **open:** (G189.4)/(5.1);
- **not claimed:** Goldbach closure, a lower bound for `S_3`, or impossibility of future methods.

**Goldbach remains open.**
