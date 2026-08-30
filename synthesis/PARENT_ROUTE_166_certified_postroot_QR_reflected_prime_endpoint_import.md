# PARENT ROUTE 166 — certified post-root full-Q_R reflected-prime deletion through the literal s>R endpoint

Date: 2026-08-30
Status: **CROSS-LINE HOSTILE-CERTIFIED LOCAL THEOREM IMPORT. Goldbach OPEN.**

## Provenance / merge status

This theorem was developed in the independent workspace

`D:\Documents\董耀择\dyz电子资料\0.3工作\Goldbach conjecture-independent`

and is imported here only after checking that its read-only proof base is byte-identical to the current main workspace.

Independent checkpoint:

`857a67a10635a1e6f32b7155677561a06539ac6e`

I29D frozen RESULT SHA-256:

`7a7f684f67ebec507128efdb478206a3702bf6dfa31f7bfbec535bebf156dda3`

The independent provenance records the following main-workspace input hashes, all of which match the current main files exactly:

- Route102: `912c325a9e33186f21c328a507fd771755e53af23ededa3a20fcbb2112002aab`
- Route103: `0fadadf2b61a78ddf949ad5a77617b1b454209642858104a84362181ebcfa017`
- Route106: `81c3a9c53f595003f64712d7792d07bfa390f88c3c745a328d43629e51a3c8b0`
- Route107: `babd84228c18aa7a5074b7babb2145b232e8f5dedc939b159db82fc4763909aa`
- Route111: `fd13a3e30755e0222c2b477323a76a60b358bceda04ff275ae018334fa1e85ea`
- Route113: `062b2e4901eae74a486d324704dc0149164c37b62dbb1a181c88eb7dd17a9cd8`
- G56 RESULT: `38e095702b32b28521e7888e4210fd925027daa5fbf62e839eb2c197e31d37eb`

Thus Route166 is not based on a stale fork of the common Route102/106 machinery.

## Statement

Let
\[
R=\exp((\log\log(3N))^3).
\]
On a fixed additive-share post-root Route106 cell write
\[
x=pt,\qquad p=P^+(x)>\sqrt N,\qquad t>1,
\]
with
\[
p\asymp N^\alpha.
\]
The exact recombined cutoff coefficient is
\[
\boxed{
Q_R(pt)=-\sum_{\substack{d\mid t\\d\le R}}\mu(d)\log(pt/d).
}
\]

On the squarefree reflected Möbius share, use the exact prime-divisor identity and localize a reflected prime `s`. Writing `y=\ell s` and `t=db` produces
\[
\boxed{dpb+\ell s=N}
\]
with coefficient
\[
\mu(d)\mu(\ell)\frac{\log(pb)\log s}{\log(\ell s)}
\]
up to inherited smooth factors.

### Fixed positive-power reflected-prime cells

If
\[
s\asymp N^\nu,\qquad \nu>0,
\]
then the full-Q_R weighted reflected-prime component is power-saving on every fixed compact cell satisfying
\[
\boxed{33\alpha+36\nu<17,}
\qquad
\boxed{\alpha+\nu<\frac8{15}.}
\]
This is the hostile-certified I29B polygon.

### Literal subpower lower endpoint

Fix
\[
\frac12+\delta_\alpha\le\alpha\le\frac{17}{33}-\delta_1
\]
with fixed positive margins. Then every **subpower** smooth reflected-prime block
\[
S=N^{o(1)}
\]
whose complete support lies pointwise in
\[
\boxed{s>R}
\]
is arbitrary-logarithmically negligible. In particular the literal first block
\[
\boxed{R<s\le2R}
\]
is certified after exact/smooth truncation at `R`.

There is no requirement `S/R\to\infty`.

## Endpoint mechanism

The key I29D improvement is to keep the complete low-divisor family `d<=R` inside the long-variable Cauchy step. Two copies carry `d_1,d_2`. On the endpoint-critical diagonal `s_1=s_2`, the long variable lies in one class modulo `[d_1,d_2]`, and
\[
\sum_{d_1,d_2\le R}\frac1{[d_1,d_2]}\ll(\log R)^3.
\]
Therefore
\[
\boxed{
D_{s_1=s_2}
\ll
N S^{-1/2}(\log N)^C(\log R)^{3/2}
+R\sqrt N(\log N)^C.
}
\]
At `S\asymp R`, both terms are negligible at the required scale.

For `s_1\ne s_2`, put
\[
g=(d_1,d_2),\quad d_j=g\delta_j,\quad
W=[d_1,d_2]p_1p_2.
\]
Compatibility is exactly
\[
g\mid N(s_1-s_2),
\]
and the CRT phase is
\[
\boxed{
\frac\rho W
\equiv
\frac{N}{Ws_1}
+
\frac{N(s_1-s_2)}g
\frac{\overline{\delta_1p_1s_2}}
{s_1\delta_2p_2}
\pmod1.
}
\]
The second term is a legal Bettin–Chandee reciprocal phase; the first is a permitted flat perturbation. The low-divisor and subpower families cost only `N^{o(1)}` against the fixed off-zero power reserve when `alpha<17/33` with fixed margin.

The squarefree correction `s\nmid\ell` is endpoint-safe only after the exact I29D two-level repair: an `s^2` secondary component plus an `O(NR/S^2)` remainder. The older bare `NR/S` correction is not sufficient at `S\asymp R`.

The principal term is killed before paired Cauchy by aggregate maximal all-residue Möbius-BV over all `d<=R`, so no factor `R` is restored afterward.

## What Route166 changes in the main obstruction map

Route166 closes a genuine post-root Route106/reflected-prime gap that was not represented in Route165's H4/H5-focused snapshot:

- the entire **subpower** reflected-prime range pointwise above `R`, including the literal first block, is gone in compact `1/2<alpha<17/33` post-root cells;
- fixed positive-power reflected-prime cells inside the I29B polygon are also deleted;
- the remaining new low-end issue is `s<=R`, where automatic `(s,d)=1` fails and finite-depth low-prime recursion becomes natural.

This does **not** close the Route119 exterior. Route119 concerns the different ordinary central giant-boundary corridor with both crossing exponents above `17/33`; Route166 lives on the post-root `alpha<17/33` side.

## Scope guardrails

Route166 does not prove:

- reflected prime divisors `s<=R`;
- fixed positive-power `s` cells outside the I29B polygon;
- giant-prime/additive-share endpoint cells outside the fixed compact margins;
- a disjoint least-prime physical partition;
- full completion of Route102/106 (Route107 still reconstructs the original Goldbach / prime–Möbius obstruction after complete short-divisor completion);
- Goldbach.

**Goldbach remains OPEN.**
