# PARENT_ROUTE_135 — complete Route125 log-lift smooth-box theorem inside the strict Bettin--Chandee polygon

Status: **HOSTILE-CERTIFIED.** Goldbach remains OPEN.

Inputs:
- Route125 off-zero theorem: G273, independently hostile-certified by G301.
- Route125 zero mode: G302, independently hostile-certified by G323/G324/G325/G326.
- G326 independently verifies that zero mode + all nonzero material frequencies + smooth Fourier tail exhaust the full transformed smooth box after all gcd/dyadic/amplitude families are restored.

Consider a central/macroscopic Route125 logarithmically lifted smooth box
\[
\mathcal S_{A,B,M,F}(N)
=-\sum_{ab+mf=N}\mu(a)(\mu*\mu)(m)
\frac{\log b\,\log f}{\log(mf)}W,
\]
with `mf>1`, both additive shares at least `N/log^C N`, and
\[
A\ge N^{1/2}(\log N)^{-B_0}.
\]
Write
\[
A=N^\alpha,\qquad M=N^\beta.
\]
The hostile-certified nonzero-frequency exponents are
\[
E_1=\frac7{10}(\alpha+\beta)+\frac14\max(\alpha,\beta)+\frac3{20},
\]
\[
E_2=\frac78(\alpha+\beta)+\frac18\max(\alpha,\beta).
\]
For every fixed-margin cell satisfying
\[
\boxed{E_1<1,\qquad E_2<1,}
\]
Bettin--Chandee gives a fixed power saving on all nonzero material frequencies after the complete gcd and coefficient ledger is restored. The large-frequency Fourier tail is arbitrary-power small by smooth integration by parts.

The zero frequency is now independently certified to satisfy, in fact,
\[
\boxed{Z^{(0)}(N)\ll_J N(\log N)^{-J}}
\]
for every fixed `J`, by G323's joint `gd` proof. G324/G325 independently certify the weaker already-sufficient G302 bound
\[
Z^{(0)}\ll_J N L^{-J}+N^{31/32+o(1)},
\]
and G326 hostile-checks the complete recombination and all endpoint/gcd/amplitude families.

Therefore
\[
\boxed{
\mathcal S_{A,B,M,F}(N)=o(N/\log N)
}
\]
for every central/macroscopic lifted smooth box lying a fixed positive distance inside the strict BC polygon.

In particular, at
\[
A\asymp N^{1/2},
\]
all such boxes are completely deleted for
\[
\boxed{M<N^{10/19-\varepsilon}.}
\]
The square-root box `A\asymp M\asymp N^{1/2}` is included; its dominant off-zero exponent is `39/40`.

## What this does not prove
This is a **complete transformed smooth-box theorem**, not a complete theorem for the entire Route111/Route118 master core. It does not cover:

1. the BC boundary itself (`E_1=1` or `E_2=1`), where the cited theorem has no logarithmic margin;
2. the large-`M` / short-`f` nonzero-frequency exterior, in particular at `A\asymp N^{1/2}`, `M\ge N^{10/19+o(1)}`;
3. tiny additive-share endpoint boxes before the separately certified Route117 endpoint deletion;
4. any assertion that every surviving affine two-Möbius box admits a Route125 lift lying inside the positive polygon.

Thus the Route125 **zero-mode obstruction is closed**. Its first live obstruction is now the off-zero Bettin--Chandee exterior.

Primary project evidence:
- `outputs/G273/RESULT.md`
- `outputs/G301/RESULT.md`
- `outputs/G302/RESULT.md`
- `outputs/G323/RESULT.md` SHA256 `fa90e7b6ee1da4c926fa105d6b1def615c88118a2802cd7c676542bc54aeaafa`
- `outputs/G324/RESULT.md`
- `outputs/G325/RESULT.md`
- `outputs/G326/RESULT.md` SHA256 `3cd8d873032e7ad50c6a0b7f2e7bf1da2f5e80b6603e1ff7162ede8de950f9bb`

Goldbach remains OPEN.
