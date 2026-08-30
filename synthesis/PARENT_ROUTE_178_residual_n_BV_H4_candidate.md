# PARENT ROUTE 178 — residual-n Möbius-BV H4 extension candidate

Status: **CANDIDATE; independent hostile duplication required.** Goldbach OPEN.

Starting from hostile-certified Route171 normalization
\[
E k+A_0 n J u=C,\qquad q=AHJu,\qquad d/(d,q)=GE,
\]
G420/G422 observe that the old small-E collar freezes the long Möbius sign `mu(n)` unnecessarily. If instead `u` is frozen, then
\[
\boxed{n\equiv C(A_0Ju)^{-1}\pmod E}
\]
is one reduced class modulo the same reduced complementary modulus `E`.

Let
\[
X\asymp V/(HJ),\qquad Y\asymp N/(gAV).
\]
The product ledger is
\[
XY\asymp N/(gAHJ).
\]
Since `Y` is N-scale except on a power-negligible large-target-gcd tail, Murty--Vatwani/Siebert--Wolke all-residue maximal Möbius BV can be applied to `n` with saving measured in `log N`, not `log V`.

Candidate consequences:

1. **G420 populated sector:** every exact state with
   \[
   \boxed{E\le X}
   \]
   is `O_S(N log^{-S}N)` after complete reciprocal pivotal/gcd restoration.

2. **G422 compressed/sparse extension:** for every fixed `S` there is `C_S` such that every exact state with
   \[
   \boxed{E\le Y^{1/2}(\log N)^{-C_S}}
   \]
   is arbitrary-log negligible, including the subfamily `E>X`.

Thus, if both are hostile-certified, the genuine local H4 reduced-modulus residual is pushed to
\[
\boxed{E>Y^{1/2}(\log N)^{-C_S}}
\]
(up to exact support/gate conditions), not merely `E>X` or `E>(log V)^K`.

The required finite-prime condition on `n` is removed by exact `mu*rho_B` convolution and must be restored jointly with the reciprocal `1/(gAHJ)` outer ledger; paying it pointwise can create a false large Euler cost. The fixed target only selects the residue and is never averaged.

This candidate does not solve the genuinely beyond-square-root reduced-E sector, and it does not solve the exact e=1 complete packet, whose full completion G421 collapses to a fixed-target prime--Möbius correlation.

Evidence:
- G420 frozen RESULT SHA-256 `b209e3af2cd77df041e8bc0bd1e3ecaa38cc98795b4d6f45b473263d4773e6d6` (durable finalization lag at capture).
- G422 RESULT SHA-256 `5f55cf760bb94b13227981d975e10f238ffdd8d78652b8ecec9ac6a289358c11`, durable completed.

Goldbach remains OPEN.
