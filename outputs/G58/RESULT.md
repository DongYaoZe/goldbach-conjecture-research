# G58 RESULT — balanced-semiprime window, medium-gap extension, and the four-factor boundary

Date: 2026-08-29  
Durable child: `goldbach-g58-260829`  
Logical session: `s_6edd39ec7a00a71b50bd9ce4`

## Executive verdict

The hostile audit gives a mixed verdict.

1. **Route036's balanced-semiprime geometry is correct in zero-slack form**, but its literal source-level statement needs the epsilon margins made explicit. For `p,r=x^{1/4+o(1)}` the only two useful Lichtman MainProp assignments are
   \[
   \boxed{\epsilon<\nu<\frac1{32}-15\epsilon}
   \qquad\text{or}\qquad
   \boxed{\frac14+\epsilon<\nu<\frac9{32}-15\epsilon},
   \]
   for sufficiently small fixed `epsilon` (in particular `epsilon<1/512` makes both intervals nonempty). Taking the union over arbitrarily small fixed epsilon recovers the parent zero-slack windows `(0,1/32)` and `(1/4,9/32)`. The other four balanced slot maps remain empty.

2. **The perfectly balanced `j=3` and `j=4` cells really do miss those strict MainProp windows under every standard original-variable subproduct regrouping.** Their available oriented exponents are respectively `{1/6,1/3}` and `{1/8,1/4,3/8}`; the `j=4` value `1/4` is only a closure endpoint and is killed by `Q1<N/x^epsilon`.

3. **Route037's medium-prime extraction survives the extension to original HB Möbius variables.** On `mu(v) != 0`, selecting a prime `s|v` gives `mu(v)=-mu(v/s)`; fine-cell uniqueness, HB-log splitting, and collapse of the remaining factors produce exactly the arbitrary divisor-bounded long coefficient allowed by the G55/G56 Bettin--Chandee cell. The number and arithmetic nature of the remaining long factors are irrelevant once they are collapsed, apart from a fixed divisor-function/polylog norm.

4. **The local all-gap threshold `r>=5` is algebraically correct at Route037's per-dyadic target `o(x/log^2 x)`.** With `y=exp((log x)^{1/10})`, each gap factor contributes `(log x)^(-9/10)`; after one HB log and the Route006 `log d`, a fixed `r`-factor cell is
   \[
   \ll x(\log x)^{2-9r/10}+x^{1-c+o(1)}.
   \]
   Hence integer `r>=5` works and `r=4` does not.

5. **Two scope corrections are necessary for Route037.** Its universal fixed choice `z=x^{1/100}` is not justified verbatim for arbitrarily small fixed-power factors; this is repaired cellwise by choosing `z_i=x^{\zeta_i}` with `0<\zeta_i<\min(1/100,v_i/4)`. Also, the `r=5` spare margin is only `log^{-1/2}x`, so the displayed fixed-cell estimate cannot simply be multiplied by an unrestricted `O((log x)^{r-1})` count of dyadic HB cells. The removal of the *specific balanced j=3/j=4 witness cells* is unaffected.

6. **Full four-effective-factor coverage is not obtained.** There is an explicit relative-open `j=2` exponent box that survives Type-I/Fundamental, Lichtman's DoubleDivisor, every balanced MainProp subproduct assignment, the adjacent Maynard Type-II/Zhang/Triple mechanisms checked at source, and Route033 except on its medium-prime part. The residual all-gap sector misses the required local logarithmic target.

7. **An extra reflected-prime upper-sieve factor after HB is not a legitimate rescue.** The HB identity already expands that same reflected `Lambda`; attaching a new independent `1/log x` prime-density saving while retaining the HB cell/log accounting double-counts the prime condition. A before-HB sieve/switching argument is a distinct architecture and must be audited separately.

Goldbach remains open.

---

## 1. Exact six-map balanced-semiprime audit

Use Lichtman's source inequalities with `theta=7/32`, `N=x^nu`, `Q_i=x^{u_i}`, and Goldbach-sized residue `|a|=x^{1+o(1)}`:

\[
\begin{aligned}
(A)&\quad u_1<\nu-\epsilon,\\
(B)&\quad 2\nu+u_2+2u_3<1-8\epsilon,\\
(C)&\quad \frac7{32}+\nu+u_1+5u_2+2u_3<2-15\epsilon,\\
(D)&\quad \frac7{16}(\nu+u_3-u_2)+\nu+u_1+5u_2+2u_3<2-15\epsilon.
\end{aligned}
\]

For two balanced prime modulus factors, each exponent `1/4`, all six distinct support patterns are:

| assignment | source lower bound | limiting source upper bound | verdict |
|---|---:|---:|---|
| `Q1,Q2` | `nu>1/4+epsilon` | `nu<9/32-15epsilon` (C) | nonempty for small epsilon |
| `Q1,Q3` | `nu>1/4+epsilon` | `nu<1/4-4epsilon` (B) | empty |
| `Q2,Q3` | `nu>epsilon` | `nu<1/32-15epsilon` (C) | nonempty for small epsilon |
| bundled `Q1` | `nu>1/2+epsilon` | `nu<1/2-4epsilon` (B) | empty |
| bundled `Q2` | `nu>epsilon` | C already impossible | empty |
| bundled `Q3` | `nu>epsilon` | `nu<-4epsilon` (B) | empty |

For completeness, the D upper bounds in the two surviving patterns are respectively
\[
\nu<\frac{39}{92}-\frac{240}{23}\epsilon,
\qquad
\nu<\frac4{23}-\frac{240}{23}\epsilon,
\]
so D is not the active constraint. Exact rational recomputation is preserved in `balanced_nu_epsilon_audit.txt`.

Thus the parent windows are correct **as zero-slack open windows**, not as the literal fixed-epsilon theorem statement.

---

## 2. Balanced HB witnesses and regrouping

### `j=3`

The perfectly balanced cell has six original positive-length variables, each `x^{1/6+o(1)}`. Any subproduct, after swapping with its complement so that its exponent is below `1/2`, has exponent
\[
\frac16\quad\text{or}\quad\frac13.
\]
Neither enters `(0,1/32)` nor `(1/4,9/32)`.

### `j=4`

The eight equal factors give oriented exponents
\[
\frac18,\quad\frac14,\quad\frac38.
\]
The value `1/4` is only the closure endpoint of the high window. The actual source inequality A requires `nu>1/4+epsilon`; therefore it does not survive fixed epsilon. A near-balanced `o(1)` perturbation cannot supply a fixed positive epsilon margin.

These conclusions were obtained after **granting every subproduct as analytically legal**, so coefficient/Siegel--Walfisz restrictions cannot create a missing escape.

---

## 3. Why medium-prime extraction still works for Möbius HB variables

Let a chosen original factor have a medium prime in the active fine cell and write it in the Fouvry--Radziwill form `v=bsc`, where `s` is the uniquely selected prime in that cell after deleting the same-cell collision locus.

If the factor carries Möbius weight, then nonzero terms have squarefree `v`; hence `(s,v/s)=1` and
\[
\mu(v)=\mu(s)\mu(v/s)=-\mu(v/s).
\]
So the short coefficient is still just a signed prime indicator, while the remaining Möbius factor moves into the long coefficient.

If the chosen factor carries the sole HB logarithm,
\[
\log(bsc)=\log s+\log(bc),
\]
which is a sum of two separated terms. If another factor was selected, the HB logarithm remains entirely on the long side.

After collapsing all unselected variables and the `bc` remainder into `m`, the number of representations of a fixed `m` is bounded by `tau_{O(r)}(m)` for fixed `r`; the Möbius signs are bounded by 1 and at most one extra HB logarithm is present. Thus, after the standard normalization, the long coefficient is exactly of the arbitrary divisor-bounded type in the G55/G56 repaired BC cell
\[
D=\sum_m\alpha_m\sum_s\beta_s\sum_q\lambda_q K_q(ms).
\]
Bettin--Chandee's primary theorem is formulated for arbitrary coefficient sequences through their `L^2` norms. G56's specialization also audited the centered zero frequency, equal-short-prime diagonal, shared-modulus-prime locus, `ms=a` equality, and arbitrary semiprime modulus weights. No additional favorable structure of `alpha_m` is used.

At root-adjacent `Q=x^{1/2+o(1)}`, taking every selected short prime `S<=x^{1/100}` stays strictly inside G56's BC region (`nu=1/100<1/72` with fixed margin). Hence the selected-variable type `1`, `log`, or `mu` does not change the short-prime theorem interface.

---

## 4. All-gap sieve and the exact `r>=5` threshold

Consider one fixed HB dyadic cell
\[
V_i=x^{v_i+o(1)},\qquad v_i>0,\qquad \sum_{i=1}^r v_i=1.
\]
Set
\[
y=\exp((\log x)^{1/10}).
\]
For the literal balanced `j=3,j=4` cells, Route037's `z=x^{1/100}` is safely below every factor scale. For a general fixed-power cell with a very small `v_i`, however, one should instead take
\[
z_i=x^{\zeta_i},\qquad 0<\zeta_i<\min\!\left(\frac1{100},\frac{v_i}{4}\right).
\]
Then the one-dimensional upper sieve gives
\[
\#\{v\sim V_i:\ p\nmid v\text{ for all }y\le p\le z_i\}
\ll V_i\frac{\log y}{\log z_i}+V_i x^{-c_i}
\ll V_i(\log x)^{-9/10}+V_i x^{-c_i}.
\]
The fine-cell repeated-prime error is also power-saving because `2zeta_i<v_i`.

The multiplication over coordinates is legitimate without any independence assumption: after taking absolute values, discard the joint product, coprimality, ordering and squarefreeness constraints. What remains is a Cartesian product of one-variable exceptional sets. Therefore
\[
E_r\ll x(\log x)^{-9r/10}+x^{1-c+o(1)}.
\]

The HB identity contributes at most one explicit `log x`; the Route006 semiprime coefficient `log d` contributes one more. Thus
\[
E_r^{\rm weighted}
\ll x(\log x)^{2-9r/10}+x^{1-c+o(1)}.
\]
To beat the Route037 local target `x/log^2x`, one needs
\[
\frac{9r}{10}-2>2,
\]
so the first integer is
\[
\boxed{r=5}.
\]
For `r=5` the margin is only `log^{-1/2}x`; for `r=4` one gets
\[
\boxed{E_4^{\rm weighted}\ll x/\log^{8/5}x},
\]
which misses `x/log^2x` by `log^{2/5}x`.

### Scope warning

This is a **fixed-cell** result. It does not by itself allow an additional crude `O((log x)^{r-1})` sum over every possible dyadic scale cell; the `r=5` half-log reserve is too small. Route037 is safe for the specific balanced witness cells it was designed to remove, but a global `r>=5` all-HB-cells theorem requires an aggregation argument or extra saving.

---

## 5. The exact four-factor `j=2` boundary

Let
\[
a=\log_x m_1,\quad b=\log_x m_2,\quad c=\log_x n_1,\quad d=\log_x n_2,
\]
so
\[
0<a,b\le\frac15,\qquad c,d>0,\qquad a+b+c+d=1.
\]
The `n_i` are the two explicit unweighted rough variables (one may carry `log n_1`); the `m_i` carry Möbius weights.

### 5.1 Direct Type-I / Fundamental

Lichtman's Fundamental lemma can sum an individual rough unweighted variable only when its length exceeds `q x^epsilon`. At balanced root modulus this asks for
\[
c>\frac12+\epsilon\quad\text{or}\quad d>\frac12+\epsilon.
\]
A product of several original factors is no longer the unweighted single variable in that lemma.

### 5.2 DoubleDivisor

Using the only two naturally admissible distinguished variables `n_1,n_2`, the residual exponent is `a+b`. Lichtman's source condition
\[
Q\le (x/M)^{2/3-3\epsilon}
\]
with `Q=x^{1/2}` becomes
\[
\boxed{
a+b\le \frac{1-18\epsilon}{4-18\epsilon}
=\frac14-\frac{27}{8}\epsilon+O(\epsilon^2).
}
\]
The two distinguished slots are unweighted rough variables (one may carry a log). Grouping Möbius/divisor-convolution variables into those slots is not a direct use of the proposition.

### 5.3 Balanced MainProp

Grant, adversarially, **every** original-variable subproduct as a legal `N` coefficient and orient it by its complement to exponent at most `1/2`. It is covered only if its exponent lies in one of the two strict windows in section 1. This generous geometry test is enough to construct a surviving region below.

### 5.4 Adjacent Maynard mechanisms

The primary `Uniform.tex` source was checked rather than inferred from labels.

- Maynard's two-factor Type-II `prpstn:MainProp` requires the smaller modulus role `R<=x^{1/10-o(1)}`; separated balanced factors `x^{1/4},x^{1/4}` fail. Bundling the whole semiprime into `Q` leaves `R=1`, violating the theorem's lower `R` scale, while bundling it into `R` violates the upper bound.
- `prpstn:SecondProp` likewise requires a genuine small third modulus slot. Checking the literal semiprime assignments: putting a prime into `Q3` violates its `x^{1/10-o(1)}` upper scale, putting a prime into `Q2` with `Q3=1` violates the lower relation, and bundling both primes into any one slot also fails a source size inequality.
- `prpstn:Zhang` requires `Q_1^7Q_2^{12}<x^{4-o(1)}`. At the separated balanced assignment `Q_1=Q_2=x^{1/4}` the exponent is `19/4>4`. Bundling the full modulus into `Q2` is worse; bundling it into `Q1` makes the required interval `x^epsilon Q1<N<x^{1-epsilon}/Q1` empty at `Q1=x^{1/2}`.
- `prpstn:Triple` requires three smooth/unweighted variables and an arbitrary residual satisfying, at a separated balanced two-factor modulus,
  \[
  M<x^{1/8-o(1)}.
  \]
  A `j=2` term has only two unweighted `n_i`; the two `m_i` have Möbius weights. In the explicit box below even a single `m_i` has exponent above `.17`, so the size condition also rules out every placement of an arbitrary residual.

Thus these neighboring theorems do not close the boundary.

### 5.5 Explicit open box surviving every checked mechanism

Consider the relative-open set in the hyperplane `a+b+c+d=1`
\[
\boxed{
0.17<a,b<0.19,\qquad 0.31<c,d<0.33.
}
\]
It contains `(0.18,0.18,0.32,0.32)` and is entirely legal since `a,b<1/5`.

After complement orientation, every nontrivial original-variable subproduct exponent lies in
\[
(0.17,0.19),\quad (0.31,0.33),\quad (0.34,0.38),\quad (0.48,0.50].
\]
Every one of these intervals has a fixed positive gap from
\[
(0,1/32)\cup(1/4,9/32).
\]
Therefore even the **closure** balanced MainProp geometry fails; source epsilon only worsens it.

Moreover:

- Type-I fails (`c,d<.33<.5`).
- DoubleDivisor fails with fixed margin (`a+b>.34` versus zero-slack ceiling `.25`).
- Maynard MainProp/SecondProp/Zhang fail on modulus geometry and Triple fails structurally and in residual size.
- If any of the four variables contains a medium prime, Route033/G56 removes that sector.
- If all four are gap-sifted, the best bound supplied by Route037's independent product argument is only `O(x/log^{8/5}x)` after the two logs.

Hence this is a genuine **open fixed-`j=2` theorem-interface box** for the sourced architecture. It is not a proof obstruction to Goldbach itself; it only shows that the current collection of separate-cell black boxes is incomplete.

---

## 6. Why a reflected-prime upper sieve cannot be counted again after HB

The reflected prime weight is the same `Lambda` that the Heath--Brown identity expands. Once one has replaced it by HB convolutions and is paying the single HB logarithm, there is no independent fifth “prime factor” whose sieve density may be multiplied into the four-factor gap estimate.

Appending a factor `1/log x` because “the reflected integer is prime” while simultaneously estimating the separately localized HB terms uses the same prime support twice. On composite reflected inputs the complete HB identity cancels across its layers; those cancellations are exactly what is destroyed when one triangles the cells separately.

A valid **before-HB** upper-sieve/switching argument is a different proof architecture: retain the prime support, derive its one-sided constants and signs directly, and do not also charge the HB decomposition as an independent source of saving. Such an argument may be worth pursuing, but it is not an extra factor available inside Route037.

---

## 7. Sharp next analytic target

For the parent parameters, the surviving all-gap `r=4` cell needs an additional
\[
\boxed{o((\log x)^{-2/5})}
\]
factor beyond the present absolute-value bound to reach `o(x/log^2x)`.

That numerical `2/5` is not intrinsic. If one takes `y=exp((log x)^eta)` with any fixed `eta>0` and redoes the cell proof, four independent gap sieves give `x log^{-2+4eta}` after the two explicit logs. Thus by letting `eta` be small the fixed log-power deficit can be made arbitrarily small, but **pure independent one-dimensional sieving still approaches the `x/log^2` endpoint from the wrong side and supplies no little-o at `r=4`**. A polylogarithmic lower cutoff could reduce the visible deficit to polylog-log factors if the short-prime estimates are rebalanced, but some extra structural gain remains necessary.

Plausible new inputs include a weighted DoubleDivisor/triple-divisor theorem that admits Möbius-convolution distinguished variables, a four-factor dispersion estimate exploiting the two Möbius signs, or a coupled estimate before dyadic/cross-`j` triangle inequalities.

Cross-`j` cancellation is **not the only logical route**. It is structurally natural because the full HB identity cancels composite reflected inputs, but the already audited Route023 exact cancellation concerns a special `m_i=1` sector and does not close the positive-length box above.

---

## 8. Classification

| Claim | G58 verdict |
|---|---|
| Route036 zero-slack balanced windows `(0,1/32)` and `(1/4,9/32)` | **verified** |
| literal source windows have no epsilon shifts | **refuted**; use `epsilon<nu<1/32-15epsilon` and `1/4+epsilon<nu<9/32-15epsilon` |
| other four balanced semiprime slot maps help | **refuted** |
| balanced `j=3` standard subproducts hit a strict balanced window | **refuted** |
| balanced `j=4` exponent `1/4` survives source epsilon | **refuted** |
| extracting a medium prime from an HB Möbius variable destroys separability | **refuted** |
| G55/G56 BC cell cares how many fixed long HB factors were collapsed | **no**, beyond divisor/polylog norms |
| fixed-cell all-gap formula `x log^{2-9r/10}` | **verified** (with cutoff scope below) |
| `r>=5` is the first integer beating `x/log^2` locally | **verified** |
| one universal `z=x^.01` works verbatim for every fixed positive exponent | **refuted as stated**; factor-adapted `z_i` repairs fixed-power cells |
| the local `r=5` half-log margin automatically sums all HB dyadic cells | **not proved / generally insufficient by crude triangle inequality** |
| Route037 removes the specific perfectly balanced `j=3,j=4` witness cells | **verified** |
| sourced mechanisms cover every `r=4` `j=2` exponent cell | **refuted**; explicit open box above survives |
| Maynard Zhang/Triple supplies a hidden balanced-semiprime escape for that box | **refuted by primary hypotheses** |
| reflected-prime upper-sieve density can be multiplied after HB as an extra factor | **refuted / double counting** |
| cross-`j` cancellation is the only possible next mechanism | **false**; one visible route among several, and Route023 does not cover this box |
| Goldbach conjecture | **open** |

---

## 9. Reproducibility and provenance

Task-local audit artifacts:

- `TRACE.md`
- `balanced_nu_epsilon_audit.txt`
- `balanced_nu_epsilon_audit.py`
- `medium_gap_audit.txt`
- `j2_open_box_audit.txt`
- `j2_open_box_audit.py`
- `_lichtman_src.txt`
- `_maynard_uniform.txt`

Primary-source hashes used in the audit:

- Lichtman source tar: `A9DDB5EB9B402AA9B934DFDF5CF8F347BEA64DBD2C82B6DD58299AC144A8425F`.
- Maynard source tar: `C7AD67993081A9901AE8C7A6C2D6641AFAB3B3E645BB1DBF2CDFCB73F0550AF0`.
- Bettin--Chandee primary extract: `6DF1439B3E777A73D62134B432490B55BB6210CDFECC280FD6C07D09803C039E`.
- Fouvry--Radziwill primary extract: `D5B1AC7F5D6BBDFFB304CA1A50BCC61BAE38465DF6D833FA223F3985B4F0E38D`.

No Lean/lake compilation was used. No push was performed.
