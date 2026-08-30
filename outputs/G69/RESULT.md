# G69 RESULT — Route050 binary Möbius-kernel attack

Date: 2026-08-29  
Status: **negative closure / positive obstruction sharpening**.

## Verdict

I do **not** find a presently published bilinear, dispersion, additive-divisor, Kloosterman, or Möbius-correlation theorem that closes a nontrivial relative-open subset of the **remaining Route050 root-endpoint cell while preserving the exact kernel**.

The important refinement is that the obstruction is **not primarily the prime-side exponent box**. Assing--Blomer--Li's large-residue Type-II proposition comes remarkably close: after uncompressing `c_U(A)` it accepts one of the `.17--.19` Heath--Brown Möbius slots as its short factor and allows a Goldbach-sized fixed residue. What it does not accept is the exact Route050 combination of

1. the natural Route006 centering,
2. the complement Möbius sign, and
3. a modulus variable that remains smooth/ordinary enough for the ABL/Deshouillers--Iwaniec dispersion argument.

Divisor switching trades these features rather than keeping all three. Cauchy makes the diagonal harmless but leaves an off-diagonal/main energy exactly at the missing-log endpoint. The new 2026 Blomer--Pascadi Kloosterman estimate improves a downstream exponential-sum input but does not bridge this structural gap.

Thus G69 does **not** prove Goldbach. It identifies a narrower new theorem: a Möbius-modulus binary dispersion estimate for the exact `mu*mu x Omega=4` source family at the complementary square-root divisor scale.

---

## 1. Exact surviving object

Let `N` be the even Goldbach target. Route006 has the exact centered triangular kernel

\[
\mathcal K_{N,\alpha}(m)
=
\mu(m)
\sum_{\substack{k<m/\alpha\\(k,N)=1}}
\mu(k)\log\frac{k}{m}
\left(1_{k\mid m}-\frac1{\varphi(k)}\right),
\qquad
\alpha=\frac{\sqrt N}{(\log N)^L}.
\tag{1}
\]

After the order-5 Heath--Brown identity on the **prime-side** variable, fix two ordered nonunit Möbius slots `a_1,a_2`, put

\[
A=a_1a_2,
\]

and let `R` be the remaining prime-side product. Route038/G60's cross-`j` finite difference, performed before illegal labeled-positive-slot localization, kills `\Omega(R)\le3`. On squarefree `\Omega(R)=4`, the first survivor is exactly

\[
60\,\mu(a_1)\mu(a_2)\log R.
\tag{2}
\]

Hence the exact squarefree `Omega=4` endpoint is

\[
\boxed{
\mathcal E_{2,4}(N)
=60\sum_{a_1,a_2}\mu(a_1)\mu(a_2)
\sum_{\Omega(R)=4}\beta_4(R)(\log R)
\mathcal K_{N,\alpha}(N-a_1a_2R),
}
\tag{3}
\]

with all inherited total-`R` windows, roughness, coprimality, and triangular conditions retained. Equivalently

\[
c_U(A)=\sum_{\substack{a_1a_2=A\\1<a_i\le U}}
\mu(a_1)\mu(a_2)
\tag{4}
\]

compresses the two slots into a truncated `mu*mu`, but for the analytic audit it is safer to keep the slots separate.

### Physical switch

For the physical part of (1), if `m=kh` is squarefree then

\[
\mu(m)\mu(k)=\mu(h),\qquad
\log(k/m)=-\log h.
\]

Thus the physical kernel is

\[
-\sum_{\substack{h\mid m\\h>\alpha\\(m/h,N)=1}}
\mu(h)\log h,
\tag{5}
\]

and the fixed-target equation is

\[
\boxed{a_1a_2R+kh=N.}
\tag{6}
\]

The original outer `mu(k)` has disappeared; the complement-side high divisor `h` carries the surviving Möbius sign.

This is **not** G54's Chen/Wu pair. The values `a_1,a_2` divide the prime-side HB argument; the Wu variables divide the complement `N-n`. Conflating them is invalid.

---

## 2. The logarithmic budget

G60's source-roughness audit gives, in the surviving all-gap four-effective-block sector, an unsigned support benchmark before explicit logs

\[
T\ll \frac{N}{(\log N)^4}.
\tag{7}
\]

At the complementary root transition, `\log R\asymp\log N` and `\log h\asymp\log N`, so the physical term has the absolute scale

\[
(\log N)^2T
\ll \frac{N}{(\log N)^2}.
\tag{8}
\]

This is exactly the endpoint, not a closure. The required improvement is a strict `o(T)` in the unlogged signed incidence of (6), or an equivalent strict saving after dispersion.

The Route006 mean approximation

\[
J_N(m)
:=\sum_{\substack{k<m/\alpha\\(k,N)=1}}
\frac{\mu(k)}{\varphi(k)}\log\frac{k}{m}
=-\mathfrak S(N)+O_A((\log N)^{-A})
\tag{9}
\]

shows that the local log-critical object is the physical high-divisor term: its mean companion has `log R` but no second `log h`. This observation is only used to identify the bottleneck; all global cell/window bookkeeping must still be retained.

---

## 3. Cauchy: diagonal harmless, off-diagonal critical

Take a root high-divisor shell

\[
h\sim H,\qquad H=N^{1/2+o(1)},
\]

and define the unlogged prime-side incidence

\[
F_H(h)
=
\sum_{\substack{a_1,a_2,R\\
 h\mid N-a_1a_2R\\
 k=(N-a_1a_2R)/h\ \text{admissible}}}
\mu(a_1)\mu(a_2)\beta_4(R)W(a_1,a_2,R,h),
\tag{10}
\]

where `W` contains only the inherited source-legal conditions. The physical contribution is, up to the slowly varying `log R`,

\[
\sum_{h\sim H}\mu(h)\log h\,F_H(h).
\tag{11}
\]

If `T_H` is the unsigned mass in the shell, Cauchy gives for an error part `E_H`

\[
\left|\sum_{h\sim H}\mu(h)E_H(h)\right|
\le H^{1/2}\left(\sum_{h\sim H}|E_H(h)|^2\right)^{1/2}.
\]

Therefore a sufficient variance gain is

\[
\boxed{
\sum_{h\sim H}|E_H(h)|^2=o(T_H^2/H).
}
\tag{12}
\]

At the benchmark `T\asymp N/\log^4N`, `H\asymp N^{1/2}`, the right scale is

\[
\frac{T^2}{H}\asymp \frac{N^{3/2}}{\log^8N}.
\tag{13}
\]

The literal diagonal count is only `O(T)=O(N/\log^4N)`, hence

\[
\frac{T}{T^2/H}
\asymp N^{-1/2}\log^4N\to0.
\tag{14}
\]

So the root-shell diagonal has a **power margin**. The obstruction is the natural off-diagonal/main energy `T^2/H`; after the outer `\sqrt H` it gives back the endpoint. This conclusion persists under Cauchy in the other natural variables:

- Cauchy in `a_1` or `a_2` deletes one of the two prime-side Möbius signs before completion;
- Cauchy in compressed `A` additionally creates truncated-divisor multiplicity energy;
- Cauchy in `R` preserves the signs but duplicates the exact four-almost-prime residual and creates a new multiplicative-energy problem;
- Cauchy in `k` after the physical switch produces a two-point/dilated correlation of the high-divisor Möbius signs.

In each case the simple diagonal is not the missing logarithm. A strict off-diagonal cancellation theorem is required.

---

## 4. Strongest near-hit: ABL Type II

Assing--Blomer--Li, *Uniform Titchmarsh divisor problems*, arXiv `2005.13915`, Proposition `TypeII`, allows arbitrary divisor-bounded coefficients `alpha_m,beta_n`, `x=MN`, with

\[
x^\eta\le N_{\rm short}\le x^{1/4+\eta},
\qquad
Q\le x^{1/2+\delta},
\tag{15}
\]

small auxiliary `c,R,|a_2|`, but crucially

\[
|a_1|\le x^{1+\delta}.
\tag{16}
\]

It controls a centered Type-II sum of the form

\[
\sum_{q\sim Q}\sum_{m,n}\alpha_m\beta_n
u_R(mn\overline{a_1}a_2;q).
\tag{17}
\]

This corrects an easy but important false lead: **the large Goldbach residue itself is not the blocker**. One may take the fixed residue numerator to be of size `N`, and one of the HB Möbius slots of length `N^{.17--.19}` lies comfortably below the `x^{1/4+eta}` short-factor ceiling.

The exact kernel nevertheless does not fit:

### Original `k`-modulus form

The progression `a_1a_2R\equiv N (mod k)` has the correct Route006 natural center, but its exact coefficient also contains

- the modulus weight `mu(k)`;
- the reflected value `mu(N-a_1a_2R)`;
- the moving logarithmic/triangular boundary.

ABL's proposition does not state an arbitrary Möbius weight on the modulus average, and the reflected factor is not a separable Type-II coefficient.

### Switched `h`-modulus form

The physical switch collapses

\[
\mu(N-a_1a_2R)\mu(k)=\mu(h),
\]

so the product congruence becomes clean. But the Möbius sign now sits on the modulus `h`, while the exact Route006 centering was attached to the original `k` progression. Re-centering in `h` creates a new principal term that itself requires Möbius cancellation.

Hence the exact obstruction is the **centering/sign tradeoff**, not a simple exponent mismatch.

---

## 5. Other theorem interfaces

| Technology | What matches | Fatal mismatch for exact G69 |
|---|---|---|
| Drappeau Type-II dispersion | arbitrary divisor-bounded binary convolution near square-root moduli | original theorem has restricted residue parameters; ABL repairs the large residue but not the Möbius-modulus/centering issue |
| ABL Type II | large fixed residue, root moduli, short `.17--.19` HB slot, arbitrary factor coefficients | no exact `mu(modulus)` + reflected/high-divisor centered kernel interface |
| Deshouillers--Iwaniec / ABL Kloosterman machinery | strong completed Kloosterman forms | variables to be completed/smoothed are exactly where the complement Möbius sign lands after switching |
| Bettin--Chandee | arbitrary coefficient norms in trilinear Kloosterman fractions | begins after an inverse-fraction phase has been manufactured; it does not manufacture that phase while preserving the critical Möbius-modulus sign |
| Maynard `prpstn:Triple` | strong factorable-modulus Type III with one arbitrary coefficient | needs three smooth integer variables; reopening `Omega(R)=4` yields prime indicators, and `h` has no guaranteed required modulus factorization |
| Blomer--Pascadi 2026 | new fixed-modulus bilinear Kloosterman saving, `c^{-1/32}` at length `sqrt(c)` | downstream estimate only; literal Route050 completion is structurally and scale-wise unbalanced, with no verified sign-preserving reduction into the theorem |
| Classical additive divisor / Motohashi / DI | same rough Diophantine skeleton “product + product = fixed” | spectral transforms rely on divisor/automorphic coefficients, not truncated `mu*mu`, exact `Omega=4`, and `mu(h)log h` |
| Banks--Shparlinski 2026 | multiple Möbius variables with strong logarithmic cancellation in a ternary additive setup | their binary degeneration is explicitly out of reach; `AR+kh=N` is binary product-versus-product after collapse |
| modern two-point Möbius/Liouville results | genuine multiplicative-function cancellation | available strongest uniform results are logarithmically weighted/small-shift or, for fixed reflection, far weaker than `o(N)` |

### 5.1 Reopening `Omega(R)=4` does not give Maynard Triple for free

After the cross-`j` cancellation it is legal to reopen squarefree `R` into four prime factors. However Maynard's Triple proposition requires three **smooth interval weights** `psi_i`, one arbitrary short coefficient, and a suitable factorable modulus. Prime indicators are not those smooth weights. Another HB/Buchstab decomposition would have to be carried through with all G60-safe total-`R` conditions; no complete reduction was found.

### 5.2 Blomer--Pascadi 2026 does not repair the upstream obstruction

Blomer--Pascadi, *Bilinear forms with Kloosterman sums via quadratic characters*, arXiv `2607.24311`, proves a `c^{-1/32}` saving in the critical fixed-modulus square-root-length regime. But Route050 first has to produce that Kloosterman form. The natural root-shell residual scales `N^{.31--.33}` against `h\sim N^{.5}` correspond roughly to powers `h^{.62--.66}`, with dual lengths around `h^{.34--.38}`, not the symmetric square-root configuration. More importantly, the exact Möbius sign is on a variable needed in the manufacture/completion step. No nontrivial relative-open subset of the remaining exact cell was verified to enter this theorem.

---

## 6. Divisor switching and pre-absolute-value averaging

### Divisor switching

The exact switch `k\leftrightarrow h=(N-a_1a_2R)/k` is useful but not magical:

- it turns the product of reflected and outer Möbius signs into `mu(h)`;
- it simultaneously loses the original `k`-center.

Switching back returns Route006. Route018's unique-shell construction, valid through the square-root endpoint, proves that there need not be a second same-complement divisor in the dyadic shell to cancel a contribution. Any success must therefore average across different reflected products `N-a_1a_2R`.

### Average `A` before absolute values

For fixed `R`, this becomes a truncated `mu*mu` coefficient correlated with the reflected high-divisor kernel at `N-RA`. Fourier cancellation of a single Möbius sum is not enough: the complementary Fourier norm pays back the endpoint unless one proves a new correlation estimate.

### Average `R` before absolute values

For fixed `A`, the physical form is distribution of the exact `Omega=4` residual in

\[
R\equiv N\overline A\pmod h
\]

with `mu(h)` on the modulus. This is precisely the ABL near-hit but with the critical modulus sign retained.

No ordering of `A`, `R`, `a_i`, `h`, or `k` checked here turns the exact object into a currently sourced theorem without losing the sign responsible for the hoped-for logarithm.

---

## 7. Current Möbius-correlation check

Banks--Shparlinski, *Multiple sums with the Möbius function*, QJM 77 (2026), 109--127, DOI `10.1093/qmath/haaf049`, explicitly states that the binary versions of its multiple-Möbius results remain out of reach. This is structurally consistent with Route050: the extra long additive variable that powers their ternary argument disappears after either `AR` or `kh` is collapsed.

Mangerel's 2024 fixed-reflection Liouville result proves only the strict inequality

\[
\left|\sum_{n<N}\lambda(n)\lambda(N-n)\right|<N-1
\quad(N\ge11),
\]

and explicitly notes that the expected `o(N)` fixed-reflection estimate remains inaccessible to current small-shift methods. A strict improvement over the trivial constant is far too weak for Route050.

Guo, arXiv `2608.23500` (August 2026), proves quantitative **logarithmically weighted** Liouville two-point correlation uniformly for polylogarithmically growing shifts and explicitly does not prove ordinary Cesàro two-point Chowla. It therefore does not supply the unweighted, target-sized reflection estimate G69 needs.

---

## 8. Weakest clean sufficient new input isolated here

I do not claim formal logical minimality. The following is the narrowest clean theorem-interface found by this audit that attacks the actual remaining obstruction.

For every critical G60-safe cell and root shell `h\sim H`, define `F_H(h)` by (10), with all exact Route006 triangular/coprimality conditions and with the two HB Möbius signs **retained**. Let `T_H` be the unsigned incidence mass. It would suffice to construct an explicit main term `M_H(h)` such that

\[
F_H(h)=M_H(h)+E_H(h)
\]

and uniformly

\[
\boxed{
\sum_{h\sim H}|E_H(h)|^2=o(T_H^2/H)
}
\tag{18}
\]

plus

\[
\boxed{
\sum_{h\sim H}\mu(h)\log h\,M_H(h)
=o((\log H)T_H).
}
\tag{19}
\]

Then

\[
\sum_{h\sim H}\mu(h)\log h\,F_H(h)
=o((\log H)T_H)
\]

by Cauchy, and restoring the outer `log R` gives the required

\[
o\!\left(\frac{N}{\log^2N}\right)
\]

for the physical critical cell.

This is a **binary Möbius-kernel dispersion theorem with a Möbius-modulus derivative**. It is substantially narrower than arbitrary-coefficient distribution: only the exact truncated `mu*mu x Omega=4` source family and the Route006 root shells are required. But it is stronger than current ABL-style Type II in exactly the missing direction.

A direct equivalent target, less useful for mechanism design, is

\[
\boxed{
\sum_{\substack{a_1a_2R+kh=N\\\text{all inherited G60/Route006 conditions}}}
\mu(a_1)\mu(a_2)\beta_4(R)\mu(h)
(\log R)(\log h)W
=o\!\left(\frac{N}{\log^2N}\right).
}
\tag{20}
\]

---

## 9. Claim classification

- Exact Route050 `Omega=4` survivor and sign ledger: **verified / inherited from audited Routes038/050 and G60**.
- `a_1,a_2` identified with G54 Chen/Wu complement variables: **refuted**.
- Unsigned rough endpoint `O(N/log^2N)`: **verified scaling statement**.
- Cauchy diagonal causes the failure: **refuted**; it is power-smaller than the natural variance threshold at the root shell.
- ABL fails because the Goldbach residue is too large: **refuted**; ABL explicitly allows the relevant large residue.
- ABL directly estimates the exact Route050 kernel: **false / theorem-interface mismatch**.
- Bettin--Chandee directly closes the endpoint: **not found**.
- Maynard Triple directly applies after reopening `Omega(R)=4`: **refuted by its smooth-variable/factorable-modulus hypotheses**.
- Blomer--Pascadi 2026 directly closes a verified relative-open part of the remaining exact cell: **not found**.
- Divisor switching alone supplies the missing cancellation: **refuted**.
- Current binary Möbius/Liouville correlation theorems supply the required little-`o`: **no**.
- Published theorem closing a nontrivial relative-open subset of the remaining G69 root endpoint with all exact signs/cutoffs retained: **none verified**.
- New input (18)--(19) would suffice: **proved as a conditional Cauchy reduction**.
- Goldbach conjecture: **open**.

## Bottom line

G69 narrows the problem materially. The prime-side `.17--.19` exponents and the large Goldbach residue already sit close to a published ABL Type-II regime. The surviving barrier is a **signed binary dispersion problem on the complement modulus**: after the exact divisor switch, the sign is `mu(h)log h`; before the switch, the natural center is on `k` but the reflected Möbius factor is nonseparable. Current transformations trade one difficulty for the other.

The next useful route should therefore target (18)--(19) directly—preferably by a pre-Cauchy spectral/dispersion identity that leaves `mu(h)` in the off-diagonal main term—rather than seeking another generic improvement to an already-available Kloosterman bound.
