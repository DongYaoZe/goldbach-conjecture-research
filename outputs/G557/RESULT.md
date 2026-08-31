# G557 RESULT — explicit logarithmic-normalization audit for the U1 transition exponent C0

Date: 2026-08-31
Durable child: `goldbach-g557-260831`
Logical session: `s_896645cfddc40d645c624e47`

## Verdict

**NUMERICAL FREEZE FAIL, WITH A PARTIALLY EXPLICIT CRITICAL LOG LEDGER. Goldbach remains OPEN.**

G557 does **not** certify a numerical integer or rational value for the full transition exponent `C0` in

\[
\mathcal T_{\rm collar}(Z)
\ll
N Z^{-1/4}(\log N)^{C_0}+N^{1-c_\beta}.
\]

This is not because Irving's printed `(aQ)^epsilon` is intrinsically non-explicit. Reopening Irving's proof and its exact Fouvry--Shparlinski input makes the logarithmic cost of the **binding square-root branch** largely numerical. The obstruction is instead the promoted project-level restoration convention: the complete Route216/G484/G506 grouped coefficient and smooth/frequency separation are still recorded as

\[
|\eta_n|\ll \tau_3(n)(\log N)^{O(1)},
\]

with additional tensor/Mellin/Abel and family restoration described by `L^{O(1)}` or, in older Route125 formulations, by `N^{o(1)}`. No numerical upper bounds for those exponents were frozen. A statement `L^{O(1)}` certifies existence of some finite exponent, but it does not certify that exponent to be, for example, 10, 100, or any other chosen number. Likewise `N^{o(1)}` need not be bounded by any fixed power of `log N` at all.

Therefore the smallest **certified explicit numerical upper bound** `C0_explicit` currently available from the promoted sources is:

\[
\boxed{\text{none}.}
\]

What G557 can certify is a sharp parameterized ledger. Let

- `B_eta` be a numerically frozen exponent satisfying the complete per-cell bound
  \[
  |\eta_n|\ll \tau_3(n)L^{B_\eta};
  \]
- `B_sep` be the total coefficient-mass exponent used to separate the Archimedean/tensor/Mellin/Abel weights;
- `B_dyad` be the remaining absolute dyadic/family-count exponent outside the grouped `n` coefficient;
- `B_freq` be any residual material-frequency truncation/variation exponent after the exact `H^{-1}` versus `H` cancellation;
- `B_gcd` be any inherited outer gcd/divisor-layer exponent not already included in `B_eta` and not part of Irving's numerator-gcd decomposition.

Then the audited unrestricted-residual critical branch has the conditional bound

\[
\boxed{
C_0
\le
\frac{11}{2}
+B_\eta+B_{\rm sep}+B_{\rm dyad}+B_{\rm freq}+B_{\rm gcd}.
}
\tag{G557.1}
\]

The rational base `11/2` is explicit and source-checked. The five `B_*` terms are not numerical in the currently promoted project conventions, so (G557.1) cannot be converted into a certified number without a new normalization pass that freezes those conventions.

For the prescribed-`J`-macroscopic-prime residual component of G550, the same direct source audit removes the unrestricted residual divisor-moment cost `+1`, because `tau(r)=2^J` is then constant. Its conditional log exponent is

\[
\boxed{
\frac{9}{2}
+B_\eta+B_{\rm sep}+B_{\rm dyad}+B_{\rm freq}+B_{\rm gcd}-J.
}
\tag{G557.2}
\]

Thus a direct numerically frozen version of that component would be `o(N/L)` whenever

\[
\boxed{
J>
\frac{11}{2}
+B_\eta+B_{\rm sep}+B_{\rm dyad}+B_{\rm freq}+B_{\rm gcd}.
}
\tag{G557.3}
\]

But because the `B_*` are not numerically frozen, **no numerical smallest fixed `J` is currently certified**. The already-promoted G550 statement remains the safe symbolic version: `J>C_0+1` closes the component at little-oh scale, and if a future audit freezes an integer `C0_explicit`, then `J=C0_explicit+2` is the smallest integer guaranteed by that parent bound.

---

## 1. Controlling transition geometry

Use the hostile-certified transition packet from G527/G528/G529/G550. On a compact strict substrip

\[
\frac9{16}<\beta<\frac7{12},
\qquad
L=\log N,
\]

put

\[
\lambda=2\beta-1,
\qquad
\nu=\frac32-2\beta,
\]

and on the lower transition collar write

\[
R=N^\lambda Z,
\qquad
G=N^\nu/Z,
\qquad
q=pr,
\]

where `p` is the unique giant prime, `p~G`, and `r~R` is an arbitrary squarefree cofactor. The Route205/Irving critical branch has exact power

\[
\boxed{N Z^{-1/4}.}
\]

The purpose of `C0` is only to measure the remaining fixed logarithmic overhead on this binding branch. Fixed-power-smaller branches are not allowed to determine `C0`: any fixed or even subpower loss on those branches is absorbable by their fixed positive power margin.

This observation matters for totient ratios and several gcd terms below.

---

## 2. Exact primary-source critical logarithm

Primary sources directly audited:

1. A. J. Irving, *Average Bounds for Kloosterman Sums Over Primes*, arXiv:1301.6372v2, especially Lemma 3.2 and its proof. Cached text SHA-256:
   `2a11e879ce470b9119a0cd1a50ce0c65e758f7d09853d261287d2139c3d10100`.
2. E. Fouvry and I. E. Shparlinski, *On a ternary quadratic form over primes*, Lemma 2.1. Cached text SHA-256:
   `ee518550a217e35647e0a74e8b1dcc57aca96c1b70573013e2d4626e420f9bf6`.

Irving fixes `l`, applies Cauchy in the giant reciprocal variable and averaged modulus, and reaches an incomplete reciprocal sum with

\[
c=l m_1m_2,
\qquad
b=a(m_1-m_2).
\]

In the transition map this is

\[
l=r,
\qquad
m_i=p_i\text{ prime},
\qquad
c=r p_1p_2.
\]

Fouvry--Shparlinski Lemma 2.1 has the exact square-root term

\[
\tau(c)\tau((b,c))\log(2c)c^{1/2}.
\tag{G557.4}
\]

After splitting the fixed-power-negligible sector in which a giant prime divides the material numerator, the remaining prime pair satisfies

\[
\tau(c)\le 4\tau(r),
\qquad
\tau((b,c))\le\tau(r).
\]

Hence the critical square-root term costs at most

\[
\tau(r)^2 L
\]

relative to its bare power scale before Irving's final square root. After that square root the cost is

\[
\tau(r)L^{1/2}.
\]

For unrestricted squarefree `r~R`, the elementary first divisor moment gives

\[
\sum_{r\sim R}\tau(r)\ll R L.
\]

Therefore the exact Fouvry--Shparlinski/Irving **critical-source positive logarithm** is bounded by

\[
\boxed{L^{3/2}.}
\tag{G557.5}
\]

This is the first explicit entry in (G557.1).

### Prescribed-J-prime residuals

If instead

\[
r=s_1\cdots s_J
\]

with `J` primes in prescribed macroscopic windows, then `tau(r)=2^J` is a constant depending only on fixed `J`. The `+1` from the unrestricted `r` divisor moment disappears. The critical primary-source overhead is then only

\[
\boxed{L^{1/2}.}
\tag{G557.6}
\]

before the residual prime-density factor `L^{-J}` is used.

---

## 3. Totient ratios: explicit, but not part of the binding C0

The exact Fouvry--Shparlinski Lemma 2.1 also contains a Ramanujan term with a totient ratio. This is the source of the `n/phi(n)` discussion in G528.

However this term belongs to the Ramanujan/gcd branch, not to the square-root term (G557.4). G528 proves that after the transition substitution this branch has a fixed positive power margin throughout every compact strict beta substrip. It therefore does not determine the logarithmic equality/collar threshold.

Consequently the correct critical ledger is

\[
\boxed{\text{totient-ratio contribution to binding }C_0=0.}
\tag{G557.7}
\]

One may retain the explicit inequality `n/phi(n)<<loglog(3n)` when bounding the harmless branch, but charging it as an extra full power of `L` to the binding `C0` would be unnecessary and would not be a minimal audit.

---

## 4. Grouped Vaughan coefficient moment

The complete asymmetric Vaughan packet has

\[
\Lambda=A-B,
\]

on the relevant physical box. Before inherited Route125 smooth/gcd weights, G506 gives the exact grouped coefficient

\[
B(n)=
\sum_{dmk=n\atop d\le U,\,m\le V}
\mu(d)\Lambda(m)
\]

and the explicit bound

\[
\boxed{|B(n)|\le\tau(n)\log n.}
\tag{G557.8}
\]

Using the standard second moment

\[
\sum_{n\le x}\tau(n)^2\ll x(\log x)^3,
\]

weighted Cauchy in Irving's averaged modulus gives

\[
\left(\sum_{n\sim P}|B(n)|^2\right)^{1/2}
\ll
P^{1/2}L^{5/2}.
\]

Thus the **naked** complete Vaughan coefficient has the explicit logarithmic cost

\[
\boxed{5/2.}
\tag{G557.9}
\]

Together with (G557.5), the fully explicit primary-source plus naked-Vaughan subtotal is

\[
\boxed{3/2+5/2=4.}
\tag{G557.10}
\]

This is not yet the certified complete Route216 packet.

### Why the complete coefficient blocks numerical freezing

G484 and the independent G506 audit restore bounded smooth/gcd/divisor weights and replace (G557.8) by only

\[
\boxed{
|\eta_n|\ll\tau_3(n)L^{O(1)}.
}
\tag{G557.11}
\]

No integer is assigned to that `O(1)`.

If one *defines* a future frozen exponent `B_eta` by

\[
|\eta_n|\ll\tau_3(n)L^{B_\eta},
\]

then the fixed divisor moment

\[
\sum_{n\le x}\tau_3(n)^2\ll xL^8
\]

gives the explicit weighted-Cauchy cost

\[
\boxed{L^{4+B_\eta}.}
\tag{G557.12}
\]

This explains the `4+B_eta` term in (G557.1). But current project sources do not bound `B_eta` numerically, so a numerical `C0` cannot be certified from them.

---

## 5. Irving numerator-gcd layers

G527/G528 repair the nonprimitive material numerator exactly. In Irving's final support-removal decomposition, the critical second branch receives reciprocal weights

\[
u^{-5/4}v^{-3/2}.
\]

Therefore

\[
\sum_{u\ge1}u^{-5/4}
\sum_{v\ge1}v^{-3/2}<\infty.
\]

In the sharper G528 split, after excluding the fixed-power-negligible giant primes dividing the numerator, `v=1` and

\[
\sum_{u\mid A}u^{-5/4}\le\zeta(5/4).
\]

Hence

\[
\boxed{\text{Irving numerator-gcd contribution to critical }C_0=0.}
\tag{G557.13}
\]

The first Irving branch can contain a `sigma_{-1}(A)`/`loglog` factor, but that branch is fixed-power smaller and is not charged to the critical collar exponent.

This does not numerically freeze every earlier Route125/U1 gcd localizer. Those inherited cell weights are exactly part of the unfrozen `L^{O(1)}` convention represented by `B_eta` and, if external to `eta_n`, `B_gcd` in (G557.1).

---

## 6. Prime density versus Route125 lift

The unique giant prime is structural. In the critical off-diagonal, the pair count is

\[
\#\{(p_1,p_2):p_i\sim G\}
\ll
\frac{G^2}{(\log G)^2}.
\]

After Irving's square root this gives exactly one negative logarithm:

\[
\boxed{L^{-1}}
\tag{G557.14}
\]

because `log G~log N` uniformly on a compact beta strip and bounded-polylog transition collar.

The Route125 lifted coefficient

\[
\frac{\log b\log f}{\log(mf)}
\]

has macroscopic size `asymp L`, so its restoration costs

\[
\boxed{L^{+1}.}
\tag{G557.15}
\]

The two cancel in the exponent ledger:

\[
\boxed{(+1)+(-1)=0.}
\tag{G557.16}
\]

This is only the leading lift/prime-density cancellation. It does not cancel the source completion logarithm (G557.5) or any unfrozen project restoration factors.

---

## 7. Tensor/Mellin/Abel separation and material frequencies: precise freeze certificate

This is the decisive project-level obstruction.

Route125/G301 records:

- smooth dyadic localization as `L^{O(1)}` boxes;
- exact Laplace separation plus Fourier/Mellin separation with integrated coefficient mass `L^{O(1)}N^{o(1)}`;
- material frequency length itself with polylogarithmic share factors;
- smooth large-frequency recovery by repeated integration by parts.

Route216/G484/G506 likewise says the Archimedean reciprocity factor and the selected smooth/tensor families cost only `N^{o(1)}` or `log^{O(1)}N`.

G528 improves the *type* of this statement for the shrinking collar: it observes that one may use direct Abel summation on a standard enlarged material range

\[
|h|\le H L^B
\]

and obtain a fixed-polylogarithmic restoration rather than accepting a generic subpower tensor loss. But neither the truncation exponent `B` nor the derivative order nor the resulting Abel/separation exponent is fixed numerically.

Therefore:

\[
\boxed{
B_{\rm sep},\ B_{\rm freq}\text{ exist as finite constants, but no numerical upper bounds are certified.}
}
\tag{G557.17}
\]

It would be invalid to infer a numerical power of `L` from the older `N^{o(1)}` wording: for example `exp(sqrt(log N))=N^{o(1)}` but eventually exceeds every fixed power of `log N`.

G528's direct-Abel repair certifies **existence** of a fixed logarithmic normalization, but numerical freezing requires a new explicit choice of truncation and derivative budgets.

---

## 8. Dyadic and family partitions

Some individual counts are explicit:

- positive versus negative `h`: constant factor `2`;
- one ordinary dyadic parameter over a polynomial range: at most `O(L)` cells;
- the transition `Z`-dyads themselves do **not** force an extra `L`, because `Z^{-1/4}` is geometric and G528 correctly dominates the union by its first cell.

But the complete promoted packet does not freeze the total number of simultaneously restored smooth/dyadic/Vaughan/localization cells. G484/G506 state only that selected-divisor scales, smooth/tensor pieces and the remaining families cost `log^{O(1)}N` or `N^{o(1)}`.

Thus the correct audit entry is

\[
\boxed{B_{\rm dyad}\text{ finite but numerically unfrozen}.}
\tag{G557.18}
\]

Choosing an arbitrary large integer to dominate the phrase `O(1)` would not be a proof: the hidden constant has not been bounded by the source statement.

---

## 9. Complete logarithmic ledger

For the **binding unrestricted-residual branch**, the task-requested sources contribute as follows.

| source | certified critical exponent |
|---|---:|
| F-S completion `log c`, after Irving square root | `+1/2` |
| `tau(c)tau((b,c))`, after square root and unrestricted `r` first moment | `+1` |
| F-S totient ratios | `0` on binding branch; occur in fixed-power Ramanujan branch |
| naked grouped Vaughan `B(n)` L2 norm | `+5/2` |
| fully restored grouped `eta_n` L2 norm | `+4+B_eta` instead of naked `+5/2` |
| Irving numerator-gcd layers, critical branch | `0` |
| sparse giant primes dividing material numerator | fixed-power negligible |
| giant-prime density | `-1` |
| Route125 logarithmic lift | `+1` |
| tensor/Mellin/Abel separation | `+B_sep`, unfrozen |
| remaining dyadic/family restoration | `+B_dyad`, unfrozen |
| material-frequency truncation/variation after `H^{-1}` cancellation | `+B_freq`, unfrozen |
| inherited outer gcd/divisor cell restoration not already in `eta_n` | `+B_gcd`, unfrozen |
| transition `Z`-dyad union | `0` extra, by geometric summation |

Replacing the naked coefficient by the promoted complete coefficient yields exactly (G557.1):

\[
\frac12+1+(4+B_\eta)-1+1
+B_{\rm sep}+B_{\rm dyad}+B_{\rm freq}+B_{\rm gcd}
=
\frac{11}{2}+\sum B_*.
\]

This formula is an **upper-bound template once the project conventions are numerically frozen**. It is not itself a numerical `C0_explicit` because the `B_*` have no certified numerical bounds.

For a prescribed-`J`-prime residual family, the `+1` unrestricted `tau(r)` moment disappears and the residual family count gives `-J`, yielding (G557.2).

---

## 10. Smallest certified J

G550's promoted component estimate is

\[
\mathcal T_J(Z)
\ll_J
N Z^{-1/4}L^{C_0-J}+N^{1-c_\beta}.
\]

At `Z=1`, little-oh relative to `N/L` requires

\[
C_0-J<-1,
\]

that is

\[
\boxed{J>C_0+1.}
\tag{G557.19}
\]

This condition is certified. A numerical `J` is not, because `C0` is not numerical.

If a future normalization produces an **integer** certified upper bound `C0_explicit`, then the smallest integer guaranteed by (G557.19) is

\[
\boxed{J=C0_{\rm explicit}+2.}
\tag{G557.20}
\]

If `C0_explicit` is rational/real, the smallest guaranteed integer is the least integer strictly larger than `C0_explicit+1`.

G557's direct prescribed-window ledger is one log sharper than simply subtracting `J` from the unrestricted source bound, because `tau(r)=2^J` removes the unrestricted residual first-moment log. With all `B_*` frozen it would require (G557.3). But as of this audit this still does not produce a numerical `J`.

Hence the answer requested by the task is:

\[
\boxed{
\text{no numerical smallest fixed }J\text{ is currently certified;}\quad
\text{only a sufficiently large fixed }J\text{ is certified.}
}
\]

---

## 11. What a numerical-freezing successor must do

A successor does **not** need a new analytic number-theory theorem merely to produce `C0_explicit`. It needs to replace the qualitative project normalization by a fully explicit one:

1. choose the exact Route125 smooth partition and record the number of dyadic cells;
2. freeze the Laplace/Fourier/Mellin or direct-Abel truncation order and total coefficient mass;
3. define the complete restored `c(k)`/`eta_n` weight and prove a numerical `B_eta`;
4. freeze all inherited gcd/divisor cell counts outside Irving's already-explicit numerator decomposition;
5. specify the material-frequency enlarged range and derivative budget, giving numerical `B_freq`;
6. state which of these factors are per-cell and which are family counts, avoiding double counting.

Only after those conventions are fixed can (G557.1) be evaluated and a smallest certified integer `J` be stated.

This is a normalization/provenance gap, not evidence that the logarithmic collar theorem itself is false. G527/G528 still certify existence of a finite `C0`; G557 certifies that the current record is insufficient to assign it a number.

---

## 12. Provenance and sanity check

Controlling project results read directly:

- G527 RESULT SHA-256 `782b1549d5a37c38fe7fd8e9e8c186a3bc43cd4e6a8843bec8f2d9aa3159f0bd`;
- G528 RESULT SHA-256 `a078c748d909975763d8f56591c95529bc509b263b61acb506e20e97b6d315af`;
- G529 RESULT SHA-256 `d43d10e76f39a1ee8682da9e005960b54852c26732f836f9f200284bd52a1f26`;
- G550 RESULT SHA-256 `f30c153f3f415b25da5eae0d28d3d073a5004c6164664f7fb74dc2c80585549e`;
- G484 RESULT SHA-256 `f72713219939ecde20ae0f505fb4fe4473541bede8e0f5cb47dbf62903a5c17e`;
- G506 RESULT SHA-256 `c9aea4ef7f07d3e8c07307de78c21a8e83e3fe1454b932cfdd0061e05e8b7da8`;
- Route216 SHA-256 `ce567854620653a601a4de4d9ae4c29ce1d6c6e6d75131f5c4256b19bebb1794`;
- Route125 SHA-256 `353b9bb5db297026a632df367fc4c7d6c4829ac9a7f8602ca799938e681ba085`.

A transient checker verified the arithmetic subtotals `3/2+5/2=4`, `3/2+4=11/2`, and the integer strict-threshold rule for `J`. It also checked coefficientwise divisor-moment majorants on prime powers over a finite range; the proof uses the standard fixed-order divisor moment bounds, not the finite computation.

No Lean/lake command was run. No push was performed.

## Goldbach

\[
\boxed{\textbf{Goldbach remains OPEN.}}
\]
