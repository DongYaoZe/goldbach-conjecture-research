# G775 RESULT — unrestricted squarefree Ω(r)=7 inherits the Vaughan–Irving deletion below 4/7

Date: 2026-09-01
Durable child: `goldbach-g775-260901`
Logical session: `s_f8a0e0bf3914acd6815b767a`

## Verdict

\[
\boxed{\textbf{PRESCRIBED-WINDOW RESTRICTION REMOVED for squarefree }\Omega(r)=7.}
\]

Assume the frozen/hash-validated G721 Vaughan–Irving mechanism and its hostile-certified U1 equality geometry. Fix a compact

\[
K\Subset\left(\frac9{16},\frac47\right).
\]

In the same fixed-target U1 equality packet, replace G721's seven prescribed positive-power residual-prime windows by the full residual family

\[
\mu^2(r)=1,\qquad \Omega(r)=7,\qquad r\asymp R.
\]

Then there exist constants `c_K>0` and `C_K` such that the complete deterministic squarefree seven-prime residual component satisfies

\[
\boxed{
|\mathcal U^{\rm eq}_{\Omega(r)=7,K}(N)|
\ll
N^{1-c_K}(\log N)^{C_K}
=o(N/\log N).
}
\tag{775.1}
\]

The maximal uniform beta-range furnished by this literal Vaughan–Irving architecture inside the inherited strict U1 equality strip is therefore

\[
\boxed{
\frac9{16}<\beta<\frac47.
}
\tag{775.2}
\]

The endpoint `beta=4/7` is not included, and every fixed `beta>4/7` remains blocked by the same giant-prime Vaughan Type-I exponent as in G721.

The new ingredient is not a stronger Kloosterman theorem. It is an exact canonical one-count compression of every squarefree seven-prime residual into a bounded coefficient on the aggregate variable `r`, plus a dyadic ordered-prime scale partition with only

\[
O((\log N)^6)
\]

admissible cells. Irving's primary Type-I/II estimates depend on the aggregate reciprocal length `r\asymp R`, not on the seven internal prime scales. Thus the per-cell fixed-power margin is uniform even when one or more residual primes are only `N^{o(1)}`. The new `log^6 N` entropy is swallowed by the fixed power saving.

A tempting but invalid shortcut would be to call every dyadic factor cell a G721 prescribed positive-power window. G775 does **not** do that: cells containing subpower primes are outside that literal hypothesis. Instead G775 reruns the G721 source-level Irving attachment after compressing the cell selector into the `r`-coefficient. This is the reason the extension is uniform.

\[
\boxed{\textbf{Goldbach remains OPEN.}}
\]

---

## 1. Inherited equality geometry

Work at one fixed adversarial even target `N`. Put

\[
L=\log N,
\qquad
Q_0=N^{1/2},
\qquad
P=N^\beta,
\]

\[
H=P/Q_0=N^{\beta-1/2},
\qquad
R=H^2=N^\lambda,
\qquad
\lambda=2\beta-1,
\]

\[
G=Q_0/R=N^\nu,
\qquad
\nu=\frac32-2\beta,
\qquad
\lambda+\nu=\frac12.
\tag{775.3}
\]

The inherited strict equality regime is

\[
\frac9{16}<\beta<\frac7{12}.
\]

The physical reciprocal denominator is `rp\asymp Q_0`, where the giant-prime variable has scale `p\asymp G`, and the hard prime `n\asymp P` remains Irving's averaged modulus. Exact principal/root-number reassembly gives the same centered reciprocal kernel as G721,

\[
K_n(x)=e_n(-Nx)+\frac1{n-1}.
\tag{775.4}
\]

Nothing in G775 averages the target `N`.

G721's frozen `RESULT.md` has SHA-256

`921b216b9b0b68bca7a15799c535db3a338041b9f7cdac729deb9d73d75d80f4`,

matching its sidecar, and is read-only. Its positive mechanism is used as a certified project input, but the prescribed-window conclusion is not blindly extrapolated.

---

## 2. Canonical ordered factorization gives exact one-count

Let `r` be squarefree with `Omega(r)=7`. There is a unique strictly increasing ordered prime factorization

\[
r=\pi_1(r)\cdots \pi_7(r),
\qquad
\pi_1(r)<\cdots<\pi_7(r).
\tag{775.5}
\]

Define dyadic indices

\[
k_j(r)=\left\lfloor\log_2\pi_j(r)\right\rfloor,
\qquad 1\le j\le7.
\tag{775.6}
\]

Then

\[
k_1\le\cdots\le k_7,
\]

and each residual belongs to exactly one ordered dyadic cell

\[
\mathcal C_{\mathbf k}
:=
\left\{
 r:\mu^2(r)=1,\ \Omega(r)=7,\ r\asymp R,
\ 2^{k_j}\le\pi_j(r)<2^{k_j+1}\ (1\le j\le7)
\right\}.
\tag{775.7}
\]

Hence the unrestricted selector has the exact disjoint decomposition

\[
1_{\mu^2(r)=1,\Omega(r)=7,r\asymp R}
=
\sum_{\mathbf k\in\mathfrak K_R}1_{r\in\mathcal C_{\mathbf k}}.
\tag{775.8}
\]

There is no `7!` multiplicity, including when several prime factors lie in the same dyadic interval: the primes themselves are strictly ordered and the dyadic index vector is determined by the unique ordered prime factorization.

This is the physical one-count. The later Vaughan divisor expansions are algebraic identities in the giant variable and are not reinterpreted as physical residual representations.

---

## 3. The scale entropy is O(log^6 N), not O(log^7 N)

Suppose for definiteness that the physical shell is `R\le r<2R`; any fixed-factor shell changes only constants. If a cell in (775.7) is nonempty, then

\[
2^{k_1+\cdots+k_7}
\le r
<2^{k_1+\cdots+k_7+7}.
\]

Therefore

\[
\log_2 R-7
<k_1+\cdots+k_7
<\log_2 R+1.
\tag{775.9}
\]

Thus the integer sum `k_1+...+k_7` has only `O(1)` possible values. Each `k_j` is between `O(1)` and `O(log N)`. Once `k_1,...,k_6` and the sum in (775.9) are fixed, `k_7` is determined. Consequently

\[
\boxed{
|\mathfrak K_R|\ll (\log N)^6.
}
\tag{775.10}
\]

Ordering only decreases this count.

This is the only new global scale entropy needed for the requested reduction. No prime-density credit such as `L^{-7}` is used anywhere in the positive estimate below.

---

## 4. Why small-prime cells do not invalidate the source theorem

Some admissible cells have, for example,

\[
\pi_1(r)=N^{o(1)}.
\]

So it would be invalid to say that every cell is one of G721's seven fixed prescribed positive-power windows. G775 instead compresses the full internal factorization data into the theorem-facing residual coefficient.

For one cell `C_k`, let

\[
a_{r,\mathbf k}
\]

denote the complete physical residual coefficient after retaining the exact one-count selector, Möbius/`kappa`/root-number chronology and all inherited fixed-target localizers, and after the same source-legal smooth product separation used in G721. The critical facts are:

1. `a_{r,k}` depends on the residual side, not on the complementary long Vaughan variable;
2. the canonical factorization makes it a well-defined one-count coefficient on the integer `r`;
3. `r\asymp R` uniformly on every cell;
4. the coefficient is bounded by a fixed-depth divisor/log weight, uniformly in the internal dyadic indices.

Irving's primary bilinear section explicitly allows arbitrary complex coefficients bounded by `1` in Type II, and his own Vaughan reduction states that divisor-function coefficient growth is absorbed into the `Q^epsilon` factor. For Type I, the complementary `m` coefficient must be constant; after the same partial-summation/smooth-separation step as G721, the cell selector remains entirely on the grouped residual coefficient and the long `m` variable carries only constant/log/smooth weight.

Therefore the Irving constants and exponent margins below are uniform in `mathbf k`. No lower bound of the form `pi_j>N^{delta_j}` is used.

---

## 5. Primary Irving interfaces used positively

The cached primary source is A. J. Irving, *Average Bounds for Kloosterman Sums Over Primes*, arXiv:1301.6372, source file

`outputs/G483/sources/irving-src/kloost_paper2.tex`,

SHA-256

`23b836b587bc53733baa04a97f37615cf9c96ad5095e58e7e00642f9ca2f4c8e`.

It was read directly for G775.

For

\[
W_{a,q}
=
\sum_{l\sim L_1}\sum_{m\sim M_1}
\alpha_l\beta_m e_q(a\overline{lm}),
\]

Irving's fixed-numerator Type-II lemma gives

\[
\sum_{q\sim Q}|W_{a,q}|
\ll_\epsilon
\left(1+\frac{a}{L_1M_1Q}\right)^{1/2}
\left(
Q L_1 M_1^{1/2}
+Q^{1/2}L_1^{5/4}M_1^{3/2}
\right)(aQ)^\epsilon.
\tag{775.11}
\]

His averaged Type-I lemma, with the long coefficient equal to `1`, gives

\[
\sum_{q\sim Q}|W_{a,q}|
\ll_\epsilon
\left(L_1M_1+Q^{3/2}L_1\right)(aQ)^\epsilon.
\tag{775.12}
\]

The source then applies Vaughan's identity with `U=V<=x^{1/3}`, notes that the resulting coefficients are divisor-function bounded, and reduces the prime sum to Type I with short factor at most `U` and Type II with both factors at least `U` after moving the overlap Type-I range into Type II.

G775 uses exactly these source-level interfaces; no modern black box is newly imported.

---

## 6. Vaughan on the giant variable preserves the residual one-count

As in G721, replace the giant-prime indicator on the dyadic `G` box by `Lambda/log`, extend the non-primality coefficient to all integers in the same giant box using the same smooth product formula, and separate proper prime powers later.

Choose

\[
U=N^\eta,
\qquad
0<\eta\le\nu/3.
\tag{775.13}
\]

Apply Vaughan's identity to the giant variable only. The hard prime `n\asymp P` stays Irving's modulus, and the fixed numerator remains `a=Nh`.

For a Type-II piece write the smaller synthetic factor as

\[
s=N^\delta,
\qquad
\eta\le\delta\le\nu/2,
\]

and group

\[
\ell=rs.
\tag{775.14}
\]

For one fixed ordered residual cell, the resulting coefficient is an arithmetic convolution

\[
A_{\ell,\mathbf k}
=
\sum_{rs=\ell}
 a_{r,\mathbf k}c_s,
\tag{775.15}
\]

with fixed-depth divisor growth. The complementary factor has length `G/s`.

For Type I, with synthetic factor `d<=U`, group

\[
\ell=rd,
\qquad
A_{\ell,\mathbf k}
=
\sum_{rd=\ell}a_{r,\mathbf k}c_d.
\tag{775.16}
\]

The complementary long variable has constant/log/smooth coefficient and is reduced by partial summation to Irving's literal Type-I interface.

Equations (775.15)–(775.16) do not create a second physical count of `r`. The residual is fixed once by (775.5)–(775.8); the sums over `s` or `d` are the exact signed Vaughan convolution. Several synthetic divisor pairs may aggregate into the same `ell`, but that aggregation occurs inside one theorem-facing coefficient and is not a physical representation multiplicity. The Vaughan signs remain inside `A_ell` until the Irving absolute estimate is applied.

---

## 7. Uniform Type-II power saving is independent of the seven internal scales

Write

\[
L_1=N^\theta,
\qquad
M_1=N^{1/2-\theta}.
\]

With Irving modulus `Q=P=N^beta`, the two terms in (775.11) have restored power exponents

\[
E_1(\theta)
=
\beta+\frac14+\frac\theta2,
\tag{775.17}
\]

\[
E_2(\theta)
=
\frac\beta2+\frac34-\frac\theta4.
\tag{775.18}
\]

Using (775.3),

\[
1-E_1(\theta)=\frac{\nu-\theta}{2},
\qquad
1-E_2(\theta)=\frac{\theta-\lambda}{4}.
\tag{775.19}
\]

For Type II, (775.14) gives

\[
\theta=\lambda+\delta,
\qquad
\eta\le\delta\le\nu/2.
\]

Let

\[
\mu_K
:=
\min_{\beta\in K}
\left(\frac\nu2-\lambda\right)
=
\min_{\beta\in K}
\left(\frac74-3\beta\right)>0.
\tag{775.20}
\]

Then

\[
1-E_1\ge\frac{\mu_K}{2},
\qquad
1-E_2\ge\frac\eta4.
\tag{775.21}
\]

This estimate depends only on `lambda,nu,eta`, hence only on the aggregate `r` and giant scales. None of `k_1,...,k_7` appears.

Thus every Type-II cell has a uniform fixed power saving

\[
|\mathcal T_{II,\mathbf k}|
\ll
N^{1-c_{II}}L^{C},
\qquad
c_{II}=\min(\mu_K/2,\eta/4)>0,
\tag{775.22}
\]

with `C` independent of the internal residual scale vector.

---

## 8. Uniform Type-I bound and the unchanged 4/7 frontier

For Type I, `d<=U=N^eta` and

\[
L_1\ll R U=N^{\lambda+\eta}.
\]

The dangerous term of (775.12) has exponent

\[
E_I
\le
\frac{3\beta}{2}+\lambda+\eta
=
\frac{7\beta}{2}-1+\eta.
\tag{775.23}
\]

For compact

\[
K\Subset(9/16,4/7),
\]

put

\[
\Delta_K
:=
\min_{\beta\in K}
\left(2-\frac{7\beta}{2}\right)>0.
\tag{775.24}
\]

Choose once and for all

\[
0<\eta<
\min\left(
\frac{\nu_{\min}}3,
\frac{\Delta_K}{2}
\right).
\tag{775.25}
\]

Then uniformly in every ordered residual cell,

\[
E_I\le1-\frac{\Delta_K}{2}.
\tag{775.26}
\]

Again, the internal seven-prime scales do not occur.

The limiting Type-I exponent at `eta=0` is

\[
\frac{7\beta}{2}-1.
\]

It equals one exactly at

\[
\beta=\frac47.
\tag{775.27}
\]

Thus `4/7` is the same literal architecture frontier as in G721.

At the exact endpoint a positive fixed `eta` makes (775.23) supercritical, while sending `eta` to zero destroys the uniform fixed-power Type-II margin and the fixed-epsilon absorption. For every fixed `beta>4/7`, even the formal `eta=0` limit exceeds one by

\[
\frac{7\beta-4}{2}>0.
\tag{775.28}
\]

No polylogarithmic residual-density or scale-count factor can repair that fixed-power excess.

---

## 9. Summing the O(log^6 N) residual scale cells

Let `c_0(K)>0` be a fixed power margin remaining after choosing `eta` and all source epsilons small enough in Sections 7–8. Each ordered residual cell then satisfies

\[
|\mathcal U_{\mathbf k}|
\ll
N^{1-c_0(K)}L^{C_0}.
\tag{775.29}
\]

By (775.10),

\[
\sum_{\mathbf k\in\mathfrak K_R}
|\mathcal U_{\mathbf k}|
\ll
L^6 N^{1-c_0(K)}L^{C_0}
=
N^{1-c_0(K)}L^{C_0+6}.
\tag{775.30}
\]

Since `c_0(K)` is fixed on a compact beta set,

\[
L^{C_0+6}\le N^{c_0(K)/2}
\]

for all sufficiently large `N`. Hence, after reducing the named margin if desired,

\[
\boxed{
\sum_{\mathbf k}
|\mathcal U_{\mathbf k}|
\ll
N^{1-c_K}
}
\tag{775.31}
\]

for some fixed `c_K>0`.

Thus the six-dimensional scale entropy cannot consume the fixed-power Vaughan–Irving gain.

The proof does not need cancellation between different cells, so no physical sign is reused after positivity.

---

## 10. Prime powers, centering, and other restoration costs

The giant-variable proper-prime-power branch is unchanged from G721. Its power exponent is

\[
\beta+\lambda+\frac\nu2
=2\beta-\frac14.
\tag{775.32}
\]

At `beta=4/7` this is `25/28<1`, and even at the larger inherited top `beta=7/12` it is `11/12<1`. Multiplying by `L^6` leaves it fixed-power negligible.

The `1/(n-1)` term in (775.4) remains at most the `Q_0=N^{1/2}` power scale up to fixed logs after hard-prime summation, exactly as in G721. The ordered residual scale partition adds only `L^6`, so it also remains fixed-power negligible.

The material `h` count and original `H^{-1}` normalization, numerator-gcd layers, smooth localizers, Vaughan dyads and fixed-order divisor weights are unchanged from G721. All are fixed-polylog restoration costs and are absorbed below the uniform compact power margin.

---

## 11. What was and was not proved

### Proved / certified within the stated inputs

1. Every squarefree `Omega(r)=7` residual has a unique canonical ordered prime factorization and therefore a unique ordered dyadic scale cell.
2. The number of nonempty ordered scale cells intersecting `r\asymp R` is `O(log^6 N)`.
3. The cell selector can be compressed into a unary theorem-facing `r` coefficient; no residual multiplicity is introduced.
4. After Vaughan on the giant variable, grouping `r` with the synthetic short factor preserves the exact reciprocal product and keeps the residual selector off the Type-I long variable.
5. Irving's Type-I/II exponent margins are uniform in all internal seven-prime scale patterns, including subpower-prime cells.
6. On every compact `K subset (9/16,4/7)`, the per-cell bound has a fixed power saving.
7. Summing all `O(log^6 N)` cells retains a fixed power saving and yields (775.1).
8. The fixed-power Type-I frontier of this architecture remains `beta=4/7`.

### Explicitly not proved

- The exact endpoint `beta=4/7`.
- Any fixed `beta>4/7` by this literal Type-I interface.
- Any extension outside the inherited strict U1 equality geometry below `beta=9/16` or at its boundary.
- A theorem for non-squarefree residuals or unrestricted `Omega(r)` without fixed value.
- A theorem for all U1 anatomies.
- Binary Goldbach.

---

## 12. Reusable theorem

> **Theorem G775 — unrestricted squarefree seven-prime residual Vaughan–Irving deletion below 4/7.** Fix a compact `K subset (9/16,4/7)`. In the hostile-certified U1 equality packet at one fixed adversarial even target `N`, retain the hard-prime modulus, exact principal centering, physical sign chronology, giant scale `G`, residual scale `R`, and deterministic one-count. Restrict only that the residual `r` be squarefree with exactly seven prime factors; impose no prescribed positive-power windows on those factors. Then there exist fixed `c_K>0,C_K` such that
> \[
> |\mathcal U^{eq}_{\Omega(r)=7,K}(N)|
> \ll N^{1-c_K}(\log N)^{C_K}.
> \]
> The proof orders the seven prime factors canonically, partitions their dyadic scales into `O(log^6 N)` exact one-count cells, compresses each cell into the aggregate residual coefficient, applies Vaughan's identity only to the giant variable, and uses Irving's fixed-numerator Type II and Type I estimates with margins depending only on `R,G,P`, not on the seven internal factor scales. The `log^6 N` cell entropy is absorbed by the fixed power margin.

---

## 13. Source and provenance ledger

### Primary source used positively

A. J. Irving, *Average Bounds for Kloosterman Sums Over Primes*, arXiv:1301.6372. Cached TeX source SHA-256:

`23b836b587bc53733baa04a97f37615cf9c96ad5095e58e7e00642f9ca2f4c8e`.

Directly read for:

- arbitrary bounded bilinear coefficients;
- fixed-numerator averaged Type-II lemma;
- averaged Type-I lemma with constant long coefficient;
- Vaughan Type-I/II reduction and divisor-function coefficient absorption.

### Frozen project input

G721, `outputs/G721/RESULT.md`, SHA-256:

`921b216b9b0b68bca7a15799c535db3a338041b9f7cdac729deb9d73d75d80f4`.

The sidecar matches this hash and the file is read-only. G775 assumes G721's mechanism sound as requested, but independently repairs the prescribed-window-to-unrestricted residual interface.

### Task/protocol hashes

- `00_RESEARCH_PROTOCOL.md`: `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`;
- `tasks/G775.md`: `d0c4c896eec18229ad78ed8f5be6a59ba49ab58da6873c8bad96fa4118eeb6eb`.

---

## 14. Diagnostics and final classification

`CHECKER.py` / `CHECKER.txt` verify with exact rational arithmetic:

- `lambda+nu=1/2`;
- the Type-II safe-window identities;
- positive Type-II margin at `beta=4/7` away from the Type-I branch;
- exact Type-I frontier `beta=4/7`;
- proper-prime-power exponents;
- a finite toy sanity check consistent with the proved `O(K^6)` scale-cell count.

The checker ends with

`ALL_G775_DIAGNOSTICS_PASSED`.

The finite checks are diagnostic only. The scale-count proof is Section 3 and the analytic theorem is Sections 4–10.

| Item | G775 status |
|---|---|
| G721 frozen/hash-consistent | **verified** |
| Irving primary source read directly | **verified** |
| canonical ordered squarefree 7-prime factorization | **proved_lemma** |
| exact one-count dyadic partition | **proved_lemma** |
| number of residual scale cells `O(log^6 N)` | **proved_lemma** |
| naive black-box use of G721 on subpower cells | **rejected as invalid shortcut** |
| compressed cell selector legal on Irving residual coefficient | **proved interface repair under G721 mechanism** |
| Type II uniform in internal residual scales | **proved** |
| Type I uniform in internal residual scales | **proved** |
| unrestricted squarefree `Omega(r)=7` deletion on compact `(9/16,4/7)` | **PROVED COMPONENT THEOREM** |
| `beta=4/7` | **OPEN** |
| `4/7<beta<7/12` | **OPEN / Type-I fixed-power survivor** |
| whole U1 | **OPEN** |
| Goldbach conjecture | **OPEN** |

No Lean/lake command was used. No push was performed. All G775 writes are under `outputs/G775/`.
