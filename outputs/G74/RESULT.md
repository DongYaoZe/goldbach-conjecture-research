# G74 RESULT — dual `k/d` orientation: a real odd-parity root cancellation, but no uniform escape from the barrier

Date: 2026-08-29  
Durable child: `goldbach-g74-260829`  
Logical session: `s_cc9ff18ffc572954f06d8814`

## Executive verdict

The hostile audit has a two-part answer.

**First: merely declaring the complementary divisor `k` to be the arithmetic-progression modulus does not make the balanced-semiprime `d` barrier easier.**  On the exact physical support `N-n=kd`,

\[
\mu(k)\mu(N-n)=\mu(k)\mu(kd)=\mu(d)\mu^2(kd),
\qquad
\log\frac{k}{N-n}=-\log d.
\tag{1}
\]

Thus the apparent outer `mu(k)` phase is neutralized before any inequality.  If balanced-semiprime `d` is kept hidden, a dense root-scale `k` large sieve sees the difficult reflected coefficient `mu(N-n)` and gives no useful endpoint saving.  If `d=(N-n)/k` is exposed, the coefficient becomes modulus-dependent and falls outside the usual one-sequence AP/large-sieve interfaces.  In the optimistic generic logarithmic ledger, moving semiprime sparsity from the modulus family into one `L2` coefficient loses a square root of that sparsity; the unavoidable `log d` spends the remaining logarithm.  So pure `k`-modulus Cauchy is not an escape.

**Second: using both orientations simultaneously before Cauchy reveals a genuine cancellation that the one-orientation ledger misses.**  Whenever both complementary factors themselves lie in the Route006 high/root band, the ordered terms `(k,d)` and `(d,k)` are both present and may be paired.  Their exact coefficient is

\[
\boxed{
-\mu(d)\log d-\mu(k)\log k.
}
\tag{2}
\]

For squarefree `m=kd` this gives the parity dichotomy

\[
\boxed{
\Omega(m)\ \text{odd}
\quad\Longrightarrow\quad
\mu(d)\log(k/d),
}
\tag{3}
\]

while

\[
\boxed{
\Omega(m)\ \text{even}
\quad\Longrightarrow\quad
-\mu(d)\log(kd).
}
\tag{4}
\]

So **odd total complement parity gets a real derivative-log cancellation**.  In a common dyadic root cell, `|log(k/d)|<=log 2`; over the full polylogarithmic mutual root band it is only `O_L(log log N)`, compared with the original `~(1/2)log N`.  In particular, a balanced-semiprime high divisor `d=pr` paired with a prime complementary factor `k` changes the dangerous `-log d` coefficient to `log(k/d)`.

This is not a proof of Goldbach.  It does not work outside the mutual-high region; it is a physical-term identity rather than a pointwise identity for each centered discrepancy; and **even total complement parity is the exact first survivor**, retaining a full `log(kd)` derivative.  At best, in a comparable root cell the cancellation can remove the one derivative logarithm that caused Route026's `x/log x` weighted scale, bringing that odd-parity cell to the critical `x/log^2 x` scale rather than automatically to a little-o.  The same-parity sector and Route051's independent F4 pair-energy cost remain open.

The final classification is therefore:

- `k`-as-modulus **alone**: analytically no better, and under current black boxes usually worse;
- `d`-as-modulus alone: better matched to current structured-modulus theorems but still hits Route026/027/051 barriers;
- **transpose-pairing both orientations before absolute values**: a genuine new exact root-band gain on odd complement parity;
- first stable survivor: even total complement parity, plus the need for a centered/pre-Cauchy theorem that preserves the transpose pairing;
- Goldbach conjecture: open.

---

## 1. Exact triangular physical form

Use Route006 with

\[
\alpha=\frac{\sqrt N}{(\log N)^L},
\qquad
K=\frac{N-1}{\alpha}\asymp\sqrt N(\log N)^L.
\]

On a dyadic `k` block the physical part is

\[
\sum_{k\sim H}\mu(k)
\sum_{\substack{n<N-\alpha k\\n\equiv N\pmod k}}
\Lambda(n)\mu(N-n)\log\frac{k}{N-n}.
\tag{5}
\]

Put

\[
m=N-n=kd.
\]

The moving endpoint is exactly `d>alpha`.  The identity

\[
\mu(k)\mu(kd)=\mu(d)\mu^2(kd)
\tag{6}
\]

holds for all positive `k,d`: if `kd` is nonsquarefree both sides vanish; otherwise multiplicativity applies.  Also

\[
\log(k/(kd))=-\log d.
\]

Therefore

\[
\boxed{
P_H=-\sum_{k\sim H}\sum_{\substack{d>\alpha\\kd<N}}
\mu(d)\mu^2(kd)(\log d)\Lambda(N-kd).
}
\tag{7}
\]

Switching the finite sums gives Route011's form

\[
\boxed{
P_H=-\sum_{d>\alpha}\mu(d)\log d
\sum_{\substack{k\sim H\\kd<N}}
\mu^2(kd)\Lambda(N-dk).
}
\tag{8}
\]

Thus **simple orientation reversal is an exact reindexing**.  The parity sign and derivative remain on `d`.

The block mean is different: there is no divisor relation in its `1/phi(k)` term.  In the root-adjacent range its complete dyadic contribution is already super-logarithmically small by the Huang--Li initial-sum/zero-free-region argument audited in Route011.  This distinction becomes important when the reciprocal pairing is introduced below.

---

## 2. Why a pure character large sieve over `k` does not help

Before opening `d`, write

\[
a_N(n)=\Lambda(n)\mu(N-n),
\qquad
b_N(n)=\Lambda(n)\mu(N-n)\log(N-n).
\]

Then `log(k/(N-n))=log k-log(N-n)`.  For `(k,N)=1`, character orthogonality gives schematically, after the standard noncoprime prime-power correction,

\[
D_k=\frac1{\varphi(k)}\sum_{\chi\ne\chi_0}\overline\chi(N)
\left(
\log k\sum_{n<Y_k}a_N(n)\chi(n)
-
\sum_{n<Y_k}b_N(n)\chi(n)
\right)+\text{local correction},
\tag{9}
\]

where `Y_k=N-alpha k`.

This is a legal generic large-sieve shape, but `k~sqrt x` is a dense modulus family.  The reflected Möbius factor does not make the coefficient quadratically sparse:

\[
\sum_{n\ll x}|a_N(n)|^2
\le \sum_{n\ll x}\Lambda(n)^2
\ll x\log x,
\]

and `b_N` is logarithmically larger.  Cauchy also turns `|mu(k)|` into 1.  Hence ordinary root-scale character technology stays at the no-saving endpoint.

Trying instead to expose balanced-semiprime

\[
d=\frac{N-n}{k}=pr
\]

produces the coefficient

\[
\boxed{
1_{(N-n)/k\in\mathcal S}\,
\mu((N-n)/k)\log((N-n)/k),
}
\tag{10}
\]

which depends jointly on the summation integer and the modulus `k`.  It is not the single coefficient sequence required by the standard character large sieve or the audited Maynard/Lichtman AP propositions.  Parametrizing `n=N-kd` makes the congruence automatic and returns to the product equation (7), not to a conventional AP theorem.

So pure `k` orientation faces a precise fork:

1. keep an admissible `k`-independent reflected coefficient and lose semiprime modulus sparsity; or
2. expose the useful `d` anatomy and create a modulus-dependent quotient coefficient.

This is the first black-box interface mismatch of the naive `k`-modulus strategy.

---

## 3. Generic log ledger before reciprocal pairing

Let `Q~x^(1/2)` and write `L_Q=log Q`.

### 3.1 Balanced semiprime `d` as modulus

There are `~Q/L_Q^2` balanced semiprime moduli and `~Q^2/L_Q^2` primitive characters in total.  Grant an ideal true-family-size quadratic large sieve.  Route026's normalized `2+3` Cauchy calculation then gives

\[
\text{unweighted discrepancy}\ll x/L_Q^2.
\]

The exact derivative `log d~L_Q` makes the weighted layer

\[
\boxed{x/L_Q.}
\tag{11}
\]

Route027 shows that a generic quadratic constant cannot save a third logarithm beyond true family size.

### 3.2 Dense `k` as modulus and semiprime `d` as a coefficient

Even unrealistically pretend (10) decouples into one ordinary `d` coefficient.  Semiprime support density `L_Q^-2` yields only

\[
\|1_{d\in\mathcal S}\|_2\asymp\sqrt Q/L_Q.
\]

After restoring the derivative,

\[
\|(\log d)1_{d\in\mathcal S}\|_2\asymp\sqrt Q.
\tag{12}
\]

Thus the entire coefficient sparsity is spent by `log d`, while the dense `k` family has no two-log character-family saving.  The optimistic generic Cauchy ledger reverts to order

\[
\boxed{x.}
\tag{13}
\]

This establishes a genuine black-box asymmetry: **before exploiting cross-orientation cancellation, `d` is the better variable to expose as modulus.**

But (11)-(13) are not the end of the audit, because they apply Cauchy before comparing the two reciprocal orientations.

---

## 4. The reciprocal-orientation identity

The full Route006 physical domain contains the ordered pair `(k,d)` whenever

\[
k<K,\qquad d>\alpha,\qquad kd<N.
\tag{14}
\]

The reciprocal ordered pair `(d,k)` is also present exactly when

\[
d<K,\qquad k>\alpha.
\]

Therefore both occur on the **mutual-high region**

\[
\boxed{
\alpha<k<K,\qquad \alpha<d<K,\qquad kd<N.
}
\tag{15}
\]

On this region define

\[
T(k,d)=-\mu(d)\mu^2(kd)(\log d)\Lambda(N-kd).
\]

Then

\[
\boxed{
T(k,d)+T(d,k)
=-\mu^2(kd)\{\mu(d)\log d+\mu(k)\log k\}\Lambda(N-kd).
}
\tag{16}
\]

For a nonzero term `kd` is squarefree, so

\[
\mu(k)\mu(d)=\mu(kd)=(-1)^{\Omega(kd)}.
\]

This gives two exact cases.

### Odd total complement parity

If `Omega(kd)` is odd, then `mu(k)=-mu(d)` and

\[
\boxed{
T(k,d)+T(d,k)
=\mu(d)\log(k/d)\Lambda(N-kd).
}
\tag{17}
\]

The derivative has become a logarithmic **first difference**.

If `k,d` lie in the same dyadic interval `[H,2H)`,

\[
\boxed{|\log(k/d)|\le\log2.}
\tag{18}
\]

Across the entire mutual Route006 root band,

\[
|\log(k/d)|\le\log(K/\alpha)
=2L\log\log N+O(1).
\tag{19}
\]

Thus a coefficient of natural size `~log N` is reduced to `O(1)` in a same-scale transpose pair, or `O_L(log log N)` across the full polylog root band.

The canonical example is

\[
d=pr\quad(\mu(d)=+1),
\qquad k=\ell\text{ prime}\quad(\mu(k)=-1),
\]

for which

\[
-\log(pr)+\log\ell
=\log(\ell/(pr)).
\]

### Even total complement parity

If `Omega(kd)` is even, then `mu(k)=mu(d)` and

\[
\boxed{
T(k,d)+T(d,k)
=-\mu(d)\log(kd)\Lambda(N-kd).
}
\tag{20}
\]

There is **no** derivative cancellation.  For balanced semiprime `d` and balanced semiprime `k`, the pair is simply `-log(kd)` times the prime weight.

Equations (17) and (20) are the cleanest outcome of G74.  The dual-modulus idea does not erase the parity barrier; it sharpens it into an exact odd/even reciprocal-pair dichotomy.

---

## 5. What the reciprocal gain buys in the Route026 ledger

The Route026 deficit came from

\[
\underbrace{x/L_Q^2}_{\text{ideal unweighted semiprime-family bound}}
\times
\underbrace{L_Q}_{\log d}
=
 x/L_Q.
\]

On a same-scale odd-parity reciprocal pair, (18) replaces the derivative factor `L_Q` by `O(1)`.  At the scaling level this becomes

\[
\boxed{x/L_Q^2.}
\tag{21}
\]

Over the entire polylog root band, (19) instead gives the schematic scale

\[
\boxed{x\log\log x/L_Q^2.}
\tag{22}
\]

So the transpose pairing **really can recover the one derivative logarithm** that the one-orientation Route026 calculation loses.  This is not the same as moving semiprime sparsity into an `L2` coefficient; it is a pre-Cauchy cancellation between two already-existing ordered physical terms.

Hostile limitation: (21) is only the critical endpoint.  The universal Route007/010 witness scale is itself `x/log^2x`; an `O(x/log^2x)` bound is not automatically enough to prove the required little-o or beat the one-sided constant.  Equation (22) is larger by `log log x`.  Additional structure, sign, a strict constant, or a genuine little-o theorem is still needed.

Most importantly, the even-parity sector (20) keeps the full derivative.  Thus the reciprocal identity removes the *odd-parity derivative deficit* but does not uniformly remove the balanced-semiprime family-size barrier.

---

## 6. Why this does not contradict Route018 / FI neutralization

### Route018

Route018 constructs unique-shell examples with `k~N^eta` and `d~N^(1-eta)` for `eta<1/2`.  In such a power-asymmetric situation `d` is generally larger than `K~sqrt N polylog`, so `(d,k)` is **not** another Route006 ordered term.  The reciprocal cancellation requires (15), hence does not touch those examples.

This reconciles the two facts:

- no same-shell/same-`m` algebraic cancellation exists at arbitrary sub-root powers;
- a cross-orientation cancellation does exist in the mutual root band where both complementary factors qualify as Route006 moduli.

### Friedlander--Iwaniec neutralization

Route019 remains correct.  For one ordered term,

\[
\mu(k)\mu(kd)=\mu(d)\mu^2(kd),
\]

so `mu(k)` is not a free FI inner phase.  The new gain comes from adding the **separate reciprocal ordered term**, whose parity sign is `mu(k)` because its high divisor is now `k`.  It is a two-orientation symmetry, not recovery of a phase inside one term.

Thus any method that Cauchy-squares each orientation separately loses (17).  The cancellation must be organized first.

---

## 7. Centering and dyadic localization: the first interface mismatch for the genuine gain

Equation (17) is an exact identity for the **physical divisor part**.  It is not a pointwise identity for each centered Route006 discrepancy

\[
D_k=\text{physical progression}-\frac1{\phi(k)}\text{mean}.
\]

The mean term is present for all integers below the moving endpoint, not only when `k|(N-n)`, so there is no complementary divisor `d=(N-n)/k` to swap pointwise.

This is the first structural mismatch when trying to transport the reciprocal gain into an existing centered-AP theorem.

There is an important repair at the aggregate level.  In the root-adjacent range the **whole unpartitioned block mean** is already `O_A(N/log^A N)` by the Route011/Huang--Li zero-free-region initial-sum calculation.  Therefore a legitimate future architecture can:

1. remove the complete root-band mean without factorization-sensitive slicing;
2. symmetrize the physical mutual-high region under `(k,d)<->(d,k)`;
3. only then apply parity/factor-scale decompositions and analytic estimates.

What is not legitimate is to impose a semiprime/prime parity selector on the mean and silently inherit the same mean estimate.

Dyadic localization has a second issue.  If `k,d` are in the same dyadic block, (18) is an internal cancellation.  If they lie in different root blocks, the cancellation is between the transpose cells `(H,D)` and `(D,H)`.  A one-dimensional `k`-block triangle inequality destroys it.  Since the root band spans only `O_L(log log N)` dyadic scales, a symmetric two-dimensional organization is feasible in principle, but no cited black-box theorem is already stated in this transpose-paired form.

Hence the first theorem-interface mismatch for the **actual new gain** is not character orthogonality itself; it is preserving the physical transpose pairing through centering and modulus averaging without taking absolute values orientation-by-orientation.

---

## 8. HB `Omega(R)=4` survivor after the dual audit

Perform Route038's order-5 cross-`j` cancellation on the prime-side variable before labeled localization.  For the first `t=2`, `Omega(R)=4` survivor write

\[
n=AR.
\]

The complement-side physical equation is

\[
\boxed{AR+kd=N.}
\tag{23}
\]

The HB coefficient on `A,R` is external to the complementary-divisor involution.  Therefore, on the mutual-high complement region, the same `(k,d)<->(d,k)` pairing applies **without identifying** prime-side HB factors with complement-side factors.

- if `Omega(kd)` is odd, the Route006 derivative becomes `log(k/d)`;
- if `Omega(kd)` is even, it stays a full `log(kd)`.

After

\[
-\mu(d)\log d=(\Lambda*\mu)(d),
\]

one may write `d=pb`, giving the fixed-target equation

\[
AR+p b k=N.
\tag{24}
\]

But if the odd/even reciprocal cancellation is to be retained, one must not Cauchy this orientation independently of the swapped equation.  Existing Route050's binary Möbius-kernel target remains the right orientation-neutral endpoint for the surviving even-parity and non-mutual sectors.

The `Omega(R)=4` in Route038 is on the **prime-side residual** and is logically distinct from the parity `Omega(kd)` of the complement product.  G74 does not conflate these two counts.

---

## 9. Stable tail after the dual audit

G63 verified that the pure stable tail can be recombined first to

\[
-\Lambda*H^{*3}
\]

while keeping Route006 external weights.  Thus the complement-side reciprocal pairing commutes with the stable-tail algebra: the two reciprocal terms have the same prime-side integer `n=N-kd` and therefore the same compressed coefficient.

A pure `k`-AP application of Maynard `Triple` still fails on the coupled reflected factor

\[
\mu(N-n)\log\frac{k}{N-n},
\]

as G63 audited.  The reciprocal physical reorganization is a way of avoiding a premature attempt to put that coupled factor into `Triple`; it does **not** make `Triple` itself accept it.

After physical symmetrization, odd complement parity gets the small log-ratio weight, while even complement parity retains a derivative-sized coefficient.  The long-`Lambda` theorem-interface survivor of G63 and the stable-tail/Goldbach circularity of Route049 therefore remain relevant.

---

## 10. Route051 F4 pair-energy barrier is not automatically removed

Route051's coarse root F4 obstruction comes from the multiplicative energy of the **localized pair coefficients**:

\[
E(P)\asymp P^2\log P,
\]

with an additional distinguished logarithmic factor inside the F4 coefficient.  That is a different source of logarithmic loss from the complement-side derivative `log d` isolated in Route026.

The reciprocal identity (17) can reduce the Route006 complement derivative on odd `Omega(kd)`, but it does not make the F4 pair multiplicative energy diagonal and does not eliminate the prime-side distinguished logarithm.  Therefore Route051's conclusion survives: a coarse `2+2 -> Cauchy -> quadratic large sieve` architecture still has no automatic missing-log gain.  Fine-cell square-function, four-variable dispersion, or another pre-Cauchy mechanism is still required.

This distinction prevents a false double counting of the one logarithm saved by (17).

---

## 11. Which orientation is analytically weaker?

There is no single unconditional ordering unless the analytic architecture is specified.

### One orientation at a time, current black boxes

`d`-as-modulus is strictly better matched to known structured-modulus technology.  It exposes balanced semiprime sparsity in the character family and reaches the Route026 `x/log x` weighted ledger before failing.  Pure `k`-as-modulus either loses that sparsity or turns it into the modulus-dependent quotient coefficient (10), and its optimistic generic ledger is order `x`.

So:

\[
\boxed{
\text{current one-orientation black boxes: }d\text{-modulus reaches farther.}
}
\tag{25}
\]

### Both orientations retained before Cauchy

Neither one dominates, because their **sum contains extra cancellation**.  On mutual-high odd complement parity, the transpose pair improves the derivative from `log N` to a log ratio.  This gain is invisible to any proof that applies triangle inequality or quadratic norms separately to the two orientations.

Thus the right parent-facing conclusion is not “choose `k` instead of `d`.”  It is:

\[
\boxed{
\text{keep the }(k,d)\leftrightarrow(d,k)\text{ symmetry until after parity pairing.}
}
\tag{26}
\]

The first stable complement-parity survivor is even `Omega(kd)`.

---

## 12. Weakest genuinely new theorem interface

After the exact algebra, a useful new input should be stated on a **symmetrized physical root form**, not as another generic `k` large sieve.

One sufficient local shape would control transpose-paired cells

\[
(H,D)\cup(D,H),
\]

with coefficient (16), subtract the complete unfiltered Route011 mean separately, and prove enough cancellation that

- the odd-parity log-ratio sector is `o(N/log^2N)` or has a sufficiently small one-sided constant after factor-scale aggregation;
- the even-parity sector is controlled by an additional parity-breaking mechanism rather than by family size alone.

At the HB survivor level the same input becomes a fixed-target two-product estimate for

\[
AR+kd=N
\]

that keeps the reciprocal complement pair intact before Cauchy, or equivalently a refinement of Route050's binary Möbius kernel that exposes its `k<->d` involution.

No audited current theorem supplies this full centered/transposed estimate.

---

## 13. Classification

| Claim | G74 verdict |
|---|---|
| Exact Route006 physical term can be written with `k` as nominal modulus | **verified** |
| `mu(k)` is a free phase inside one opened physical term | **refuted**; exact FI neutralization |
| Simple `k`-first versus `d`-first summation order changes the sum | **refuted** |
| Pure dense-`k` character large sieve exploits balanced-semiprime `d` family sparsity | **no** |
| Exposing `d=(N-n)/k` gives an ordinary modulus-independent coefficient | **refuted** |
| Generic one-orientation `d` ledger after `log d` | **`x/log x`** under ideal true-family-size LS |
| Optimistic generic one-orientation `k` ledger after moving semiprime `d` into one `L2` coefficient | **`x`** |
| Both reciprocal ordered terms exist everywhere | **no**; only mutual-high `alpha<k,d<K` |
| Reciprocal pair coefficient is `-mu(d)log d-mu(k)log k` | **verified exact** |
| Odd `Omega(kd)` reciprocal pair reduces to a log ratio | **verified exact** |
| Same-dyadic odd-parity pair has coefficient `O(1)` | **verified (`<=log 2`)** |
| Full mutual-root odd-parity pair has coefficient `O_L(log log N)` | **verified** |
| Even `Omega(kd)` reciprocal pair removes the derivative | **refuted**; it is `+-log(kd)` |
| Opposite-parity pairing can recover Route026's missing derivative log at cell scaling | **yes, to the critical endpoint** |
| That endpoint alone proves the required little-o / Goldbach | **no** |
| Route018 unique-shell obstruction is contradicted | **no**; its asymmetric powers lie outside reciprocal domain |
| Centered mean has the same pointwise divisor involution | **refuted** |
| Whole root-adjacent mean can be removed before physical pairing | **yes, by audited Route011 mean estimate** |
| Standard one-dimensional dyadic block absolute values preserve cross-block reciprocal cancellation | **no** |
| HB prime-side `Omega(R)=4` equals complement `Omega(kd)=4` | **refuted; distinct variables** |
| Reciprocal complement pairing automatically resolves Route051 F4 pair energy | **no** |
| Best current strategy is simply “use `k` instead of `d`” | **refuted** |
| Best dual-orientation lesson | **preserve `(k,d)<->(d,k)` symmetry pre-Cauchy; odd parity gains, even parity survives** |
| Goldbach conjecture | **open** |

---

## 14. Reproducibility and scope

All child-created artifacts are under `outputs/G74`:

- `TRACE.md` — chronological hostile audit, including the final correction from mere switching to reciprocal pairing;
- `dual_orientation_probe.py` — dependency-free exact checks;
- `dual_orientation_probe.txt` — captured successful output;
- `RESULT.md` — this final self-contained result.

The probe verifies:

1. `mu(k)mu(kd)=mu(d)mu^2(kd)` on a finite box;
2. equality of the raw triangular, neutralized `(k,d)`, and switched `d`-first sums on several finite examples;
3. the reciprocal parity formulas (17) and (20);
4. the same-dyadic `log 2` bound for opposite parity;
5. the exact mutual-high criterion for both orientations to be present.

All assertions pass.  These finite checks validate implementation/algebra only; they are not evidence for an asymptotic theorem.

No Lean/lake command was run.  No push was performed.
