# Parent route 004 — a signed complementary-modulus criterion weaker than twisted EH

Date: 2026-08-28

Status: **[refuted/incomplete as stated]**. The originally claimed sufficient reduction used the rectangular high-divisor transformation displayed in Huang–Li equation (18) as an exact identity. A finite algebra audit found a missing triangular cutoff and an extra wedge term of potentially order `N`. Therefore Proposition SC-Goldbach below is **withdrawn** unless the exact triangular cutoff is restored or the wedge is separately controlled. See `PARENT_ROUTE_005_huang_li_eq18_repair.md`.

## 1. Motivation

Huang–Li (2021; arXiv:2005.03811v2) prove eventual binary Goldbach from ordinary Elliott–Halberstam at one level and a target-dependent Möbius-twisted Elliott–Halberstam hypothesis at the complementary level. Cantarini (arXiv:2607.09110v1, 2026) weakens the twisted hypothesis to a diagonal form `dEH_{mu,log}`: only the residue `n ≡ N (mod q)` and endpoint `y=N` remain, but absolute discrepancies are still summed over `q`, separately for `g=mu` and `g=mu log`.

Reading the proof rather than only the theorem statement reveals that this `L^1`-over-moduli control is stronger than the Goldbach implication actually uses. The high-divisor piece depends only on one **signed combination** of the two diagonal discrepancy channels.

The purpose of this note is to isolate that exact weaker sufficient condition.

Primary sources:

- Jing-Jing Huang and Huixi Li, *On the Connection Between the Goldbach Conjecture and the Elliott-Halberstam Conjecture*, Springer Proc. Math. Stat. 347 (2021), 323–346, DOI 10.1007/978-3-030-67996-5_17, arXiv:2005.03811v2. Relevant equations (10)–(22).
- Marco Cantarini, *Averages of diagonal Elliott-Halberstam problem twisted by Möbius function with Sobolev and Hölder-Zygmund weights*, arXiv:2607.09110v1 (10 Jul 2026), especially Conjecture 6 and Theorem 7. Cantarini writes the two error terms `E_3(alpha)` and `E_4(alpha)` explicitly.

## 2. Goldbach and reflected Möbius sums

For fixed even `N`, write

\[
R(N):=\sum_{n<N}\Lambda(n)\Lambda(N-n),
\qquad
C_\mu(N):=\sum_{n<N}\Lambda(n)\mu(N-n),
\]

and

\[
C_{\mu\log}(N):=\sum_{n<N}\Lambda(n)\mu(N-n)\log(N-n).
\]

The even Goldbach singular series is denoted by `S(N)`; uniformly for even `N`,

\[
\mathfrak S(N)\ge 2C_2>0.
\]

Proper-prime-power pairs contribute only `O(sqrt(N) log^2 N)`, hence any lower bound `R(N) >> N/log^B N` for fixed `B` eventually forces an actual prime+prime representation.

## 3. Diagonal discrepancies

For an arithmetic function `g` and integer `k` coprime to `N`, define the endpoint diagonal discrepancy

\[
\Delta_g(k;N):=
\sum_{\substack{n<N\\ n\equiv N\pmod k}}\Lambda(n)g(N-n)
-\frac1{\varphi(k)}\sum_{n<N}\Lambda(n)g(N-n).
\tag{D1}
\]

Thus Cantarini's `dEH_{mu,log}` asks, for both `g=mu` and `g=mu log`, for an `L^1` bound

\[
\sum_{k\le K,(k,N)=1}|\Delta_g(k;N)|\ll_A N(\log N)^{-A}.
\]

We instead retain the Möbius signs that arise naturally from the divisor complement.

## 4. The one signed aggregate actually used

Let `alpha` be a divisor cutoff and put

\[
K:=\frac{N-1}{\alpha}.
\]

Define

\[
\boxed{
\mathcal E_{\rm sc}(N;K):=
\sum_{\substack{k<K\\(k,N)=1}}
\mu(k)\left(\log k\,\Delta_\mu(k;N)-\Delta_{\mu\log}(k;N)\right).
}
\tag{SC}
\]

Equivalently, combining the two terms before taking any absolute values,

\[
\mathcal E_{\rm sc}(N;K)
=
\sum_{\substack{k<K\\(k,N)=1}}\mu(k)
\left[
\sum_{\substack{n<N\\n\equiv N\pmod k}}
\Lambda(n)\mu(N-n)\log\frac{k}{N-n}
-\frac1{\varphi(k)}
\sum_{n<N}\Lambda(n)\mu(N-n)\log\frac{k}{N-n}
\right].
\tag{SC'}
\]

This is a single fixed-`N`, signed complementary-modulus correlation. There is no average over Goldbach targets.

## 5. Why this is exactly the high-divisor error

Huang–Li insert `mu^2(N-n)` at a cost `O(sqrt(N) log^3 N)` to restrict the complement to squarefree values. They split

\[
\Lambda(m)=-\sum_{d\mid m}\mu(d)\log d
\]

at `d=alpha` into low and high divisor pieces `S_1(alpha)` and `S_2(alpha)`.

For the high part `d>alpha`, put `k=m/d<m/alpha<N/alpha`. On squarefree `m`,

\[
\mu^2(m)\mu(m/k)=\mu(m)\mu(k).
\]

Therefore their equation (18) gives exactly

\[
S_2(\alpha)=S_3(\alpha)-S_4(\alpha)+\text{negligible non-coprime/analytic terms},
\]

where

\[
S_3(\alpha)=
\sum_{k<K,(k,N)=1}\mu(k)\log k
\sum_{n<N,n\equiv N(k)}\Lambda(n)\mu(N-n),
\]

\[
S_4(\alpha)=
\sum_{k<K,(k,N)=1}\mu(k)
\sum_{n<N,n\equiv N(k)}\Lambda(n)\mu(N-n)\log(N-n).
\]

Add and subtract the global means from (D1). Then

\[
S_3-S_4
=C_\mu(N)\sum_{k<K,(k,N)=1}\frac{\mu(k)\log k}{\varphi(k)}
-C_{\mu\log}(N)\sum_{k<K,(k,N)=1}\frac{\mu(k)}{\varphi(k)}
+\mathcal E_{\rm sc}(N;K).
\tag{H1}
\]

The standard Goldston–Yıldırım/Huang–Li coefficient estimates give, provided `log K asymp log N`,

\[
\sum_{k<K,(k,N)=1}\frac{\mu(k)\log k}{\varphi(k)}
=-\mathfrak S(N)+O(e^{-c\sqrt{\log K}}),
\tag{H2}
\]

\[
\sum_{k<K,(k,N)=1}\frac{\mu(k)}{\varphi(k)}
=O(e^{-c\sqrt{\log K}}).
\tag{H3}
\]

Using the trivial bounds `|C_mu(N)|=O(N)` and `|C_{mu log}(N)|=O(N log^2 N)`, the exponential errors are `o(N/log^A N)` for every fixed `A`. Hence

\[
\boxed{
S_2(\alpha)=-\mathfrak S(N)C_\mu(N)+\mathcal E_{\rm sc}(N;K)+o(N/\log^A N).
}
\tag{H4}
\]

This shows directly that Cantarini's separate estimates `E_3=o(...)` and `E_4=o(...)` are more than logically necessary: only their difference occurs in the Goldbach coefficient.

## 6. Low-divisor part at the Bombieri–Vinogradov boundary

Huang–Li/Cantarini evaluate `S_1(alpha)` by expanding

\[
\mu^2(N-n)=\sum_{b^2\mid N-n}\mu(b),
\]

so prime progression moduli become `[b^2,d]`. They truncate `b` at a polylogarithmic `B_0=(log N)^{A+4}`. Consequently the relevant moduli are at most `alpha B_0^2`.

Choose

\[
\alpha=\frac{N^{1/2}}{(\log N)^L}
\tag{CUT}
\]

with `L` sufficiently large relative to the desired logarithmic error. Then

\[
\alpha B_0^2
\le \frac{N^{1/2}}{(\log N)^{L-2A-8}},
\]

which lies inside a Bombieri–Vinogradov range after choosing `L` large enough. Repeating their low-divisor proof with the standard arbitrary-log-saving form of Bombieri–Vinogradov yields

\[
\boxed{S_1(\alpha)=\mathfrak S(N)N+o(N/\log^2 N)}
\tag{L1}
\]

uniformly in even `N`.

The important consequence is that the complementary range required in (SC) is only

\[
\boxed{K=N/\alpha=N^{1/2}(\log N)^L,}
\tag{K}
\]

a logarithmic enlargement beyond the square-root barrier, rather than `N^{1/2+epsilon}` for a fixed epsilon.

## 7. Signed complementary-modulus criterion

### Withdrawn Proposition SC-Goldbach

**[refuted/incomplete derivation]** The following implication was originally labeled `proved_lemma`, but that label is withdrawn. Its derivation omits the wedge term created when the exact condition `n < N-alpha k` is dropped. It becomes a valid sufficient statement only after adding an appropriate wedge hypothesis/estimate or replacing all endpoint discrepancies by their exact triangular versions. Suppose, provisionally, uniformly for every sufficiently large even `N`,

\[
\boxed{
\mathcal E_{\rm sc}\bigl(N;N^{1/2}(\log N)^L\bigr)
=o\!\left(\frac{N}{(\log N)^2}\right).
}
\tag{SCG}
\]

Then every sufficiently large even integer is a sum of two primes.

### Proof

Combine the exact squarefree reduction, (L1), and (H4):

\[
R(N)=\mathfrak S(N)\bigl(N-C_\mu(N)\bigr)
+o\!\left(\frac{N}{(\log N)^2}\right).
\tag{P1}
\]

Huang–Li evaluate the squarefree reflected mass

\[
U(N):=\sum_{n<N}\Lambda(n)\mu^2(N-n)
=A(N)N+o(N/\log^2N),
\]

where

\[
A(N)=\prod_{\substack{p\nmid N\\p>2}}
\left(1-\frac1{p(p-1)}\right).
\]

Since `|mu|<=mu^2`,

\[
|C_\mu(N)|\le U(N).
\]

Also Huang–Li's elementary least-prime-not-dividing-`N` argument gives

\[
1-A(N)>\frac1{2\log N(2\log N-1)}\gg\frac1{(\log N)^2}.
\]

Therefore

\[
N-C_\mu(N)\ge N-|C_\mu(N)|
\ge (1-A(N))N-o(N/\log^2N)
\gg N/\log^2N.
\]

Since `S(N)>=2C_2>0`, equation (P1) is positive for all sufficiently large even `N`. The prime-power contamination is `o(N/log^2N)`, so at least one genuine prime-prime representation remains. QED.

## 8. Strict comparison with existing twisted-EH hypotheses

Cantarini's Conjecture 6 (`dEH_{mu,log}`) implies (SCG) with ample room: by the triangle inequality,

\[
|\mathcal E_{\rm sc}|
\le (\log K)\sum_{k<K}|\Delta_\mu(k;N)|
+\sum_{k<K}|\Delta_{\mu\log}(k;N)|.
\]

Thus arbitrary log-power `L^1` savings in the two channels imply the required `o(N/log^2N)` signed bound.

The converse is false as a matter of functional information: (SCG) constrains only one signed linear functional of the discrepancy vectors. Large individual discrepancies can cancel across moduli, and cancellation may also occur between the `mu` and `mu log` channels. Hence **SCG is formally strictly weaker than diagonal twisted EH**.

This does not mean SCG is known or easy. It may still encode the parity barrier. Its value is that it identifies the minimum signed object in this particular Huang–Li decomposition and avoids discarding the exact internal Möbius cancellation by an `L^1` triangle inequality.

## 9. Relation to G10

G10 independently derived a centered fixed-`N` high-modulus/short-complementary-variable obstruction after proving the `d <= sqrt(N)/log^B N` range by Bombieri–Vinogradov. Route 004 identifies the same hyperbola from the complementary side:

- low divisor `d <= alpha` = ordinary prime progression distribution;
- high divisor `d>alpha` = complementary `k=(N-n)/d < N/alpha`;
- squarefree complement turns `mu(d)` into the reflected parity sign `mu(N-n)mu(k)`;
- the exact remaining information is a signed average over the internal complementary modulus `k`.

Thus G10's dispersion philosophy and Huang–Li's parity-breaking theorem meet at (SCG). The most promising next analytic question is not whether full `EH_mu` can be proved, but whether the single signed functional `E_sc` admits cancellation from Möbius orthogonality/dispersion that is destroyed by the standard absolute-value sum over moduli.

## 10. Stress tests

- **Hidden averaging over N:** none; SCG is required separately for every even target N.
- **Parity:** explicitly retained through `mu(N-n)mu(k)` after squarefree reduction.
- **Sign:** no positivity of the error is assumed; its total signed size is bounded.
- **Endpoint:** the low side is kept inside an actual BV range by logarithmic slack; no unlicensed exact `theta=1/2` EH assertion is made.
- **Squarefree reduction:** proper prime-power complements are accounted for separately and are negligible at `N/log^2N` scale.
- **Finite closure:** SCG gives only sufficiently-large Goldbach unless made effective; an explicit threshold plus finite verification would still be required for the literal full conjecture.
- **Lean:** no local Lean/formalization compilation was used.

## 11. Corrected status

The endpoint-only scalar `E_sc` is **not currently a proved sufficient reduction**. The exact complementary-divisor geometry is triangular: `k<(N-n)/alpha`, equivalently `n<N-alpha k`. Replacing it by the rectangular endpoint region creates the wedge

`W_alpha = sum_{d<=alpha} mu(d) log(1/d) sum_{k<K} mu^2(dk) Lambda(N-dk)`.

Finite checks show this term can be of order `N` before analytic cancellation. `PARENT_ROUTE_005_huang_li_eq18_repair.md` gives a candidate proof that full ordinary EH controls this wedge; that candidate is under independent adversarial audit. Any future genuinely weaker signed criterion must either retain the triangular cutoff or explicitly include/control `W_alpha`.
