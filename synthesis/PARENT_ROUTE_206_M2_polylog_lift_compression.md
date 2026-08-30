# Parent Route206 — M2 near-primitive lift compression to polylogarithmically many lifts

Date: 2026-08-30
Status: **HOSTILE-CERTIFIED COMPONENT REDUCTION (G490 blind PASS + G491 hostile PASS). Goldbach OPEN.**

Input: G478, SHA-256 `32872271aa0c800f0f235fdca054a255a14185d0fbb452a62cbf7affd07dfcd7`.

Route194 leaves near-primitive conductor coordinates
\[
q=rs,\qquad r=QN^{-o(1)},\qquad s=N^{o(1)},
\]
with exact lift coefficient \(\chi^*(s)/\phi(s)\), not \(\mu(s)\).

For a dyadic lift block \(s\asymp S\), \(r\asymp Q/S\), G478 keeps the lift sum *inside* the character moment. The literal no-wrap argument requires a fixed support margin
\[
\boxed{C_{\rm supp}S^2H<Q}.
\]
A clean global implementation is to use this argument for \(S<Q^{1/3}\) and hand all \(S\ge Q^{1/3}\) blocks to hostile-certified Route194/G448. Under the fixed-margin condition, character orthogonality gives
\[
s_1h_2\equiv s_2h_1\pmod r.
\]
Because \(|s_1h_2-s_2h_1|<r\), this is integer equality. The exact retained coprimalities \((s_i,h_i)=1\) force
\[
\boxed{s_1=s_2,\qquad h_1=h_2.}
\]
Thus the lift-frequency energy is purely diagonal.

Combining
\[
\sum_{s\asymp S}\phi(s)^{-2}\ll S^{-1}
\]
with the primitive character large sieve for the semiprime polynomial gives
\[
\boxed{\mathfrak G(S)\ll Q^2H S^{-2}(\log N)^C.}
\]
After the Route125 \(H^{-1}\) normalization,
\[
\boxed{\mathcal B(S)\ll N S^{-2}(\log N)^{C_*}.}
\]
Therefore, for every requested logarithmic accuracy \(A\), all lifts
\[
\boxed{s>(\log N)^{B(A)}}
\]
are arbitrary-log negligible. The theorem-facing critical family may be compressed to
\[
\boxed{1\le s\le(\log N)^B.}
\]

The primitive \(s=1\) face and fixed small lifts remain critical; Burgess/Pólya--Vinogradov do not shorten a polylog lift interval in their source-legal regimes. So Route206 is a real dimension reduction, not an M2 deletion.

G490 independently reproduced the complete mechanism before unblinding and returned PASS. G491 then audited induced-character multiplicity, prime-box coprimality, the exact `chi*(s)/phi(s)` lift coefficient, inverse-totient mass, primitive large-sieve weights, normalized localizers, `H^{-1}`, fixed target, principal/zero components, and the handoff to G448. Its only repair is the explicit fixed-support margin above; the global polylog-tail conclusion is unchanged. Route206 is therefore hostile-certified.
