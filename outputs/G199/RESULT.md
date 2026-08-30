# G199 RESULT — replacement hostile source audit of Route097 Maynard corridor

## Classification

**Verdict:** `validated_partial_literature_attachment / complete_shell_negative`.

The Maynard corridor recorded in Route097 survives a fresh primary-source audit, but only with the exact arithmetic-subsector scope already suggested there and with one important precision about `epsilon`.

On a fixed-share smooth `d>1` Route086 box, orient first with `a` as modulus. Let

\[
A=X^\alpha,\qquad C=X^\gamma,\qquad D=X^{1-\gamma},
\]

where `X\asymp N_G` is the local product/Goldbach scale and `N_G` denotes the fixed even Goldbach target. Restrict to the reduced squarefree modulus sector

\[
(a,N_G)=1,
\]

and to moduli `a` possessing a selected ordered factorization

\[
a=q_1q_2,\qquad q_1\asymp X^\rho,\qquad q_2\asymp X^{\alpha-\rho}.
\]

Then Maynard's primary Proposition `prpstn:Zhang` applies to the centered product-progression discrepancy, after standard smooth separation and logarithmic normalization, provided for the same fixed small `\epsilon` used in the source

\[
\boxed{22\alpha-5\gamma<9-15\epsilon,\qquad 12\alpha+5\gamma<9-15\epsilon.}
\tag{1}
\]

Equivalently, suppressing the fixed positive theorem margin,

\[
\boxed{22\alpha-5\gamma<9,\qquad 12\alpha+5\gamma<9.}
\tag{2}
\]

The reflected orientation, with `c` as modulus and `a` as the Siegel–Walfisz variable, is obtained by exchanging `\alpha` and `\gamma`.

On the diagonal `\alpha=\gamma=t`, the exact source-facing condition is

\[
17t<9-15\epsilon,
\]

so the frequently quoted

\[
\boxed{t<9/17}
\]

is an **epsilon-free open-limit shorthand**: for each fixed `t<9/17`, one chooses the paper's globally fixed small `\epsilon` below the available positive margin. If one freezes a specific `\epsilon_0` once and for all, the literal theorem range is instead

\[
t<\frac{9-15\epsilon_0}{17}.
\]

This distinction does not affect the concrete witness

\[
\boxed{t=21/40,\qquad \rho=37/80,}
\]

for which every structural inequality is strict and the binding requirement is only

\[
0<\epsilon<1/800.
\]

Maynard's source convention says `\epsilon` is one fixed sufficiently small real number (and remarks that `10^{-100}` would probably suffice), so the witness is safely within the theorem regime.

The conclusion is **not** a complete Route093 shell deletion. It controls only the centered discrepancy on a reduced, suitably factorable arithmetic subsector. Prime/rough or inconveniently factorized moduli, nonreduced `(a,N_G)>1` layers, and the retained principal/zero term remain outside this argument. Since Route093's shell cancellation requires a complete smooth `a,c` shell, the Maynard subsector cannot be promoted into deletion of a whole Route093 shell.

No Goldbach closure follows.

---

## 1. Primary source audited

Primary local source:

- James Maynard, *Primes in arithmetic progressions to large moduli III: Uniform residue classes*.
- Local TeX: `outputs/G127/sources/maynard_III/Uniform.tex`.
- SHA-256: `e7c53eaf47783ec05f6a589a677038831cfd131e17de91e9b8ab81ad87133de1`.

The decisive source locations are:

1. lines 305–317: definition of the Siegel–Walfisz condition and the explicit statement that `mu(n)` satisfies it;
2. lines 397–408: Proposition `prpstn:Zhang`;
3. lines 285–289: global convention that `epsilon` is one fixed small real number;
4. lines 2759–2770: proof reduction showing the `q_1` outer supremum, full `q_2` family, compatible residue condition, and the centered discrepancy being estimated.

The proposition states, in source notation,

\[
Q_1Q_2=x^{1/2+\delta},\qquad NM\asymp x,
\]

with

\[
Q_1^7Q_2^{12}<x^{4-10\epsilon},
\qquad
x^{2\delta+\epsilon}Q_1<N<\frac{x^{1-\epsilon}}{Q_1},
\tag{3}
\]

and gives

\[
\sum_{q_1\sim Q_1}\sup_{(b,q_1)=1}
\sum_{q_2\sim Q_2}
\sup_{\substack{(r,q_1q_2)=1\\r\equiv b\pmod{q_1}}}
\left|
\sum_{n\sim N}\alpha_n\sum_{m\sim M}\beta_m
\left(1_{nm\equiv r\,(q_1q_2)}-
\frac{1_{(nm,q_1q_2)=1}}{\phi(q_1q_2)}\right)
\right|
\ll_A \frac{x}{(\log x)^A}.
\tag{4}
\]

The theorem already contains the polynomial-size `q_1,q_2` factor families inside its `L^1` modulus average.

---

## 2. Pre-Poisson centered congruence rederived from Route086

For `d>1`, Route086 gives the exact localized summand

\[
\mu(a)\mu(c)\log b\log d,
\qquad ab+cd=N_G.
\]

Fix `a,c,d`. Then

\[
b=\frac{N_G-cd}{a},
\]

so integrality of `b` is exactly

\[
\boxed{cd\equiv N_G\pmod a.}
\tag{5}
\]

On a fixed additive-share smooth box, introduce the smooth amplitude

\[
F(a,c,d)
=
W_A(a/A)W_C(c/C)W_D(d/D)
W_B\!\left(\frac{N_G-cd}{aB}\right)
\log\!\left(\frac{N_G-cd}{a}\right)\log d,
\]

with the box supported away from the additive endpoints so the logarithm and all derivatives are regular on the natural scales.

For a modulus family `\mathcal F` the relevant theorem-facing centered object is

\[
\boxed{
\mathcal E_{\mathcal F}
=
\sum_{a\in\mathcal F}\mu(a)
\sum_{c,d}\mu(c)F(a,c,d)
\left(
1_{cd\equiv N_G\,(a)}
-
\frac{1_{(cd,a)=1}}{\phi(a)}
\right).
}
\tag{6}
\]

The first indicator reconstructs the original progression constraint. The second term is the arithmetic-progression principal term; it is retained rather than declared small.

This is exactly the correct place to attach Maynard: **before** Poisson. Therefore there is no separate Route088 factor `D/A`, no frequency count `H`, and no post-theorem restoration of nonzero Fourier modes. Those quantities arise only if (6) is Fourier-expanded afterward.

---

## 3. Reduced residue and primitivity

Restrict to

\[
(a,N_G)=1.
\tag{7}
\]

For every solution of (5), if a prime `p` divided both `a` and `cd`, then `p` would divide `N_G`, contradicting (7). Hence

\[
(cd,a)=1,
\]

and in particular

\[
(a,c)=1,
\qquad
(a,d)=1.
\]

Thus the Goldbach residue

\[
r_{q_1q_2}=N_G\pmod{q_1q_2}
\]

is reduced, and for fixed `q_1`

\[
b_{q_1}=N_G\pmod{q_1}
\]

is also reduced. Moreover

\[
r_{q_1q_2}\equiv b_{q_1}\pmod{q_1}.
\]

This matches Maynard's nested residue structure exactly: the outer `b` may be chosen once for each `q_1`, independent of `q_2`, while the full residue may vary with `q_2` subject to compatibility.

The positive result does **not** extend automatically to `(a,N_G)>1`; after gcd extraction both the modulus and its factor geometry change.

---

## 4. Coefficients, Siegel–Walfisz, smooth weights and logarithms

Use Maynard's `n` variable for `c` and `m` variable for `d`:

\[
N_{\rm Maynard}\asymp C=X^\gamma,
\qquad
M_{\rm Maynard}\asymp D=X^{1-\gamma}.
\]

### 4.1 Möbius/SW slot

Maynard explicitly states immediately after his SW definition that `\alpha_n=\mu(n)` satisfies the condition. Hence the natural SW slot is `c`.

The box weights and the separation of the coupled `b`-weight introduce bounded smooth twists of `\mu(c)`. Standard partial summation preserves the SW estimate for such twists; for Fourier/Mellin frequencies truncated at polylogarithmic size, the constants grow at most polylogarithmically and are absorbed by asking for a larger log-saving exponent in Maynard's theorem.

This stability is a technical step, but it is not a new power-saving assumption.

### 4.2 Dense slot

Normalize

\[
\frac{\log d}{\log X},
\]

which is bounded on the dyadic `d`-box, so it is safely divisor-bounded. The factor `\log X` is restored afterward.

### 4.3 Coupled `b` weight

The weight

\[
W_B\!\left(\frac{N_G-cd}{aB}\right)
\log\!\left(\frac{N_G-cd}{a}\right)
\]

depends jointly on the modulus and on `c,d`, so it cannot simply be inserted as one of Maynard's coefficient sequences.

However, on a fixed smooth share box it is a smooth function of the three dimensionless variables

\[
a/A,\qquad c/C,\qquad d/D.
\]

A standard Fourier/Mellin tensor separation on the compact support expresses it, to arbitrary logarithmic accuracy, as a polylogarithmically summable combination of products

\[
f_j(a)g_j(c)h_j(d).
\]

The modulus factor `f_j(a)` is harmless because the final Maynard estimate is already an `L^1` sum of absolute discrepancies; bounded outer weights may be discarded by triangle inequality. The `c`-factor preserves the SW property by partial summation, and the `d`-factor remains bounded/divisor-bounded.

Thus the two original logarithms, tensor separation, and dyadic bookkeeping cost only `\log^{O(1)}X`. Maynard supplies arbitrary log saving, so choosing his log-saving parameter sufficiently large leaves `O_A(X/\log^A X)` for any prescribed final `A`.

---

## 5. The theorem parameters from scratch

Set

\[
Q_1=X^\rho,
\qquad
Q_2=X^{\alpha-\rho},
\qquad
\delta=\alpha-\frac12.
\]

Then `Q_1Q_2=X^\alpha=X^{1/2+\delta}`.

Substituting into (3) gives

\[
7\rho+12(\alpha-\rho)<4-10\epsilon,
\]

hence

\[
\boxed{12\alpha-5\rho<4-10\epsilon.}
\tag{8}
\]

The lower SW-length constraint gives

\[
\rho+2\alpha-1+\epsilon<\gamma,
\tag{9}
\]

and the upper SW-length constraint gives

\[
\gamma<1-\rho-\epsilon.
\tag{10}
\]

Equivalently

\[
\frac{12\alpha-4+10\epsilon}{5}
<\rho<
\min\bigl(\gamma-2\alpha+1-\epsilon,\,1-\gamma-\epsilon\bigr).
\tag{11}
\]

Eliminating `\rho` yields exactly

\[
\boxed{22\alpha-5\gamma<9-15\epsilon,}
\tag{12}
\]

and

\[
\boxed{12\alpha+5\gamma<9-15\epsilon.}
\tag{13}
\]

Dropping the fixed positive `epsilon` margin gives the Route097 polygon (2).

### Equivalent small-factor form

It is more transparent for factor anatomy to write

\[
\eta:=\alpha-\rho,
\]

so `q_2\asymp X^\eta` is the **small factor** and `q_1\asymp X^{\alpha-\eta}` is the large complementary factor.

The source conditions become

\[
\boxed{
\max(3\alpha-\gamma-1+\epsilon,\,\alpha+\gamma-1+\epsilon)
<\eta<\frac{4-7\alpha}{5}-2\epsilon.
}
\tag{14}
\]

In the strict high-high regime `\alpha,\gamma\ge1/2`, the lower bound is nonnegative. The existence of an `\eta` satisfying (14) is exactly (12)–(13).

This is the precise factorability hypothesis hidden by the compact phrase “suitable `q_1q_2` factorization.”

---

## 6. q1/q2 ordering is essential

Maynard's proposition is asymmetric in `q_1,q_2`; the exponent `7` is attached to `Q_1` and `12` to `Q_2`, while the SW-length window also singles out `Q_1`.

At the witness

\[
q_1\text{-exponent}=37/80,
\qquad
q_2\text{-exponent}=1/16=5/80.
\]

The ordered determinant exponent is

\[
7\cdot\frac{37}{80}+12\cdot\frac{5}{80}
=\frac{319}{80}<4.
\]

If the two Maynard factors are naively swapped, one gets

\[
7\cdot\frac{5}{80}+12\cdot\frac{37}{80}
=\frac{479}{80}>4,
\]

so the theorem fails badly.

Therefore the “reflected version” in Route097 means **swap the Goldbach coordinates `a` and `c` and rebuild the theorem orientation**, not “freely swap Maynard's `q_1` and `q_2` labels.”

In the strict high-high range, (9)–(10) also imply

\[
\rho<\frac12-\epsilon,
\]

so the `Q_1<x^{1/2-\epsilon}` step used explicitly in Maynard's proof is automatically satisfied.

---

## 7. Diagonal endpoint and exact witness

Set

\[
\alpha=\gamma=t.
\]

Then (12) and (13) coincide:

\[
17t<9-15\epsilon.
\tag{15}
\]

Equivalently, in small-factor notation,

\[
\boxed{
2t-1+\epsilon<\eta<\frac{4-7t}{5}-2\epsilon.
}
\tag{16}
\]

The interval is nonempty exactly when (15) holds.

Ignoring the arbitrarily small fixed theorem margin gives the open endpoint

\[
\boxed{t<9/17.}
\]

Since Route094's direct Bettin–Chandee complete-shell endpoint is

\[
t<17/33,
\]

the factorable reduced arithmetic subsector has a genuine post-BC interval

\[
\boxed{17/33<t<9/17}
\]

in epsilon-free exponent notation.

### Witness

Take

\[
t=\frac{21}{40},
\qquad
\rho=\frac{37}{80},
\qquad
\eta=\frac1{16},
\qquad
\delta=\frac1{40}.
\]

Then

\[
7\rho+12\eta
=\frac{319}{80}
=4-\frac1{80},
\]

while the SW window is

\[
\rho+2\delta=\frac{41}{80}
<\frac{42}{80}=t
<\frac{43}{80}=1-\rho.
\]

Thus the determinant inequality requires

\[
10\epsilon<1/80,
\]

i.e.

\[
\boxed{\epsilon<1/800,}
\]

and the two SW inequalities have the weaker requirement `\epsilon<1/80`.

Exact rational checking also gives

\[
\frac9{17}-\frac{17}{33}=\frac8{561}>0.
\]

So the witness is genuinely outside the BC diagonal frontier and genuinely inside the Maynard factorable range.

---

## 8. Factor-family aggregation is genuinely inside Maynard

Let `\mathcal F(Q_1,Q_2)` be a set of squarefree target moduli `a` in the dyadic `A` shell which admit at least one factorization

\[
a=q_1q_2,
\qquad q_i\sim Q_i.
\]

Choose **one canonical ordered factorization** for each eligible `a`. Then, writing `\Delta(a)` for one separated centered discrepancy,

\[
\left|
\sum_{a\in\mathcal F(Q_1,Q_2)}\mu(a)\Delta(a)
\right|
\le
\sum_{a\in\mathcal F(Q_1,Q_2)}|\Delta(a)|.
\]

The canonical pairs form a subset of the pairs in Maynard's sum, hence

\[
\sum_{a\in\mathcal F(Q_1,Q_2)}|\Delta(a)|
\le
\sum_{q_1\sim Q_1}\sum_{q_2\sim Q_2}
\sup_{\text{compatible reduced residues}}|\Delta(q_1q_2)|.
\]

The right side is exactly what Proposition `prpstn:Zhang` bounds.

Consequences:

1. there is **no** extra factor `Q_1`, `Q_2`, `X^{\rho/2}`, or number-of-factorizations multiplier to restore;
2. multiple possible factorizations of one modulus are harmless because the target subset may choose one canonical pair, while Maynard sums a larger family;
3. dyadic factor scales cost at most logarithmically when one unions a bounded exponent window.

This is the decisive normalization difference from fixed-factor estimates whose outer factor family lies outside the theorem.

---

## 9. Exact arithmetic-subsector theorem that is justified

A safe promoted statement is the following.

**Literature-dependent partial lemma.** Fix a compact exponent box and fixed additive shares in the `d>1` Route086 interior. Suppose the `a`-orientation satisfies, for one fixed sufficiently small `\epsilon>0`,

\[
22\alpha-5\gamma<9-15\epsilon,
\qquad
12\alpha+5\gamma<9-15\epsilon.
\]

Restrict to squarefree moduli `a\asymp X^\alpha` such that

1. `(a,N_G)=1`;
2. `a` has a canonical ordered factorization `a=q_1q_2` with a dyadic small-factor exponent `\eta` in (14);
3. all smooth box weights are separated with only polylogarithmic loss as above.

Then the **centered progression discrepancy** summed over this factorable modulus subsector is

\[
O_A\!\left(\frac{X}{(\log X)^A}\right)
\]

for every prescribed final `A`, after increasing Maynard's internal log-saving parameter to absorb the original logarithms and decomposition losses.

The reflected statement holds after exchanging the roles of `a` and `c` and imposing `(c,N_G)=1`.

That is the exact positive scope. It is a literature-dependent theorem attachment, not an internally new distribution theorem.

---

## 10. Why this cannot delete a whole Route093 shell

Route093's arbitrary-log shell deletion relies on **complete smooth `a,c` shells**. The two Möbius signs then recombine through the full two-variable Selberg/Mellin cancellation, making the shell zero mode small.

The Maynard restriction breaks that completeness in three independent ways.

### 10.1 Factor anatomy restriction

Only moduli possessing a divisor in the theorem window (14) are controlled. Prime moduli, many rough semiprimes, and inconvenient composite factorizations remain outside the selected family.

### 10.2 Reduced-residue restriction

The argument here requires `(a,N_G)=1` (or `(c,N_G)=1` in the reflected orientation). Nonreduced gcd layers are a different arithmetic anatomy.

### 10.3 Maynard controls discrepancy, not the principal term

Equation (6) is centered. Maynard makes the difference between the progression sum and its `1/phi(a)` principal term small. It does **not** prove that the principal term on the factorable subsector is small.

A partial arithmetic restriction can destroy the complete-shell Möbius cancellation that Route093 uses. Therefore one may not infer

\[
\text{factorable subsector actual sum}=o(X/\log X)
\]

from the discrepancy theorem alone, and still less may one infer that the entire complete shell is negligible.

The remaining factorization complement must either be covered by other theorems and then recombined with the factorable principal terms, or be handled by a separate signed/global argument. Until then, Route094's **complete-shell** frontier remains the Bettin–Chandee one.

---

## 11. Hostile conclusions on the requested checklist

- **Pre-Poisson congruence:** verified. `ab+cd=N_G` gives `cd\equiv N_G (mod a)` and the centered discrepancy (6).
- **Maynard theorem parameters:** verified directly from `prpstn:Zhang`.
- **Corridor `22alpha-5gamma<9`, `12alpha+5gamma<9`:** verified as the epsilon-free projection of the exact inequalities (12)–(13).
- **Reflected corridor:** verified only by reorienting the Goldbach congruence with `c` as modulus; not by swapping Maynard's internal `q_1,q_2` labels.
- **Diagonal endpoint `t<9/17`:** valid as open-limit notation; exact fixed-`epsilon` endpoint is `(9-15epsilon)/17`.
- **Witness `t=21/40`, `rho=37/80`:** verified exactly; binding margin permits `epsilon<1/800`.
- **Coefficient bounds:** valid after normalizing `log d` and `log b` by powers of `log X`; all separated inner coefficients are bounded/divisor-bounded.
- **Siegel–Walfisz:** Maynard explicitly certifies `mu`; bounded smooth/polylog Fourier twists are preserved by standard partial summation.
- **Residue primitivity:** verified on `(a,N_G)=1`; then `cd\equiv N_G (mod a)` forces `(cd,a)=1` and hence `(a,c)=1`.
- **q1/q2 ordering:** essential. The witness works only with the large factor as Maynard's `q_1` and the small factor as `q_2`.
- **Epsilon margins:** exact `-15epsilon` shrinkage verified. The witness has determinant margin `1/80`, so `epsilon<1/800`.
- **Smooth weights/logarithms:** admissible after tensor separation and normalization with only polylogarithmic loss on fixed-share interior boxes.
- **Factor-family aggregation:** genuinely inside Maynard's `L^1` sum; no polynomial restoration factor is missing.
- **Whole-shell deletion:** refuted. The theorem covers only a reduced factorable centered-discrepancy subsector and leaves its principal term plus complementary arithmetic anatomies.

## Final verdict

Route097 is **source-valid as certified partial coverage**. The correct exact statement is an epsilon-trimmed, reduced, ordered-factorable, pre-Poisson centered-discrepancy theorem. Its diagonal factorable corridor genuinely extends beyond the complete-shell Bettin–Chandee endpoint, and the rational point `(21/40,21/40)` with ordered factorization exponents `(37/80,1/16)` is a robust witness.

What is invalid is any promotion of this result to a complete smooth-shell theorem, any deletion of the Route093 shell zero mode on this basis, any silent inclusion of nonreduced layers, or any arbitrary swap of Maynard's `q_1,q_2` roles.

Goldbach remains open.
