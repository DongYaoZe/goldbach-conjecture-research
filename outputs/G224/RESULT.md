# G224 RESULT — Li Z4 / t11 versus Maynard Route097

## Verdict

**No new fixed-power factorization cell is obtained from Li v6.**

Let

\[
t=\theta_1+\theta_2,
\]

as Li explicitly does, and orient the factorization so that the small factor has exponent

\[
\beta=\theta_2,\qquad \theta_1=t-\beta.
\]

### 1. Li Theorem t11: exact equality of invariant exponent geometry

Li t11 assumes

\[
Q_1^2Q_2<x^{1-\varepsilon},\qquad
Q_1^7Q_2^{12}<x^{4-\varepsilon}.
\]

Eliminating `theta_1=t-beta` gives exactly

\[
\boxed{
2t-1+\varepsilon<\beta<\frac{4-7t}{5}-\frac{\varepsilon}{5}.
}
\]

Hence, after suppressing arbitrarily shrinkable epsilon slack,

\[
\boxed{
2t-1<\beta<\frac{4-7t}{5},
}
\]

which is **exactly the Maynard/Route097 divisor window** certified in G196.

The opposite factor exponent `rho=theta_1` satisfies the complementary window

\[
\frac{12t-4}{5}+\frac{\varepsilon}{5}<\rho<1-t-\varepsilon,
\]

so checking the reverse physical factor orientation adds no second cell: it is the same unordered split under `rho=t-beta`.

The limiting endpoint is again

\[
\boxed{t<\frac9{17}}.
\]

Literally, Li's displayed t11 margins are nonempty when `17t<9-6 epsilon`, whereas G196's convenient safe Maynard trim is nonempty when `17t<9-15 epsilon`. This is only epsilon-normalization: every fixed point in the common open window is covered by Maynard after choosing a smaller slack. It is not a strict fixed-exponent extension.

### 2. Li Z4: globally a strict subset

Li's two `Z4` branches eliminate to

\[
\begin{aligned}
Z_A(t):&\quad
 t-\frac8{17}\le\beta<t-\frac5{11},\quad
 \beta\ge10-19t,\quad
 \beta\le\frac{4-7t}{5}-\frac{12}{5}\varepsilon,\\[1mm]
Z_B(t):&\quad
 t-\frac{10}{21}<\beta<t-\frac8{17},\quad
 \beta\ge10-19t,\quad
 \beta\ge2t-1+2\varepsilon.
\end{aligned}
\]

Ignoring only epsilon collars, their union has the pointwise structure

\[
\boxed{
Z_4(t)=
\begin{cases}
\varnothing, & t\le 23/44,\\
[10-19t,(4-7t)/5], & 23/44<t<11/21,\\
(2t-1,(4-7t)/5)\ \text{in relative interior}, & 11/21\le t<9/17.
\end{cases}
}
\]

Therefore the correct global classification is:

\[
\boxed{Z4\text{ is a strict subset of the Maynard window.}}
\]

It becomes pointwise equal to the full Maynard open window only on the high-total segment

\[
\boxed{11/21\le t<9/17.}
\]

There is **no strict extension**.

### 3. Rational strict-subset witness

Take

\[
t=\frac{13}{25},\qquad \beta=\frac1{20},\qquad
\theta_1=\frac{47}{100}.
\]

Then

\[
\frac1{25}=2t-1<\frac1{20}<\frac9{125}=\frac{4-7t}{5},
\]

so the point lies strictly inside Maynard's window. But Li's first Z4 branch would require

\[
\beta\ge\frac{10-19(47/100)}{20}
=\frac{107}{2000}>\frac1{20},
\]

so it is not in Z4.

For comparison, at `t=21/40` the Z4 branch boundary is

\[
\beta_*=t-\frac8{17}=\frac{37}{680},
\]

and the two branches stitch at this value to cover the full structural Maynard window

\[
\frac1{20}<\beta<\frac{13}{200}.
\]

### 4. Fixed residue is a separate obstruction

Li v6 explicitly says the residue `a` is fixed (globally in the introduction, and again in Theorem t11). The Goldbach application needs a residue tied to the growing even target, schematically `a=N_G`.

No uniformity allowing this growing residue is stated in t11. Thus even where the exponent geometry matches Route097, Li t11 is **not currently a black-box replacement** for the Goldbach progression estimate without an additional growing-residue uniformity argument.

## Final classification

- **Li t11:** invariant exponent window = **exactly Maynard Route097**.
- **Li Z4:** **strict subset globally**; full-window equality only for `11/21 <= t < 9/17` after ignoring epsilon collars.
- **Endpoint:** still `9/17`; no new exponent range.
- **Both factor orientations:** complementary descriptions of the same factorization, no added cell.
- **Applicability:** fixed-residue `a` remains an independent blocker for direct Goldbach use.

Detailed derivation and epsilon/rational checks are in `outputs/G224/TRACE.md`.
