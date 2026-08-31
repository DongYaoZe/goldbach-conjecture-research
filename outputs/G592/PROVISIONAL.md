# G592 PROVISIONAL — blind residual-gcd-one refinement on Route242

Date: 2026-08-31
Durable child: `goldbach-g592-260831`
Blind rule: written before reading `outputs/G574/RESULT.md` or `TRACE.md`.

## Provisional verdict

**PASS for the repaired prescribed-macroscopic-J statement; NO corresponding arbitrary-squarefree statement. Goldbach remains OPEN.**

Fix a compact strict beta-cell inside `9/16 < beta < 7/12`, put

\[
L=\log N,\quad \lambda=2\beta-1,\quad \nu=\frac32-2\beta,
\quad R=N^\lambda Z,\quad G=N^\nu Z^{-1},
\]
with bounded-polylogarithmic `Z`. On the hostile-certified Route242 component let

\[
r=t_1\cdots t_J,
\qquad t_j\asymp X_j=N^{\sigma_j}z_j,
\qquad \sigma_j\ge \sigma_*>0,
\]
be the prescribed deterministic one-count product of fixed `J` prime windows, with `prod X_j ~ R`.

For distinct giant primes `p_1,p_2~G`, every nontrivial
\[
(p_1-p_2,r)>1
\]
forces `t_j | p_1-p_2` for at least one selected slot `j`. Since each `t_j <= r ~ R` and throughout the compact Route242 cell
\[
R<G\quad\text{by a fixed power},
\]
Brun--Titchmarsh is source-legal modulo each `t_j`. For fixed `j`,
\[
\#\{p_1,p_2\sim G:\ p_i\text{ prime},\ p_1\equiv p_2\pmod{t_j}\}
\ll
\frac{G^2}{\phi(t_j)L^2}
\ll
G^2L^{-2}N^{-\sigma_j+o(1)}.
\]
Hence, with `J` fixed,
\[
\boxed{
\#\{p_1\ne p_2\sim G:\ (p_1-p_2,r)>1\}
\ll
G^2L^{-2}N^{-\sigma_*+o(1)}.
}
\]

The Fouvry--Shparlinski short reciprocal bound used by Irving has square-root term
\[
\tau(c)\tau((b,c))\log(2c)c^{1/2}.
\]
On this prescribed component, `tau(r)=2^J` and `tau((p_1-p_2,r))<=2^J`, fixed constants. Thus the above pair-density gain is not repaid by divisor factors. Relative to the ordinary fixed-r off-diagonal, the bad-gcd contribution gains `N^{-sigma_*+o(1)}` before Irving's internal square root, hence `N^{-sigma_*/2+o(1)}` on the logarithmically critical branch after that square root. Fixed logarithmic restoration costs cannot destroy this power.

### Numerator/source layers

Let `A=Nh != 0` be a material numerator. Irving's primary proof removes support coprimality by writing `(r,A)=u`, `r=uk`, then `(p,A/u)=v`. On the critical second branch the transformed size has the exact factor
\[
u^{-5/4}v^{-3/2}.
\]
Consequently:

- if `u>1`, then because `u` contains at least one selected macroscopic prime, `u>=N^{sigma_*+o(1)}` and that entire critical numerator-gcd branch is already fixed-power small;
- if `u=1`, all selected `t_j` remain in the residual and the Brun--Titchmarsh pair-density argument above applies unchanged;
- if the giant prime lies in the numerator gcd (`v>1`), only `O(1)` primes from a fixed-positive-power giant-prime window can divide the fixed integer `A`, so that branch is fixed-power small;
- Irving's first branch is already uniformly fixed-power below the Route242 critical exponent, so its source-level divisor losses do not create a new logarithmic obstruction.

Therefore no numerator/source layer revives a critical `(p_1-p_2,r)>1` family. After the already-known diagonal `p_1=p_2` is separately discarded, the hard Route242 Gram core may impose
\[
\boxed{(p_1-p_2,r)=1.}
\]

## Independent close-prime deletion

For any fixed `B>0`, let
\[
0<|p_1-p_2|\le G L^{-B}.
\]
Brun--Titchmarsh with modulus `1` on an interval of length `G L^{-B}`, followed by the ordinary prime upper bound for `p_2`, gives
\[
\boxed{
\#\{p_1,p_2\sim G:\ 0<|p_1-p_2|\le GL^{-B}\}
\ll_B G^2L^{-B-2}.
}
\]
This is an extra `L^{-B}` before Irving's square root and therefore `L^{-B/2}` after it. Since `B` is an arbitrary fixed constant, this component is arbitrary-logarithmically negligible after charging any fixed source/restoration exponent.

## Why arbitrary squarefree r is different

The proof above uses the fixed positive lower exponent `sigma_*`. For an arbitrary squarefree `r~R`, a nontrivial divisor of `(p_1-p_2,r)` can be tiny or only polylogarithmic. Brun--Titchmarsh then contributes at best `1/phi(d)`, which need not be a fixed power and for a fixed small divisor is only a constant factor. Likewise a divisor-union argument with a threshold `D=L^B` cannot convert a generic `tau(r)=N^{o(1)}` multiplicity into `L^{o(1)}` uniformly. Therefore the macroscopic-J conclusion must not be promoted to arbitrary squarefree residuals; a polylogarithmic gcd threshold requires a separate proof and may fail.

## Primary sources read directly

1. Robert C. Vaughan, *Math 571, Chapter 4: The Selberg Sieve* (2025), Theorem 2 (Brun--Titchmarsh), cached text SHA-256 `9831fa46fa12f763f6518f3bc5da8811f0848dd19fb01807e5705b7177c1c10c`. The theorem gives the required prime count in an interval/progression when interval length is larger than the modulus by a fixed power, which holds here because `t_j<=R<G` by fixed power.
2. A. J. Irving, *Average Bounds for Kloosterman Sums Over Primes*, arXiv:1301.6372v2, Lemma 3.2 proof, cached primary text SHA-256 `2a11e879ce470b9119a0cd1a50ce0c65e758f7d09853d261287d2139c3d10100`. The proof explicitly performs the outer triangle before Cauchy and removes numerator coprimality through the `a=uvc`, `l=uk`, `m=vj` decomposition.
3. E. Fouvry and I. E. Shparlinski, *On a ternary quadratic form over primes*, Lemma 2.1, cached primary text SHA-256 `ee518550a217e35647e0a74e8b1dcc57aca96c1b70573013e2d4626e420f9bf6`. Its short reciprocal bound contains the exact divisor/gcd factors and the square-root term used above.

## Classification

- prescribed-macroscopic-J nontrivial residual-gcd pair deletion: **proved lemma, provisional blind PASS**;
- close-prime arbitrary-log deletion: **proved lemma, provisional blind PASS**;
- extension to arbitrary squarefree residuals: **not proved / explicitly rejected**;
- whole Route242/U1 transition nucleus: **OPEN**;
- Goldbach conjecture: **OPEN**.
