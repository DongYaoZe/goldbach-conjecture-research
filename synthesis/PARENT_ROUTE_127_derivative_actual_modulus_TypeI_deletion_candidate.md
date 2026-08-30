# PARENT_ROUTE_127 — Route123 derivative actual-modulus Type-I deletion

Status: **HOSTILE-CERTIFIED by G295 + independent G327/G328.** Goldbach remains OPEN.

Let
\[
\mathcal B_1(N)=\sum_{q<N}c_R(q)(\log q)\sum_{dk+qm=N}\mu(d)\mu(m)\log k.
\]
Because `log 1=0` and Route118 has `c_R(q)=0` for `2<=q<=R`, every live derivative slope satisfies
\[
q>R,\quad P^+(q)\le R,\quad \operatorname{rad}(q)>R.
\]
Thus the Route121 `q=1` atom is genuinely absent from this first derivative.

For fixed `(q,d)`, put `g=(d,q)` and `a=d/g`. If `g|N`, the equation reduces to one Möbius progression in `m` modulo the **actual modulus**
\[
a=d/(d,q).
\]
Using the all-residue maximal Möbius Bombieri--Vinogradov theorem and Route118's coefficient ledger gives arbitrary-log deletion throughout
\[
\boxed{\frac{d}{(d,q)}\le \sqrt{N/q}\,(\log(N/q))^{-B}.}
\]
The high-q derivative tail is also arbitrary-log negligible after paying the extra `log q` in the reciprocal Rankin tail.

Hence
\[
\mathcal B_1(N)=\mathcal T_\partial(N)+O_A(N\log^{-A}N),
\]
where the survivor has
\[
R<q\le Q_\partial=N^{o(1)},\qquad
\frac{d}{(d,q)}>\sqrt{N/q}\,(\log(N/q))^{-B}.
\]
This genuinely deletes gcd-heavy terms above the naked Route111 square-root collar when those gcd layers are populated; for example the extremal geometry `(d,q)=q` reaches to about `d<=sqrt(Nq)` up to logarithms. G328 adds the important population caveat that solvability then requires `q|N`, so this extremal layer is not uniformly present for every adversarial target. It does **not** delete the coprime sector `(d,q)=1`, so a signed fixed-target Type-II aggregate remains.

Primary result: `outputs/G295/RESULT.md`, SHA256 `f782990cc2737d41c8caf3034ba816de6b9e6fa4610528f9d52f75da00f74e29`.
Independent audits G327 and G328 both certify the exact q=1 disappearance, actual modulus `d/(d,q)`, all-residue Möbius-BV input, `tau(q)` family ledger, high-q derivative tail, and surviving signed Type-II remainder.
