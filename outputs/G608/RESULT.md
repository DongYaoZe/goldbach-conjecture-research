# G608 RESULT — blind certification of the H4 punctured-tau reduction

Date: 2026-08-31
Durable child: `goldbach-g608-260831`
Logical session: `s_0affac141be1673f02698e75`

## Verdict

**PASS / HOSTILE BLIND CERTIFICATION of the Route272 puncture-and-tail component. No whole-H4 closure. Goldbach OPEN.**

Before freezing `PROVISIONAL.md`, G608 did not read `outputs/G595`, Route272, or Route274. The independent derivation starts from hostile-certified Route261 and the original smooth ratio-Mellin factor-cell coordinate and proves the same component reduction as G595:

for every requested logarithmic accuracy `A`, one may choose fixed exponents `J=J(A)` and `D=D(A)` such that the complete physical heavy-H4 contribution from

\[
|\tau|\le L^{-J}
\qquad\text{and}\qquad
|\tau|>L^D,
\qquad L:=\log N,
\]

is

\[
O_A(XY L^{-A}).
\]

Therefore one smooth physical H4 factor cell reduces, up to arbitrary-log error, to the punctured band

\[
\boxed{L^{-J}\le |\tau|\le L^D.}
\tag{608.1}
\]

The proof keeps the actual `m=C-Bun`-dependent Fourier kernel inside the physical outer sum. It does **not** argue that `tau=0` is negligible merely because it is a point. The zero-twist coefficient remains the hard reflected Möbius-prime projector; only its sufficiently narrow **integrated neighborhood** is cheap.

The post-freeze comparison agrees with G595 and Route272. G608 adds one wording guardrail: a single preassigned finite `J` gives only a corresponding finite logarithmic saving. “Arbitrary-log negligible” means that `J` is chosen sufficiently large for the requested final `A`. Likewise, for the most general legal smooth-seminorm budget, the parent-safe statement chooses `D` sufficiently large for the requested `A`; no universal `D` independent of all possible seminorm growth is needed.

The middle punctured Type-II fixed-target correlation remains unresolved. G608 does not certify G595's separate Möbius-BV Type-I literature attachment; it certifies only the puncture/tail reduction assigned by G608.

---

## 1. Exact m-dependent Fourier inversion

For one legal smooth primitive factor/ratio cell, with `m=kE>0`, put

\[
z=\log(k/E),
\qquad
k=\sqrt m\,e^{z/2},
\qquad
E=\sqrt m\,e^{-z/2}.
\]

For the actual smooth localizer `W`, define for each physical `m`

\[
\Phi_m(z)
:=W\!\left(
\frac{\sqrt m e^{z/2}}K,
\frac{\sqrt m e^{-z/2}}{E_0},
\frac{e^z}{R}
\right),
\]

with unused arguments omitted. With

\[
\widehat\Phi_m(\tau)=\int_{\mathbb R}\Phi_m(z)e^{-i\tau z}\,dz,
\]

Fourier inversion gives exactly

\[
\boxed{
\mathcal P_{1,\mathrm{cell}}(m)
=
\frac1{2\pi}\int_{\mathbb R}
\widehat\Phi_m(\tau)
\mathcal P_1^{(\tau)}(m)\,d\tau,
}
\tag{608.2}
\]

where

\[
\mathcal P_1^{(\tau)}(m)
=
\sum_{kE=m}\mu(E)\log k\,(k/E)^{i\tau}.
\tag{608.3}
\]

The dependence `m -> widehat Phi_m` is retained exactly. It is never replaced by a fixed representative kernel and never pulled outside the `(u,n)` sum.

Route261's exact primitive collapse only adds the unit-modulus factor `mu(g)g^{-i tau}` and relabels the physical scales `E_0 -> E_0/g`, `R -> gR`; G586 certifies that normalized smooth seminorms are preserved. Hence the kernel estimates below remain uniform on every surviving physical row.

For standard fixed-profile smooth cells,

\[
|\widehat\Phi_m(\tau)|\ll_r(1+|\tau|)^{-r}
\tag{608.4}
\]

uniformly in admissible `m`. More generally, if

\[
\sum_{j\le r}\|\partial_z^j\Phi_m\|_1\ll L^{C_r},
\tag{608.5}
\]

then

\[
|\widehat\Phi_m(\tau)|\ll_r L^{C_r}(1+|\tau|)^{-r}.
\tag{608.6}
\]

These are elementary Fourier/integration-by-parts bounds; no new external theorem is used.

---

## 2. Full physical absolute mass is only logarithmically larger than XY

On a surviving Route261 row,

\[
q=Bu=ga,
\qquad C=gc,
\qquad M=c-an,
\qquad (a,c)=1.
\]

The ratio phase has modulus one, so

\[
|\mathcal P_1^{(\tau)}(M)|
\le \sum_{E|M}\log(M/E)
\le \tau(M)\log M
\ll L\tau(M)
\tag{608.7}
\]

uniformly in real `tau`.

If `d|c-an`, then `(d,a)=1`; otherwise a prime dividing both `d` and `a` would divide `c`, contradicting `(a,c)=1`. Thus for `n` in an interval of length `Y`, divisor pairing gives

\[
\sum_{n\sim Y}\tau(c-an)
\ll
Y\log(2c)+\sqrt c.
\tag{608.8}
\]

The `sqrt(c)` term is harmless on the maintained heavy bulk. Since `B,X=N^{o(1)}`, `BXY\asymp C`, and `Y` is macroscopic,

\[
\frac{\sqrt C}{Y}
\asymp
\sqrt{\frac{BX}{Y}}
=N^{-\delta/2+o(1)}
\]

for some fixed macroscopic `delta>0`; extraction of `g` only decreases `c=C/g`.

Restoring the physical `u` family uses the original one-count structure: `g=(Bu,C)` is determined by `u`, not summed as an independent divisor family. Any retained `kappa=mu*mu` coefficient may be bounded by `tau` and averaged with only fixed logarithmic loss. Therefore, after all legal smooth/tensor/log weights are restored,

\[
\boxed{
\mathfrak A(\tau)\ll XY L^{C_*}
}
\tag{608.9}
\]

for one fixed bookkeeping exponent `C_*`, uniformly in `tau`. Möbius/kappa signs are discarded only inside this positive bound and are not reused afterward.

---

## 3. Central neighborhood: width, not pointwise cancellation

Let

\[
\varepsilon=L^{-J}.
\]

Using (608.2) with the actual kernel inside the physical sum,

\[
\begin{aligned}
|S_{|\tau|\le\varepsilon}|
&\le
\frac1{2\pi}
\int_{|\tau|\le\varepsilon}
\sum_{u,n}
|\widehat\Phi_{M(u,n)}(\tau)|
|\mathcal P_1^{(\tau)}(M(u,n))|\,d\tau\\
&\ll
XY L^{C_*+C_0}\varepsilon,
\end{aligned}
\tag{608.10}
\]

where `C_0` bounds the zero-order legal smooth seminorm. Hence

\[
\boxed{
S_{|\tau|\le L^{-J}}
\ll XY L^{-J+C_*+C_0}.
}
\tag{608.11}
\]

Given `A`, choose

\[
J>A+C_*+C_0+2.
\]

Then

\[
\boxed{
S_{|\tau|\le L^{-J(A)}}=O_A(XY L^{-A}).
}
\tag{608.12}
\]

This proves an **integrated puncture**, not a pointwise theorem. In particular

\[
\mathcal P_1^{(0)}(M)=\Lambda(M)
\]

may remain as hard as before. G567's ordinary centered density has a removable continuous `tau=0` limit, so subtracting that center introduces no nonintegrable singularity; nevertheless (608.12) already follows from the raw coefficient bound and does not need pointwise cancellation in the center.

A useful quantifier warning is:

> fixed `J` => one fixed logarithmic gain; for arbitrary requested `A`, choose `J=J(A)`.

---

## 4. Far tail: remove it before invoking Route261 tau-uniform recentering

Route261's global recentering is stated only for `|tau|<=L^D`. Therefore the region outside that band must be removed from the **original physical Fourier inversion**, not by extrapolating Route261 beyond its hypotheses.

From (608.6), for any fixed `r>1`,

\[
\sup_m
\int_{|\tau|>L^D}
|\widehat\Phi_m(\tau)|\,d\tau
\ll_r
L^{C_r-D(r-1)}.
\tag{608.13}
\]

Combining with the same physical absolute ledger gives

\[
|S_{|\tau|>L^D}|
\ll_r
XY L^{C_*+C_r-D(r-1)}.
\tag{608.14}
\]

For every requested `A`, choose fixed `r>=2` and then fixed `D` sufficiently large that

\[
D(r-1)>A+C_*+C_r+2.
\]

Therefore

\[
\boxed{
S_{|\tau|>L^{D(A)}}=O_A(XY L^{-A}).
}
\tag{608.15}
\]

For standard fixed-profile cells `C_r=O_r(1)`, any preassigned positive `D` also suffices after taking `r` large; the parent-safe general statement is the weaker (608.15), which matches the legal polylogarithmic seminorm budget without assuming a growth law for `C_r`.

---

## 5. Post-freeze comparison with G595 / Route272 / Route274

Frozen blind provisional SHA-256:

`B64A68EACD73B06FD4A5FBADEBC985429E7D66B89E6F004F0FE1259B348FE543`.

Only after that freeze were the following opened:

- G595 RESULT, SHA-256 `BDBCCA9064DCA723E191B39EFB13FD87EA03E93EC53D4ED8DBCC9146A3525E06`;
- Route272, SHA-256 `ADA187B9330A1C028EBADD9DC34A767BE4C46330A0DB1B6E617CA1D70D4A7CB6`;
- Route274, SHA-256 `E3AF2B4E85B44AF08E161D70C5473B6041D1981B812741EB5ABA79F58A01F4A5`.

The comparison gives exact substantive agreement:

1. both derive the exact `m`-dependent Fourier kernel;
2. both use `|P_1^(tau)(m)|<=tau(m)log m`;
3. both use the affine divisor first moment with the `sqrt(c)` term retained;
4. both restore the physical outer family before spending the `L^{-J}` width;
5. both delete the far tail by smooth Fourier decay;
6. both conclude that only the punctured intermediate band is a necessary new theorem interface;
7. neither closes balanced H4 Type II or Goldbach.

G608 therefore supplies the independent hostile duplicate explicitly requested by Route272. The parent may promote **the puncture/tail component of Route272** from one-child candidate to hostile-certified structural reduction.

This certification does not automatically extend to every other theorem attachment in G595 or Route274.

---

## 6. Parent-safe surviving theorem

After the certified puncture/tail deletion and the already-maintained Route261 reduction, the physical H4 problem only needs a new theorem on

\[
\boxed{
L^{-J(A)}\le |\tau|\le L^{D(A)}
}
\]

with the exact fixed-target, Möbius/kappa, squarefree/gcd, localizer, and one-count structure retained.

The theorem may be pointwise in `tau`, signed after the outer `u` sum, or directly integrated against the actual `m`-dependent kernel. G608 proves none of these middle-band estimates.

### Claim ledger

| Statement | Status |
|---|---|
| exact m-dependent ratio-Mellin inversion | **proved_lemma** |
| no singular Fourier-kernel atom at tau=0 | **proved_lemma from smooth inversion** |
| affine divisor first moment including sqrt(c) | **proved_lemma** |
| sqrt(c) harmless after full H4 restoration | **proved_lemma on maintained macroscopic bulk** |
| central `|tau|<=L^-J(A)` negligible | **proved_lemma** |
| one fixed J gives arbitrary A | **NO / quantifier overstatement** |
| far `|tau|>L^D(A)` negligible | **proved_lemma** |
| Route272 puncture/tail candidate | **PASS / hostile blind-certified by G608** |
| punctured balanced Type-II theorem | **OPEN** |
| whole H4 | **OPEN** |
| Goldbach | **OPEN** |

**Goldbach remains OPEN.**
