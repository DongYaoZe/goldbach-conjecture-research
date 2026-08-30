# G327 RESULT — derivative actual-modulus Type-I deletion

Date: 2026-08-30  
Durable child: `goldbach-g327-260830`  
Logical session: `s_082f049733ce98dae2c85daf`

## Verdict

**POSITIVE LEMMA.** Independently of G295, the Route123 derivative correlation admits a genuine actual-modulus Type-I deletion. The derivative factor `log q` kills `q=1` exactly. For every surviving `q>1`, writing `g=(d,q)`, the Möbius progression modulus is
\[
\boxed{d/(d,q),}
\]
so the all-residue maximal Möbius Bombieri–Vinogradov theorem removes the complete range
\[
\boxed{
\frac d{(d,q)}\le
\frac{(N/q)^{1/2}}{(\log(N/q))^B}.
}
\]
The complete outer `(q,g)` family ledger costs only `tau(q)`, which is absorbed by Route118's certified reciprocal selector bound. This deletion can include gcd-heavy terms with physical `d` above the Route111 square-root coordinate. Goldbach remains OPEN.

This verdict was written before unblinding the named duplicate G295.

## Exact q-expansion

With
\[
D_R(y)=\sum_{q\mid y}c_R(q)\mu(y/q)\log q,
\qquad
\mathcal B_1(N)=\sum_{dk<N}\mu(d)\log k\,D_R(N-dk),
\]
one has the exact finite identity
\[
\boxed{
\mathcal B_1(N)
=\sum_{q\ge1}c_R(q)\log q
\sum_{dk+qm=N}\mu(d)\mu(m)\log k.
}
\tag{1}
\]
Therefore
\[
\boxed{q=1\text{ contributes exactly }0}
\tag{2}
\]
because `log 1=0`. No estimate or cross-q cancellation is used here.

Route118 gives `c_R(q)=0` for `2<=q<=R`; every nonzero `q>1` lies on the smooth correction band
\[
P^+(q)\le R,\qquad \operatorname{rad}(q)>R.
\]

## Actual modulus derivation

Fix `q,d` and set
\[
g=(d,q),\qquad d=ga,\qquad q=gr,\qquad (a,r)=1.
\]
A solution of `dk+qm=N` requires `g|N`. Dividing by `g` gives
\[
ak+rm=N/g.
\]
Hence the remaining Möbius variable satisfies
\[
\boxed{
m\equiv \bar r\,N/g\pmod a,
\qquad a=d/(d,q).}
\tag{3}
\]
The residue can be nonprimitive because `gcd(N/g,a)` need not be 1.

For fixed `(q,g,a)`, the logarithmic weight is
\[
\log k=\log\frac{N-qm}{d}.
\]
It is monotone on the physical interval, has size and total variation `O(log N)`, and `m<N/q`. Abel summation therefore reduces the inner sum to the maximal Möbius progression sum at modulus `a`.

## Primary theorem

Siebert–Wolke, *Über einige Analoga zum Bombierischen Primzahlsatz*, Math. Z. 122 (1971), Corollary 1, original p.328, proves that for every `A>0` there is `B=B(A)` such that
\[
\sum_{k\le x^{1/2}/(\log x)^B}
\max_l\max_{y\le x}
\left|\sum_{n\le y,\ n\equiv l\,(k)}\mu(n)\right|
\ll_A \frac{x}{(\log x)^A}.
\tag{4}
\]
There is no coprimality restriction on `l`; this is an **all-residue** theorem, exactly as required by (3). Murty–Vatwani, Proposition 3, journal p.115 / PDF p.5, restates the same result.

Apply (4) with
\[
X_q=N/q.
\]

## Complete family ledger

For fixed `q`, the possible gcd values satisfy
\[
g\mid q,\qquad g\mid N,
\]
so there are at most `tau(q)` choices. For fixed `(q,g)`, every actual modulus `a` corresponds to one physical `d=ga`; the condition `(d,q)=g` is simply `(a,q/g)=1` and may be discarded after absolute values at the BV step.

Thus the complete Type-I contribution for a fixed `q` is
\[
\ll_A \tau(q)(\log N)\frac{N/q}{(\log(N/q))^{A_1}}.
\]
Restoring the selector coefficient and derivative weight gives
\[
\ll N(\log N)^{1-A_1}
\sum_{q\le Q_A}\frac{|c_R(q)|\tau(q)\log q}{q}.
\]
Route118 supplies
\[
\sum_q\frac{|c_R(q)|\tau(q)}q\ll(\log R)^4,
\]
so, since `q<=Q_A=N^{o(1)}`,
\[
\sum_{q\le Q_A}\frac{|c_R(q)|\tau(q)\log q}{q}
\le (\log Q_A)(\log R)^4
=(\log N)^{o(1)}.
\]
Choosing `A_1` with spare logarithmic room gives an arbitrary-log final saving.

There is no hidden sum over all physical `d` beyond the BV modulus sum, and no Cauchy/BDH or positive second moment is used.

## High-q derivative tail

The extra `log q` does not spoil Route118's smooth-tail mechanism. Since
\[
|S_q(N)|\le (N/q)\log N,
\]
and `c_R=b_R*h_R`, a Rankin argument with `sigma=1/(2 log R)` gives
\[
\sum_q\frac{|c_R(q)|\log q}{q^{1-\sigma}}
\ll (\log R)^{O(1)}.
\]
Therefore, for
\[
Q_A=\exp(C_A\log R\log\log N)=N^{o(1)}
\]
with `C_A` large enough,
\[
\boxed{
\sum_{q>Q_A}c_R(q)(\log q)S_q(N)
\ll_A N(\log N)^{-A}.
}
\tag{5}
\]

## Reusable lemma

Let
\[
L=\log(3N),\qquad R=\exp((\log\log(3N))^3),\qquad X_q=N/q.
\]
For every fixed `A>0`, there exist `B=B(A)` and `C_A` such that, with
\[
Q_A=\exp(C_A\log R\log L)=N^{o(1)},
\]
we have uniformly for every sufficiently large fixed even `N`
\[
\boxed{
\begin{aligned}
\mathcal B_1(N)
&=\sum_{\substack{R<q\le Q_A\\c_R(q)\ne0}}
 c_R(q)\log q
 \sum_{\substack{dk+qm=N\\
d/(d,q)>X_q^{1/2}/(\log X_q)^B}}
 \mu(d)\mu(m)\log k\\
&\qquad+O_A(NL^{-A}).
\end{aligned}
}
\tag{6}
\]
All variables are positive integers. The fixed target `N` is never averaged.

## Gcd-heavy gain beyond Route111

The deleted range can be written in the physical divisor coordinate as
\[
\boxed{
d\le
\frac{g}{\sqrt q}
\frac{\sqrt N}{(\log(N/q))^B},
\qquad g=(d,q).}
\tag{7}
\]
Hence:

- `g<=sqrt(q)` gives no geometric enlargement relative to the bare square-root scale;
- if Route111 uses exponent `B_0`, the precise condition for the new physical range to extend above its collar `d<=sqrt(N)L^{-B_0}` is
\[
\boxed{\frac{g}{\sqrt q}(\log(N/q))^{-B}>L^{-B_0};}
\]
- `g=q` reaches schematically `d<=sqrt(Nq)/L^B` when such terms are compatible with `q|N` and nonzero Möbius coefficients, and because live `q>R` this can beat any fixed logarithmic collar.

Because the active selector `q` is subpower, the enlargement is also only subpower. This is a real deletion of gcd-heavy derivative terms when present, **not** a closure of the original `q=1` Route111 core.

A finite exact geometry witness is
\[
N=210,\quad R=10,\quad q=g=14,\quad d=42,\quad k=3,\quad m=6.
\]
Then `c_10(14)=-1`, `mu(42)=-1`, `mu(6)=1`,
\[
42\cdot3+14\cdot6=210,
\qquad
\frac{42}{(42,14)}=3=\lfloor\sqrt{210/14}\rfloor,
\qquad
42>\sqrt{210}.
\]
This witness checks the gcd geometry without the asymptotic log margin; equation (6) is the asymptotic statement.

The exact enumeration checker also verified the direct `D_R` expansion against the `dk+qm=N` expansion for `(N,R)=(60,5),(90,7),(210,10)`, with respectively 132, 176 and 384 nonzero `q>1` terms, and checked the reduced congruence (3) term-by-term.

## What remains open

The surviving part of (6) still has
\[
\frac d{(d,q)}>\frac{(N/q)^{1/2}}{(\log(N/q))^B}
\]
and retains both Möbius signs at fixed `N`. The present lemma does not estimate that Type-II remainder, does not use the Route123 boundary support `R<s_R(y)<=R^2` to close it, and does not imply Goldbach.

## Primary-source ledger

- H. Siebert and D. Wolke, *Über einige Analoga zum Bombierischen Primzahlsatz*, Math. Z. 122 (1971), 327–341, Corollary 1, original p.328. Exact hypotheses used: Möbius function; modulus average to `x^(1/2)/(log x)^B`; maximum over every residue `l`; maximum over endpoints `y<=x`; arbitrary log saving. Cached original-page image SHA-256: `b49dd4a63e6d3764572109f08b8b9a9bcc95459f09fe4d7e5b5ed06642d9c134`.
- M. Ram Murty and A. Vatwani, *A remark on a conjecture of Chowla*, Proposition 3, journal p.115 / PDF p.5, citing the preceding Corollary 1. PDF SHA-256: `8c24673584e4bf71975467b39b33b48806a1dce410510a262d4b81d102e6257e`.

Project sources read before unblinding: Routes111/118/121/123/126. G295 and Route127 were not read before this verdict was durably written.

## Post-unblinding hostile comparison

Only after the independent TRACE and this RESULT verdict were durably written, I read `outputs/G295/RESULT.md`, `outputs/G295/TRACE.md`, and Route127. The duplicate agrees on the exact `q=1` disappearance, actual modulus `d/(d,q)`, necessary `g|N` split, `tau(q)` family cost, all-residue maximal Möbius-BV input, high-q derivative tail, complete Type-I boundary, and signed Type-II survivor. G295 additionally proves a pivotal-prime / rough-cofactor factorization of `D_R`; that stronger anatomy is compatible with but not needed for this lemma. No flaw in the independent G327 derivation was found.

## Goldbach OPEN

- `log q` kills `q=1`: **EXACT / PROVED**.
- actual modulus `d/(d,q)`: **EXACT / PROVED**.
- nonprimitive residues are covered: **YES, by Siebert–Wolke Corollary 1**.
- `(q,g)` family ledger: **PROVED; cost `tau(q)`**.
- complete actual-modulus Type-I deletion (6): **PROVED LEMMA**.
- gcd-heavy physical `d` region above Route111 can be deleted when present: **YES**.
- Type-II derivative remainder: **OPEN**.
- Goldbach conjecture: **OPEN**.
