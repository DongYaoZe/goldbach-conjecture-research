# G628 RESULT — the missing log is an affine-E2 centered-covariance theorem

Date: 2026-08-31
Task: `G628 — Direct U1 prime-residual equality attack for the missing extra fixed logarithm`
Status: **completed research child; outcome (b): no source-legal extra fixed logarithm found**
Goldbach: **OPEN**

## Executive conclusion

The repaired Route276 prime-residual equality component remains genuinely borderline.  I did **not** find a source-legal mechanism that improves

\[
\mathcal E_{\rm raw}^{pr,cent}
\ll Q_0P(\log N)^{-4}(\log\log N)^{O(1)}
\]

by a fixed additional factor `(log N)^(-delta)` before the compulsory Route125 logarithmic lift.

What G628 adds is a sharper structural localization of the missing theorem.

On the nonzero-shift prime-residual support put

\[
q_i=r_ip_i,
\qquad r_i\asymp R\text{ prime},
\qquad p_i\asymp G\text{ prime},
\]

with

\[
Q_0=N^{1/2},\quad P=N^\beta,\quad H=N^{\beta-1/2},
\quad R=H^2=N^{2\beta-1},\quad G=N^{3/2-2\beta},
\]

\[
RG=Q_0,\qquad HRG=P,
\qquad 9/16<\beta<7/12.
\]

The live centered incidence is

\[
\boxed{h_2q_1-h_1q_2=kn,\qquad n\asymp P\text{ prime},\quad 0<|k|\ll1.}
\tag{1}
\]

Route258/G597 gives `r_1!=r_2`, `(r_1,r_2)=1`, `p_1!=p_2`, and `(h_1,h_2)|k`.  Since `G/R` is a fixed positive power of `N`, the `r` and `p` prime boxes are disjoint.  Hence

\[
\boxed{(q_1,q_2)=1.}
\tag{2}
\]

This yields the new exact **h-fibre rigidity lemma**:

> For fixed `q_1,q_2,n,k` satisfying (1)--(2), and for every fixed `B`, the material box
> \[
> |h_i|\le H(\log N)^B
> \]
> contains at most one solution `(h_1,h_2)` for all sufficiently large `N`.

Indeed, differences of two solutions satisfy

\[
q_1\Delta h_2=q_2\Delta h_1,
\]

so, by coprimality,

\[
(\Delta h_1,\Delta h_2)=(q_1t,q_2t).
\]

But `q_i\asymp Q_0`, while

\[
\frac{H(\log N)^B}{Q_0}
=N^{\beta-1}(\log N)^B=o(1).
\]

Thus **there is no long h progression left after the outer semiprimes are fixed**.  Ordinary BDH/Poisson/large-sieve averaging in `h` cannot manufacture the missing logarithm in that order.

Reversing the order does not land in a known additive-shift theorem.  Put

\[
e=(h_1,h_2)\mid k,\qquad h_i=e a_i,\qquad (a_1,a_2)=1.
\]

Then (1) is

\[
\boxed{a_2q_1-a_1q_2=(k/e)n.}
\tag{3}
\]

Thus the surviving problem is a correlation of two **restricted E2 numbers** `q_i=r_i p_i` on two affine linear forms with growing slopes `a_1,a_2`.  The equal-slope case is actually empty on the nonzero bounded-shift packet: if `a_1=a_2`, coprimality forces `a_1=a_2=+/-1`, hence `|h_1|=|h_2|=e<=|k|=O(1)`, while (1) would require an `O(Q_0)` left side to equal an `asymp P=H Q_0` right side.

Consequently every live nonzero-shift tuple is an **unequal-slope affine-E2 correlation**.  This is the exact theorem interface.

## Why the four candidate mechanisms do not supply the fifth logarithm

### 1. Dispersion across h

The h-fibre rigidity lemma rules out a long one-dimensional h progression after `q_1,q_2` are frozen.

The two phases are also exactly critical rather than rapidly oscillatory.  The Archimedean reciprocity phase has frequency

\[
\frac{N}{q n}\asymp\frac{N}{Q_0P}=\frac1H,
\]

so an h-interval of length `H` contains only `O(1)` oscillations.  For the modular phase, G562's exact Poisson reversal identifies the residue

\[
b\equiv N\bar q\pmod n,
\qquad b\asymp Q_0,
\]

and reconstructs `qb+nf=N`; therefore

\[
H\frac b n\asymp H\frac{Q_0}{P}=1.
\]

Poisson in h is an exact reassembly of the physical packet, not a free logarithmic gain.

### 2. Prime-pair / E2 centered covariance

This is the only genuinely promising remaining mechanism, but it is a new theorem.

Coefficient-blindly, one physical restricted-E2 copy has natural mass

\[
H\cdot\frac{R}{L}\cdot\frac{G}{L}
=\frac{P}{L^2},
\qquad L=\log N.
\]

The uniform character prediction for two copies modulo `n\asymp P` is therefore on the same scale

\[
\frac{(P/L^2)^2}{P}=\frac{P}{L^4}
\]

as the Route276/G597 nonzero-shift Selberg upper bound.  Hence the desired extra `L^{-delta}` is exactly a **relative covariance cancellation** between the actual affine-E2 incidence and its principal/uniform prediction.  It is not another prime-density factor.

Natalie Evans' `Correlations of Almost Primes` proves Hardy--Littlewood-type asymptotics for E2 correlations on average over additive shifts `m,m+h`.  This is strong evidence that E2 covariance can be tractable after suitable shift averaging, but it does not attach here: G628 keeps one fixed adversarial Goldbach target `N`, and every live nonzero tuple has the unequal-slope form (3), not a same-slope additive translate.  I found no cited/current theorem giving the required uniform fixed-target affine version.

### 3. Selberg / large-sieve refinement

The four existing logarithms are already completely accounted for:

- the dimension-two Selberg upper sieve for the two giant-prime linear forms gives `L^{-2}`;
- the two energy copies of the physical prime residual `r` give another `L^{-2}`.

Retuning a positive coefficient-blind Selberg upper sieve can improve constants/local singular factors, but there is no fifth independent primality condition.  A fixed extra logarithm would have to come from a signed/centered covariance statement, not from recounting the same four prime conditions.

The separate-character loophole also fails as a free mechanism.  For prime conductor `n\asymp P`, both `R` and `G` are `<n`.  For arbitrary coefficients `a_p`, exact character orthogonality gives

\[
\boxed{
\frac1{n-1}\sum_{\chi\bmod n}
\left|\sum_{p\asymp G}a_p\chi(p)\right|^2
=\sum_{p\asymp G}|a_p|^2,
}
\tag{4}
\]

because `p_1\equiv p_2 (mod n)` forces `p_1=p_2`; the same identity holds for the `r`-prime polynomial.  Thus positive character L2 mass is exactly diagonal.  Pointwise cancellation for some characters cannot by itself lower the total positive second moment.  Moreover the actual inherited coefficient `w_n(h,r,p)` is joint and is not legally replaced by a product of three independent arrays.

The normalized Gauss/root-number factor has modulus one on the nonprincipal prime-modulus characters, and `mu(r)=-1` is constant on the physical prime-residual component.  Neither supplies a signed saving after positivity.

### 4. Joint zero-shift Gram before positivity

On the prime-residual component the full proportional `k=0` family collapses to the literal diagonal; this is a real simplification and must be compensated exactly.

It is not the missing logarithm.  Principal-character centering alone leaves the diagonal with factor `1-1/(n-1)`, so geometric diagonal compensation is separately necessary.  Once that deterministic diagonal is removed, the live family is precisely the nonzero unequal-slope covariance (1)--(3), still of raw `L^{-4}` scale.

If the physical implementation does not remove the diagonal exactly, G605's separate requirement remains:

\[
\mathcal E_{0,err}
=o\!\left(\frac{Q_0P}{L^4M_{eq}(N)^2}\right).
\]

No diagonal bookkeeping may be counted again as a nonzero-shift saving.

## The exact no-free-lunch geometry

The failure is a **length/covariance complementarity**.

- Freeze `q_1,q_2`: the h fibre has cardinality at most one.
- Freeze `h_1,h_2`: one gets a long affine parameter, but the arithmetic condition is that two unequal growing linear forms simultaneously take restricted-E2 values.
- Freeze the residual primes: the long parameter supports the two giant primes, but the residual sign is already constant.
- Pass to a positive character/large-sieve norm: the individual prime-polynomial L2 masses are exact diagonals and the only potentially useful negative term is the principal/uniform covariance subtraction.

Thus every legal order places the available length and the available centered cancellation in different coordinates.  No standard one-variable theorem supplies the extra fixed logarithm.

This is a no-free-lunch statement for the four attempted architectures, not an impossibility theorem for all future methods.

## Minimal new theorem that would suffice

The literal inherited target is still the cleanest sufficient statement.  For some fixed `delta>0`, on every fixed normalized compact U1 equality cell, after exact principal/uniform centering and exact prime-residual zero-shift diagonal compensation, prove

\[
\boxed{
\mathcal E_{\rm raw}^{pr,cent}
\ll Q_0P(\log N)^{-4-\delta},
}
\tag{5}
\]

with the exact physical one-count coefficient, both residual-prime constraints, both giant-prime forms, the actual smooth `c_h/Gamma` weights, the normalized root-number phase, fixed adversarial `N`, and bounded nonzero `k` retained.

Then the Route125 lift gives

\[
|\mathcal U_{pr}|
\ll N(\log N)^{-1-\delta/2+o(1)}
=o(N/\log N)
\]

on one optimally normalized cell.  With additional linear restoration mass `M_eq(N)` and the inherited iterated-log loss `ell(N)`, use Route276/G605's exact condition

\[
\frac{S(N)}{\ell(N)M_{eq}(N)^2}\to\infty.
\]

A more diagnostic name for (5) is:

> **fixed-target unequal-slope restricted-E2 covariance theorem.**  Uniformly for the U1 equality scales and actual growing coprime slopes arising from `(h_1,h_2)`, show that the centered correlation of the two restricted semiprime forms in (3) beats its natural `P/L^4` scale by a fixed logarithm, without averaging the Goldbach target.

This is strictly more specific than a general Hardy--Littlewood theorem and exactly matches the surviving anatomy.

## Final classification

| Item | G628 status |
|---|---|
| Route276 raw prime-residual energy `Q0 P L^-4 ell` | inherited hostile-certified borderline interface |
| `mu(r)` supplies another sign | **NO; constant -1** |
| nonzero prime-residual `q_1,q_2` coprime | **PROVED from inherited distinctness + scale separation** |
| fixed-`q_1,q_2,n,k` material h fibre has at most one point | **NEW PROVED LEMMA** |
| reverse order gives unequal-slope restricted-E2 affine forms | **NEW PROVED REFORMULATION** |
| equal-slope nonzero-shift branch | **EMPTY for large N** |
| Archimedean/modular h phases automatically save a log | **NO; both critical O(1)-oscillation scales** |
| positive Selberg recount gives a fifth log | **NO in this architecture; four prime-density logs already exhausted** |
| separate positive character L2 supplies a log | **NO; exact diagonal identity (4)** |
| exact zero-shift diagonal compensation | **NECESSARY; inherited structural PASS** |
| zero-shift treatment alone improves nonzero energy | **NO** |
| Evans additive-shift E2 theorem directly applies | **NO; almost-all additive shifts / same-slope geometry mismatch** |
| source-legal fixed `L^-delta` improvement found | **NONE** |
| minimal missing theorem | **fixed-target unequal-slope restricted-E2 centered covariance (5)** |
| Goldbach conjecture | **OPEN** |

Full derivations, source ledger, and diagnostic finite checks are in `outputs/G628/TRACE.md` and `outputs/G628/checker.py`.
