# PARENT_ROUTE_123 — actual selector first log-q moment boundaryization

Status: **HOSTILE-CERTIFIED BY INDEPENDENT G252/G291 DERIVATIONS**. Goldbach remains OPEN. G291 independently rederived the coefficient before unblinding and additionally classified all repeated-small-prime-power cases.

## Setup
Let Route118's selector coefficient be `c_R`, and define
\[
D_R(y):=\sum_{q\mid y} c_R(q)\mu(y/q)\log q=((c_R\log)*\mu)(y).
\]
This is the exact first Mellin derivative coefficient of the **finite arithmetic Route118 q-aggregate** after restoring the already-negligible Type-I and high-q pieces. It is not obtained from an illicit pointwise Taylor expansion of the discontinuous Type-II kernel.

## Exact G252 lemma
Write `u_R(y)` for the full R-smooth prime-power part of `y`, `v_R(y)=y/u_R(y)`, and `s_R(y)=rad(u_R(y))`. Then
\[
D_R(y)=\mu(v_R(y))\left[\mu(u_R(y))1_{u_R(y)\le R}\log u_R(y)+\sum_{s\mid u_R(y),\ s\le R}\mu(s)\Lambda(u_R(y)/s)\right].
\]
Consequently
\[
\boxed{s_R(y)\le R\implies D_R(y)=0,}
\]
and more sharply
\[
\boxed{D_R(y)\ne0\implies R<s_R(y)\le R^2.}
\]
For squarefree `y`, with `S=s_R(y)`,
\[
D_R(y)=\mu(y)\left(1_{S\le R}\log S-\sum_{p\mid S,\ S/p\le R}\log p\right).
\]
Hence on `S>R`, `D_R` is a pivotal-prime threshold-crossing weight.

There is also the exact complementary moment identity
\[
D_R(y)+\widetilde D_R(y)=\nu_R(y)\log y,
\]
where `\widetilde D_R(y)=\sum_{q\mid y}c_R(q)\mu(y/q)\log(y/q)`. Thus on selector-excluded fibers the q-log and complementary-m-log first moments cancel exactly.

## The theorem-facing remainder
The first derivative correlation is
\[
\boxed{\mathcal B_1(N):=\sum_{dk<N}\mu(d)\log k\,D_R(N-dk).}
\]
If a future legitimate Mellin/smoothing comparison produces a `1/L` first-order perturbation, the correct target is
\[
\mathcal B_1(N)=o(N),
\]
not a generic harmonic moment estimate for `c_R`.

## Guardrails
- The raw Route118 Type-II kernel is arithmetically discontinuous in q through divisibility, gcd and the Type-II cutoff. Do not Taylor-expand it pointwise in `log q/L`.
- Route120's global `C_R'(1)~e^gamma log R` is a harmonic-model moment, not the actual divisor-localized first coefficient.
- Boundaryization of `D_R` does not estimate `\mathcal B_1(N)`; the latter is still a fixed-target two-sign affine correlation.

Primary child: `outputs/G252/RESULT.md`, SHA256 `a6f1f2af90f14b892e21adeeda7cf2adf66180cf2464b7ed697369a13c6651ab`.
