# G162 RESULT — symmetric two-Möbius coordinate: hostile verdict

## Verdict

**Route086 is not presently a stronger analytic route. It is an exact repackaging of the Route085/G152 centered binary problem.** Its main value is diagnostic: it changes where the obstruction is visible, but no cited theorem produces the missing pre-Cauchy cancellation.

The strongest hostile conclusions are:

1. The identity
   \[
   T_N=\sum_{ab+cd=N}\mu(a)\mu(c)\log b\,G_N(d)
   =r_\Lambda(N)+\mathfrak S(N)C_\mu(N)
   \]
   is exactly reversible. There is no gain until a theorem is applied.
2. Factor localization generally **does not commute** with the Möbius–log convolution. A hard-looking four-factor box may disappear if one first performs a legal full recombination on one product side.
3. A concrete false survivor is `b=d=2`: before recombination it looks like an additive `mu*mu` correlation, but after recombining `(a,b)` it becomes
   \[
   (\log2)\sum_c\mu(c)\Lambda(N-2c)\ll (\log N)^2
   \]
   because `N-2c` is even and `Lambda` is then supported only on powers of `2`.
4. The **first robust `d>1` survivor** is the next odd boundary, already `d=3`. After the strongest legal one-sided recombination it is
   \[
   U_{3,w}(N)
   =(\log3)\sum_c\mu(c)\Lambda(N-3c)w(c/N),
   \]
   with `w` supported, say, on `1/12 <= c/N <= 1/6`, so both additive sides remain macroscopic. No ABL / Topaçoğulları / DFI / Bettin–Chandee / Maynard / Wright theorem checked here gives
   \[
   U_{3,w}(N)=o(N/\log N)
   \]
   uniformly for every even `N` without first losing the Möbius sign in Cauchy/dispersion or changing to a modulus-averaged problem.
5. Hence **`d=1` is not the only obstruction**. The `d=2` candidate is fake, but `d=3` survives.
6. I do **not** claim that an entire fixed-power range `D=N^delta`, `delta>0`, is inaccessible. An average over growing `d` could be useful. The certified obstruction is a `D\asymp1`, `d>1` odd boundary strip.

So the correct status is:

> **equivalent global problem; useful coordinate; no new closure theorem; first invariant survivor = fixed odd `d=3` Möbius–prime correlation.**

---

## 1. Exact algebra and symmetry limits

For `d>1`, `G_N(d)=log d`, hence

\[
\sum_{cd=m}\mu(c)G_N(d)=\sum_{cd=m}\mu(c)\log d=\Lambda(m).
\]

The `d=1` term contributes the exceptional atom

\[
\mathfrak S(N)\mu(m).
\]

Therefore

\[
\mu*G_N=\Lambda+\mathfrak S(N)\mu,
\]

and Route086 is exactly

\[
T_N=r_\Lambda(N)+\mathfrak S(N)C_\mu(N).
\]

By Route085/G151,

\[
T_N=\mathfrak S(N)N+\mathcal R_{\rm cent,\mathfrak m}(N)+O_A(N/L^A).
\]

Thus proving Route086 at the required scale is exactly proving the existing coupled minor problem in another coordinate.

The formal two-product symmetry is genuine only for `d>1`; the `d=1` atom is asymmetric by construction.

---

## 2. Localization rule: the main adversarial correction

A product weight commutes with convolution:

\[
\sum_{ab=n}\mu(a)\log b\,W(ab)=W(n)\Lambda(n).
\]

A factor weight does not:

\[
\sum_{ab=n}\mu(a)\log b\,W_A(a)W_B(b)
\neq W(n)\Lambda(n)
\]

in general.

Therefore:

- smoothing and dyadic partitioning are legal only if every box is retained;
- Mellin separation of a product weight is legal but adds no cancellation;
- full recombination on a side must be attempted **before** declaring one of its factor boxes hard;
- Cauchy before recombination can destroy exactly the Möbius sign one hoped to exploit.

This is the symmetric analogue of Route083's “recombine the full hyperbola before localization” warning.

---

## 3. Four-variable exponent geometry: a real positive region

In the two-macroscopic-product regime write

\[
A=N^\alpha,\quad B=N^\beta,\quad
C=N^\gamma,\quad D=N^\delta,
\]

with

\[
\alpha+\beta=1,\qquad \gamma+\delta=1.
\]

Fix `a~A,c~C`, put `g=(a,c)`, and solve

\[
ab+cd=N.
\]

When `g|N`, the solutions form a one-dimensional lattice whose length inside a smooth macroscopic box is

\[
\asymp \frac{Ng}{AC}.
\]

Smooth summation gives a zero-frequency main plus `O(1)` discretization error per `(a,c)`. Including the two log weights and summing absolutely gives

\[
E_{A,C}\ll AC\,L^2.
\]

Consequently any fixed-power region

\[
\alpha+\gamma\le 1-\eta
\]

has a power-saving **error**. More quantitatively, if

\[
AC\le N/L^{3+K},
\]

then the geometric discrepancy is `o(N/L)`.

This is a genuine theorem region, but it is only an asymptotic evaluation region: the zero-frequency main must remain in the coupled sum and is not licensed to be discarded sectorwise.

The elementary lattice mechanism ceases to give the desired saving at the critical/sparse threshold

\[
AC\gtrsim N \quad (\alpha+\gamma\ge1).
\]

---

## 4. False survivor rejected: `b=d=2`

Freezing all four factors too early gives

\[
(\log2)^2\sum_{a+c=N/2}\mu(a)\mu(c),
\]

which looks like a binary Möbius correlation and would be an attractive obstruction.

It is not robust.

Keep only `d=2` fixed and first sum the whole `(a,b)` convolution:

\[
(\log2)\sum_c\mu(c)\Lambda(N-2c).
\]

For even `N`, every `N-2c` is even. Hence `Lambda(N-2c)` is nonzero only when the argument is a power of `2`; there are `O(L)` possibilities, each of size `O(L)`. Thus

\[
U_2(N)\ll L^2.
\]

So `b=d=2` is a localization artifact, not the first surviving theorem obstruction. The same argument removes every fixed even `d`.

---

## 5. First true `d>1` survivor: `d=3`

Fix `d=3` and perform the strongest legal recombination on the other product side:

\[
\sum_{ab}\mu(a)\log b=\Lambda(ab).
\]

This leaves

\[
U_3(N)=(\log3)\sum_c\mu(c)\Lambda(N-3c).
\]

Using a smooth `w` supported in `c/N in [1/12,1/6]` gives the interior strip

\[
U_{3,w}(N)
=(\log3)\sum_c\mu(c)\Lambda(N-3c)w(c/N),
\]

where both `3c` and `N-3c` are `\asymp N`.

Unlike the even-`d` case, parity does not collapse the prime variable: for even `N`, odd `c` give odd `N-3c`.

The only exact way to make this fixed-`d` object disappear is to sum across all `d` boxes and reconstruct the second `mu*log=Lambda` convolution. But that simply undoes the localization and returns to binary Goldbach. Therefore `d=3` is invariant under every recombination that preserves the local `d=3` question.

Its standard major-arc portion is harmless at arbitrary logarithmic accuracy because the long Möbius sum has Davenport/Siegel–Walfisz cancellation there. The unresolved part is a fixed-target coupled minor correlation.

A minimal theorem that would kill this first survivor is

\[
\boxed{
\sum_c\mu(c)\Lambda(N-3c)w(c/N)=o(N/\log N)
}
\]

uniformly in even `N` for one fixed interior smooth `w`.

No such theorem was found in the cited families.

---

## 6. Why the named theorem families do not close `d=3`

| Source | What the theorem actually controls | First mismatch with `U_{3,w}` |
|---|---|---|
| Assing–Blomer–Li `PrimeAp` | prime discrepancy averaged over moduli `q`, with fixed residue data | no outer modulus family; the Möbius weight is on the affine quotient `(N-n)/3` |
| Assing–Blomer–Li `TypeII` | product coefficients in an AP discrepancy `u_R(...;q)` | post-dispersion/modulus-averaged geometry, not fixed additive target |
| Assing–Blomer–Li automorphic shifted convolution | Hecke coefficient against a ternary product/shift | wrong coefficient class |
| Topaçoğulları | shifted correlations of divisor functions `d_k` and `d`; difficult cells handled after Cauchy | no arbitrary signed Möbius–prime coefficient pair |
| Duke–Friedlander–Iwaniec | bilinear reciprocal Kloosterman phases with arbitrary coefficients | reciprocal phase only appears after transformation/Cauchy; the needed Möbius sign is then in an energy norm |
| Bettin–Chandee | trilinear reciprocal Kloosterman fractions with arbitrary coefficients | same post-Cauchy interface; extra family is not present in fixed `d=3` |
| Maynard | AP discrepancy averaged over large/factorable moduli | wrong geometry; fixed target versus modulus average |
| Wright | AP discrepancy for unbalanced convolutions, requiring a Siegel–Walfisz coefficient | wrong geometry; source itself notes the `mu*log` prime convolution still does not admit a fixed beyond-square-root AP theorem |

The phrase “arbitrary coefficients” in DFI/BC is therefore not enough: those theorems are powerful only **after** the additive equation has been converted to reciprocal phases, and their own proof architecture begins with Cauchy. That is precisely too late for the sign-sensitive step sought here.

---

## 7. Cauchy does not meet the normalization

For the `d=3` strip, direct Cauchy gives

\[
|U_{3,w}(N)|^2
\le (\log3)^2
\Big(\sum |\mu(c)|^2\Big)
\Big(\sum \Lambda(N-3c)^2|w(c/N)|^2\Big),
\]

which is naturally of `N^2` times logarithmic size before any new cancellation. It does not yield `o(N/L)`.

This is the same structural failure emphasized by G126/G152: once the Möbius sign is converted into an `L^2` norm, the diagonal is already too large for the Goldbach normalization.

---

## 8. Is `d=1` the only obstruction?

**No.**

- `d=1`: the known centered Möbius boundary.
- `d=2`: fake obstruction; parity plus one-sided recombination makes it `O(L^2)`.
- `d=3`: genuine surviving fixed-target Möbius–prime correlation.

I did not establish that a fixed-power dyadic range `D=N^delta` with `delta>0` survives all available averaging technology. The honest positive statement is narrower: a fixed `D\asymp1` odd boundary already suffices to disprove “only `d=1` remains.”

---

## 9. Comparison with Route070 / G152

### Logical strength

**Equivalent globally.** Both reduce to the same Route085 centered minor quantity. Route086 cannot be strictly stronger because exact recombination returns the original pair.

### Theorem-facing usefulness

Route086 does remove Route070's conspicuous “quotient remains prime” mismatch, but it replaces it with two complete Möbius divisor sums whose useful cancellation is destroyed by premature factor localization or Cauchy.

After one-side recombination, the first survivor is again a fixed-target prime-versus-Möbius correlation, exactly the type of norm barrier highlighted by G152. Thus the apparent symmetry has not crossed the binary barrier; it has only moved it.

My classification is therefore:

> **Route086 is laterally equivalent to Route070/G152, and arguably weaker as a current theorem interface unless a genuinely pre-Cauchy two-sided signed theorem is added.**

---

## 10. Weakest missing theorem exposed here

To eliminate only the earliest invariant `d>1` strip, it is enough to prove a fixed-target affine Möbius–prime theorem:

> For one fixed odd `k>=3` (already `k=3`) and a fixed smooth `w` compactly supported in `(0,1/k)`, uniformly for even `N`,
> \[
> \sum_c\mu(c)\Lambda(N-kc)w(c/N)=o(N/\log N).
> \]

This is **not** claimed sufficient for full Goldbach closure. Full Route086 still needs either:

- a uniform family version across all remaining `d` scales with summable errors and correct cross-strip mains, or
- directly the already identified coupled minor estimate
  \[
  r_{\mathfrak m}(N)+\mathfrak S(N)C_{\mu,\mathfrak m}(N)=o(N/\log N).
  \]

---

## Status labels

- **PROVED (algebraic):** Route086 identity and reversibility.
- **PROVED (local geometry):** main-subtracted lattice discrepancy `O(AC L^2)`; hence power-saving error for `alpha+gamma<1` with a fixed gap.
- **PROVED (diagnostic):** `d=2` fixed strip collapses to `O(L^2)` after legal recombination/parity.
- **AUDITED / NOT CLOSED:** `d=3` fixed odd strip survives all cited theorem interfaces checked.
- **NOT CLAIMED:** actual lower bound for `U_{3,w}`; impossibility of every future theorem; survival of every fixed-power `D=N^delta` range.

The conservative final answer is therefore **negative for Route086 as a closure route, positive as a diagnostic coordinate**.
