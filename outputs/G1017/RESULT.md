# G1017 RESULT — M1 low-shell four-structure local-density covariance

Date: 2026-09-01
Durable session: `s_1c6ab1217c73345b1e2c8136`

## Verdict

**TWO FURTHER FIXED-POWER COMPONENT REDUCTIONS + EXACT LOCAL-DENSITY RESONANCE NORMAL FORM. NO FIXED LOG/POWER FOR THE PRINCIPAL FOUR-STRUCTURE CORE.**

Start from frozen G956 on one fixed adversarial sufficiently large even target `N`. On the favorable small-shell M1 sector the hard survivor is

\[
\mathcal S_{\rm loc}
=\sum_X \frac{\varphi(C_X)}{C_X}\,F_X,
\tag{1017.1}
\]

where

\[
F_X:=\Omega_X\,
\mu(q_X)\mu(q_X+a_X\Delta_X)
\beta_K^\circ(b_X)
\overline{\beta_K^\circ(b_X+r_X\Delta_X)},
\tag{1017.2}
\]

and

\[
a_Xb_X-q_Xr_X=N_0.
\tag{1017.3}
\]

`Omega_X` retains the exact common one-count selector, the G843 coherent scalar normalization, the common-quotient/circle weights, all smooth/gcd/separation localizers, and every kappa/root-number or other sign still legally live at this chronology. Neither physical Möbius factor nor either true centered-semiprime coefficient is normed away anywhere in the reductions below.

G1017 proves three precise facts.

### 1. Exact divisor-resonance normal form

For every `Y>=2`, define

\[
\mathcal M_d:=\sum_{X:\ d\mid C_X}F_X.
\tag{1017.4}
\]

Then exact Euler expansion gives

\[
\boxed{
\mathcal S_{\rm loc}
=
\sum_{d<Y}\frac{\mu(d)}d\,\mathcal M_d
+\mathcal R_Y,
}
\tag{1017.5}
\]

with

\[
\mathcal R_Y
=
\sum_XF_X
\sum_{\substack{d\mid C_X\\ d\ge Y}}
\frac{\mu(d)}d.
\tag{1017.6}
\]

For `Y=K^eta`, frozen G956's pointwise reciprocal-divisor tail gives

\[
\boxed{
|\mathcal R_{K^\eta}|
\ll ARK^{2-\eta+o(1)}.
}
\tag{1017.7}
\]

Thus the positive local density may be viewed, up to an already legal fixed-power error, as a coherent signed linear combination of **divisibility-conditioned copies of the same four-structure covariance**.

The crucial obstruction is explicit in (1017.5):

\[
\boxed{\mathcal M_1=\sum_XF_X}
\tag{1017.8}
\]

occurs with coefficient exactly `1`. Any argument that estimates the proper-divisor moments `M_d`, `d>1`, only after taking absolute values leaves this universal unweighted four-structure moment untouched. Therefore the local-density algebra cannot by itself manufacture the requested logarithmic or power saving. A gain from (1017.5) would have to be a **coherent cancellation between `M_1` and the proper divisor-conditioned four-structure moments before positivity**.

This is the M1 analogue of a principal-resonance normal form: the local factor has a nonzero constant projection.

### 2. High local-prime fluctuations are fixed-power removable

For `Z>=2` put

\[
\delta_Z(C):=
\prod_{\substack{p\mid C\\p\le Z}}
\left(1-\frac1p\right).
\tag{1017.9}
\]

The omitted Euler tail is pointwise small. Indeed, with

\[
T_Z(C)=\prod_{\substack{p\mid C\\p>Z}}
\left(1-\frac1p\right),
\]

we have

\[
0\le1-T_Z(C)
\le\sum_{\substack{p\mid C\\p>Z}}\frac1p
\le\frac{\omega(C)}Z
\le\frac{\log C}{Z\log2}.
\tag{1017.10}
\]

Since `phi(C)/C=delta_Z(C)T_Z(C)` and `0<=delta_Z(C)<=1`,

\[
\boxed{
\left|\frac{\varphi(C)}C-\delta_Z(C)\right|
\le\frac{\log C}{Z\log2}.
}
\tag{1017.11}
\]

On a compact strict M1 cell `log C=K^{o(1)}`. Hence for any fixed `theta>0`, taking `Z=K^theta` gives the legal pointwise gain

\[
\frac{\varphi(C)}C
=\delta_{K^\theta}(C)+K^{-\theta+o(1)}.
\tag{1017.12}
\]

Restoring the inherited positive physical envelope only **after** this pointwise coefficient gain yields

\[
\boxed{
\mathcal S_{\rm loc}
=
\mathcal S_{\le K^\theta}
+O\!\left(ARK^{2-\theta+o(1)}\right),
}
\tag{1017.13}
\]

where

\[
\mathcal S_{\le K^\theta}
:=\sum_X\delta_{K^\theta}(C_X)F_X.
\tag{1017.14}
\]

So every local Euler fluctuation coming from a prime divisor `p>K^theta` is already a fixed-power component. The remaining local-density difficulty is supported only on small prime divisibility of the circle product.

This does **not** close the covariance: the truncated positive factor still has the exact expansion

\[
\delta_{K^\theta}(C)
=
\sum_{\substack{d\mid C\\P^+(d)\le K^\theta}}
\frac{\mu(d)}d,
\tag{1017.15}
\]

and again contains `d=1` with coefficient `1`. In particular, if `C` has no prime factor at most `K^theta`, then `delta_{K^theta}(C)=1` exactly. This last statement is a coefficient obstruction only; G1017 does not claim that every such rough `C` occurs as a full legal physical state.

### 3. The short-shift collar stays fixed-power small after inserting the local density

Frozen G615, hostile-audited by G623, proves on the same fixed-power-critical affine M1 top geometry that for every fixed `epsilon>0`,

\[
0<|\Delta|\le K^{1-\epsilon}
\]

contributes

\[
\ll ARK^{2-\epsilon+o(1)}
\tag{1017.16}
\]

purely by exact state counting. The G956 favorable small-shell packet is a restriction of that physical affine family, and both `phi(C)/C` and `delta_{K^theta}(C)` lie in `[0,1]`. The G843 coherent scalar multiplier also has magnitude at most one in the inherited normalization. Therefore no new absolute restoration is needed and the same counting gain transfers:

\[
\boxed{
\mathcal S_{\rm loc}^{0<|\Delta|\le K^{1-\epsilon}}
\ll ARK^{2-\epsilon+o(1)}.
}
\tag{1017.17}
\]

The ordinary diagonal `Delta=0` is even smaller (`ARK^{1+o(1)}` on the same count) and is not part of the hard covariance.

Combining (1017.13) and (1017.17), for fixed `theta,epsilon>0`,

\[
\boxed{
\mathcal S_{\rm loc}
=
\mathcal S_{\rm core}(\theta,\epsilon)
+O\!\left(
ARK^{2-\min(\theta,\epsilon)+o(1)}
\right),
}
\tag{1017.18}
\]

where the exact remaining core may impose simultaneously

\[
|\Delta|>K^{1-\epsilon}
\tag{1017.19}
\]

and

\[
\frac{\varphi(C)}C
\rightsquigarrow
\delta_{K^\theta}(C).
\tag{1017.20}
\]

Thus the surviving problem is a **large-separation, low-local-prime, two-Möbius/two-centered-semiprime covariance**.

## Why scalar centering still cannot be separated termwise

The exact semiprime centering is

\[
\beta_K^\circ=\beta_K-\lambda_K.
\tag{1017.21}
\]

Therefore a pair expands as

\[
\beta_1^\circ\overline{\beta_2^\circ}
=
\beta_1\overline{\beta_2}
-\overline{\lambda_2}\beta_1
-\lambda_1\overline{\beta_2}
+\lambda_1\overline{\lambda_2}.
\tag{1017.22}
\]

The last term is the scalar affine-Möbius pair. Frozen G841 proves that a generic power-strength theorem for that raw scalar channel, with the natural dyadic uniformity, would already force fixed-power smoothed Mertens cancellation and a fixed zero-free strip for zeta. Hence a termwise positive treatment of (1017.22) is strategically wrong: it separates the candidate semiprime local main from precisely the scalar channel against which it may have to cancel.

G1017 does not claim an impossibility theorem. It says only that the successful theorem must keep the four terms of (1017.22), or an equivalent true centered-semiprime formulation, coupled until the requested gain has been extracted.

The positive factor `delta_{K^theta}(C)` does not change that conclusion. Its universal divisor mode is `1`, not a new oscillatory sign.

## No complete logarithmic saving obtained

The task explicitly asks for a fixed logarithmic or power saving for the complete local-density covariance. G1017 does **not** prove such a bound for the principal core (1017.18).

What is proved is narrower but rigorous:

1. the G956 reciprocal-divisor tail is a fixed-power error;
2. the high-prime part of the positive Euler density is independently a fixed-power error;
3. the short affine-difference collar is a fixed-power error;
4. the remaining local-density factor has an exact resonance expansion with an unavoidable universal `d=1` four-structure moment.

Frozen G563/G786/G892 source audits already show that the available logarithmic-strength affine-Möbius/short-AP inputs do not literally estimate the determinant-coupled true semiprime-weighted packet. G1017 imports no new external theorem and makes no broader literature nonexistence claim.

## Sharpest successor theorem after G1017

Fix any small constants `theta,epsilon>0`. The already-deleted pieces allow the successor to be stated only on the hard core

\[
|\Delta|>K^{1-\epsilon},
\qquad
\delta_{K^\theta}(C_X)
=
\prod_{\substack{p\mid C_X\\p\le K^\theta}}
\left(1-\frac1p\right).
\tag{1017.23}
\]

A sufficient power theorem is: for some fixed `delta>0`,

\[
\boxed{
\left|
\sum_{X:\ |\Delta_X|>K^{1-\epsilon}}
\delta_{K^\theta}(C_X)\Omega_X
\mu(q_X)\mu(q_X+a_X\Delta_X)
\beta_K^\circ(b_X)
\overline{\beta_K^\circ(b_X+r_X\Delta_X)}
\right|
\ll ARK^{2-\delta+o(1)}.
}
\tag{1017.24}
\]

A weaker genuine milestone is any fixed logarithmic saving

\[
\ll ARK^2(\log K)^{-A_0}
\tag{1017.25}
\]

for some `A_0>0`, with the gain obtained before positivity separates the four physical arithmetic structures.

Equivalently, using the resonance moments restricted to the long-shift core, one may target the single coherent combination

\[
\boxed{
\mathcal M_1^{\rm long}
+
\sum_{d>1}\frac{\mu(d)}d\mathcal M_d^{\rm long},
}
\tag{1017.26}
\]

with the divisor sum interpreted through either the exact Euler product or a certified truncation. It is **not** necessary, and is probably stronger than needed, to prove power bounds for every `M_d` separately.

The most important obstruction is `M_1^{long}`: it is the literal unweighted large-separation four-structure covariance. Local Euler manipulation does not remove it.

## External-source audit

No external theorem is used positively in a new G1017 claim.

The new positive statements are elementary Euler/divisor algebra plus deductions from frozen project estimates G956 and G615/G623. G841 is used only as a frozen internal obstruction/reduction. Therefore the primary/current-source audit condition is vacuous for the newly proved lemmas here.

No target averaging. No Lean/lake. No push. Writes are confined to `outputs/G1017`.

**M1 remains OPEN. Binary Goldbach remains OPEN.**

---

## Claim ledger

| Claim | G1017 status |
|---|---|
| G956 positive-local-density core | frozen input |
| exact resonance transform (1017.5) | **PROVED EXACT** |
| `d=1` universal four-structure moment has coefficient `1` | **PROVED EXACT** |
| G956 large reciprocal-divisor tail | frozen fixed-power input |
| high local-prime Euler tail `p>K^theta` | **PROVED fixed-power component** |
| short `Delta` collar | **frozen G615 / hostile-audited G623; transfers to G956 subpacket** |
| hard core may impose `|Delta|>K^(1-epsilon)` | **YES** |
| hard local density may be truncated to primes `<=K^theta` | **YES, fixed-power error** |
| local density alone supplies a log/power saving on the principal core | **NO** |
| separate termwise treatment of centered semiprime expansion is safe | **NO / loses possible joint cancellation** |
| fixed log saving for exact long-shift four-structure core | **OPEN** |
| fixed K-power for exact long-shift four-structure core | **OPEN** |
| non-favorable circle sectors restored | **OPEN** |
| M1 closed | **NO / OPEN** |
| Goldbach proved | **NO / OPEN** |

## Bottom line

G956 showed that the signed truncated-divisor deviation is already power-small and leaves the positive factor `phi(C)/C`. G1017 now shows that this positive factor itself has only a limited amount of useful structure.

Its high-prime Euler fluctuations can be removed by a fixed power, and the already-certified short-shift affine pairs can also be removed by a fixed power. But after these deletions the low-prime local density still contains an exact constant divisor mode. In resonance coordinates the survivor begins with

\[
\mathcal M_1^{\rm long},
\]

the genuine unweighted two-Möbius/two-centered-semiprime covariance, with coefficient exactly one. Proper divisor-conditioned moments can cancel it only if they are kept coherently with it before positivity.

So the next theorem is smaller than G956's raw statement but still genuinely new: a fixed-target, large-separation, low-local-prime **joint four-structure covariance theorem**. No local-density-only rearrangement closes that principal resonance.

\[
\boxed{\textbf{M1 OPEN. Binary Goldbach OPEN.}}
\]
