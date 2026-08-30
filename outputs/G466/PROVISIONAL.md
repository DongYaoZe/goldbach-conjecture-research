# G466 PROVISIONAL — blind Vaughan cutoff conservation audit

Date: 2026-08-30
Durable child: `goldbach-g466-260830`
Blind phase: **frozen before any read of `synthesis/PARENT_ROUTE_202*`.**

## Provisional verdict

**PASS, with explicit support/cutoff guardrails. Goldbach remains OPEN.**

For the literal two-parameter Vaughan identity

\[
\Lambda
=\mu_{\le U}*\log
-\Lambda_{\le V}*\mu_{\le U}*1
+1*\mu_{>U}*\Lambda_{>V}
+\Lambda_{\le V},
\]

put

\[
A:=\mu_{\le U}*\log,
\qquad
B:=\Lambda_{\le V}*\mu_{\le U}*1,
\qquad
C:=1*\mu_{>U}*\Lambda_{>V},
\qquad
D:=\Lambda_{\le V}.
\]

Then there is an exact arithmetic-function identity

\[
\boxed{A-B=\Lambda_{>V}-C.}
\]

Indeed `log=1*Lambda`, hence

\[
A-B
=(\mu_{\le U}*1)*\Lambda-(\mu_{\le U}*1)*\Lambda_{\le V}
=(\mu_{\le U}*1)*\Lambda_{>V}.
\]

Complete Möbius inversion on the cutoff complement gives

\[
\mu_{\le U}*1
=(\mu-\mu_{>U})*1
=\varepsilon-\mu_{>U}*1,
\]

so

\[
A-B
=\Lambda_{>V}-\mu_{>U}*1*\Lambda_{>V}
=\Lambda_{>V}-C.
\]

Therefore on any physical packet on which

1. `n>V`, so `Lambda_{>V}(n)=Lambda(n)` and `D(n)=0`, and
2. `C(n)=0`,

one has pointwise

\[
\boxed{A(n)-B(n)=\Lambda(n).}
\]

Thus making the high-high Vaughan term empty does **not** leave a new nontrivial arithmetic coefficient after complete `A-B` recombination. It restores exactly the original von Mangoldt projector, including prime powers.

## Dyadic constants

For a standard dyadic block

\[
P\le n\le 2P,
\]

the exact sufficient conditions are

\[
\boxed{V<P,\qquad UV\ge 2P.}
\]

The second condition works because every term of `C` has factors

\[
d>U,\qquad \ell>V,
\]

so `d ell > UV >= 2P`; the remaining convolution factor is at least `1`, hence no product can equal an `n<=2P`.

More generally, for support

\[
c_-P\le n\le c_+P
\]

with fixed positive constants `c_-<c_+`, it is enough that

\[
V<c_-P,
\qquad
UV\ge c_+P.
\]

A statement with merely `UV>P` is not by itself enough on a `[P,2P]` block: the upper part can still contain high-high factorizations. The task's fixed-power assumption `UV/P -> infinity` is more than sufficient, because it eventually dominates every fixed dyadic support constant.

## G451 scale

G451 uses

\[
P=N^\beta,
\qquad
\frac9{16}<\beta<\frac7{12},
\qquad
U=P^{2/5},
\qquad
V=P^{5/8}.
\]

Hence

\[
\frac{UV}{P}=P^{1/40}=N^{\beta/40}\to\infty,
\qquad
\frac VP=P^{-3/8}\to0.
\]

In particular, for the literal `[P,2P]` block, `UV>2P` once `P>2^{40}`, while `V<P` already for `P>1`. Thus the G451 asymptotic scale lies exactly in the conservation regime:

\[
\boxed{A-B=\Lambda\quad\text{pointwise on the whole dyadic packet}.}
\]

This does not say that `A` and `B` are individually trivial. They remain nontrivial convolution pieces if estimated separately. The claim is narrower and structural: **if one fully recombines them after the high-high term has been killed, there is no residual Möbius/Type-III coefficient to monetize; the full signed coefficient is simply `Lambda`.**

## Prime powers

The statement is exact only with the literal von Mangoldt function

\[
\Lambda(p^k)=\log p\qquad(k\ge1),
\]

not a primes-only indicator.

Prime powers are not an error in the combinatorial identity; they are part of the projector being reconstructed. The factors `Lambda_{<=V}` and `Lambda_{>V}` must therefore retain prime powers during the exact `A-B-C-D` algebra.

For a prime power `n=p^k` in the dyadic packet with `n>V` and `C(n)=0`, the same pointwise identity gives

\[
A(n)-B(n)=\Lambda(n)=\log p.
\]

A finite direct convolution check, including `121=11^2`, `125=5^3`, `128=2^7`, and `169=13^2`, verified this numerically to floating-point roundoff. Removing prime powers prematurely would create an additional correction term and would no longer be the literal Vaughan identity.

## Fixed-N / family / frequency ledger

The conservation is a pointwise identity in the physical integer variable `n`, before any modulus, target, Poisson frequency, gcd-descent, or smoothing operation.

Consequently it remains exact after multiplication by any fixed weight or phase and after summing over any unchanged family. In particular:

- fixed adversarial Goldbach target `N` is untouched;
- no target averaging occurs;
- no modulus or frequency family is gained or lost;
- the exact signs `A-B` are essential;
- principal/zero-frequency contributions recombine to those of the original `Lambda` packet as well;
- one cannot use a globally closed zero/principal statement for one selected component unless that statement is separately valid there.

The conservation lemma is therefore stronger than an exponent comparison: it says there is no coefficient-level analytic novelty left after complete recombination.

## What the lemma does and does not forbid

It **does** forbid the following inference:

> choose `U,V` so that `C` vanishes; then fully Möbius-invert/recombine `A-B`; regard the result as a new structured coefficient distinct from the original prime projector.

That coefficient is exactly `Lambda`.

It does **not** forbid estimating `A` and `B` separately by different analytic theorems. Such a route could still succeed, but any gain must come from those separate estimates and their signed assembly, not from a claimed residual arithmetic factor after exact recombination.

## Boundary countercheck

The dyadic constant matters. If `UV<2P`, even when `UV>P`, high-high factorizations can occur in the upper portion of `[P,2P]`. Then in general

\[
A-B=\Lambda-C
\]

on `n>V`, not `Lambda`. Thus any parent formulation that suppresses the upper dyadic constant would need a minor repair; the task formulation, which explicitly assumes a fixed-power margin and hence eventually `UV>2P`, is correct.

## Blind-source provenance

Before this provisional freeze I used only:

- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`;
- `tasks/G466.md`, SHA-256 `81bf0633f0d6b7fc83f3dd57584ce2f4a83641a2da04341bfc1d760d10efbcc6`;
- G451 scale/result, SHA-256 `938f63e8b7b5a3bfcf82a2f6850128da4414b5feb2a5f4f45062a7d82324dee4`;
- Helfgott's primary-source `introductionp.tex`, equation `eq:vaughan`, SHA-256 `8633322d33dc746d571899c2a144217f363412bed5e637b49ae185b6b00d2056`.

No `PARENT_ROUTE_202*` file was read before this document was written.

## Blind classification

- literal two-parameter Vaughan identity: **literature / primary checked**;
- algebra `A-B=Lambda_{>V}-C`: **proved_lemma**;
- dyadic emptiness under `UV>=2P`: **proved_lemma**;
- G451 cutoffs satisfy the hypotheses by fixed-power margin: **proved_lemma**;
- prime powers survive exactly as the original `Lambda` projector: **proved_lemma**;
- any nontrivial analytic coefficient survives complete `A-B` recombination: **NO**;
- structural cutoff-conservation claim asked by G466: **PASS provisionally**;
- Goldbach conjecture: **OPEN**.
