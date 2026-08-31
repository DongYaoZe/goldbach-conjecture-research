# G584 TRACE — direct U1 equality centered bounded-shift incidence attack

Date: 2026-08-31
Durable child: `goldbach-g584-260831`
Logical session: `s_40f7dc6a96883e85844404b3`

## 0. Setup / protocol

Read `00_RESEARCH_PROTOCOL.md` and `tasks/G584.md` first. G584 is not blind. Required project inputs were then read directly: Route242, G550, G561, G562. Work keeps one fixed adversarial even target `N`; no target average is introduced. Physical `mu(r)` and one-count structure are retained until an explicitly positive counting step. No Lean/lake and no push.

The first inherited date guess `goldbach-g584-260830` was unknown in the LWS registry. `lws child-prompt goldbach-g584-260831` returned the actual registered task and the session was bound successfully.

## 1. Inherited exact equality packet

Write

\[
Q_0=N^{1/2},\quad P=N^\beta,\quad H=N^{\beta-1/2},
\]
\[
R=N^{2\beta-1}=H^2,\qquad G=N^{3/2-2\beta},
\]
for a compact strict substrip
\[
9/16<\beta<7/12.
\]
At exact transition equality,
\[
RG=Q_0,\qquad HRG=P.
\]
The pre-Irving packet inherited from G550 is schematically
\[
H^{-1}\sum_h c_h\sum_{n\sim P}\eta_n\sum_{r\sim R}\mu(r)
\sum_{p\sim G}^{p\ {
m prime}}
\Gamma_{n,h}(r,p)e_n(-Nh\overline{rp})e(Nh/(rpn)).
\]
G550 localizes the first loss of `mu(r)` to Irving Lemma 3.2's opening triangle. G561 identifies the fixed-r hard Gram. G562 obtains, after exact prime-`n` character reassembly, the bounded-shift incidence
\[
h_2r_1p_1-h_1r_2p_2=kn,
\qquad |k|=O(1)
\]
on one normalized compact material cell, and parameterizes the zero shift by
\[
p_1=p_2,\quad h_1=da,\ h_2=db,\quad r_1=as,\ r_2=bs.
\]
The common `s` then appears with `mu(s)^2`.

## 2. New exact nonzero-shift divisibility lemma

Put
\[
A=h_2r_1,\qquad B=h_1r_2.
\]
On the exact equality support,
\[
|A|,|B|\ll HR=P/G<n
\]
by a fixed power (polylog localizer factors are harmless on a fixed compact cell because `G` is a fixed positive power).

Suppose `k!=0` and
\[
A p_1-B p_2=kn.
\]
Let `g=(A,B)`. Then `g|kn`. Since `g<n` and `n` is prime, `(g,n)=1`; hence
\[
\boxed{g\mid k.}
\]
Consequences:
\[
(r_1,r_2)\mid k,\qquad (h_1,h_2)\mid k.
\]
Also `p_1=p_2=p` is impossible on a nonzero bounded shift: then `p(A-B)=kn`; because `p!=n` and `p>|k|` for large `N`, this would force `p|k`.

Thus the large proportional zero-shift common factor is completely absent from `k!=0`. This is stronger than merely deleting a large-gcd subfamily.

## 3. Möbius sign ledger after the gcd collapse

On squarefree residual support let
\[
d=(r_1,r_2)\mid k,
\qquad r_1=d u_1,\quad r_2=d u_2,
\qquad (u_1,u_2)=1.
\]
Admissible squarefree support also gives `(d,u_1u_2)=1`. Therefore
\[
\mu(r_1)\mu(r_2)=\mu(d)^2\mu(u_1)\mu(u_2)=\mu(u_1u_2).
\]
Only the bounded divisor `d|k` has its sign squared. The entire macroscopic coprime residual pair retains one genuine Möbius sign. In particular, for `k=+/-1`, the residuals are coprime and the product sign is exactly `mu(r_1r_2)`.

No cancellation from this sign is claimed below after a positive sieve step.

## 4. Two-linear-form parameterization for each nonzero shift

With
\[
g=(A,B)\mid k,
\qquad A=ga,\ B=gb,\quad (a,b)=1,
\qquad c=k/g,
\]
the equation is
\[
\boxed{a p_1-b p_2=cn.}
\]
Given one integer solution, all integer solutions are
\[
p_1=u+bt,\qquad p_2=v+at.
\]
Choose the prime coordinate whose slope is `max(a,b)` and retain only its physical dyadic interval `p_i~G`; dropping the other dyadic interval only enlarges the set. This gives a containing `t` interval of length
\[
T\ll 1+\frac{G}{\max(a,b)}
\ll \frac{Gg}{R\max(|h_1|,|h_2|)}.
\]
The physical solution interval is always contained in such an interval. Conversely, the maximal possible coefficient is `O(HR/g)`, so the natural sieve length has fixed-power lower scale
\[
\frac{G}{HR}=N^{3-5\beta}.
\]
The exact exponent ranges from `3/16` at `beta=9/16` to `1/12` at `beta=7/12`; hence ordinary small-prime sieve levels are genuinely available throughout the strict strip.

## 5. Dimension-two Selberg sieve and the new centered incidence scale

Primary source checked directly: Robert C. Vaughan, *Math 571 Chapter 4: The Selberg Sieve*, 13 Jan 2025, especially Example 5 (binary Goldbach) and the resulting dimension-two `N/log^2 N` upper bound. Cached primary PDF under this task has SHA-256

`8c4fbd674d0fe5daf8f9b88d8ded5dec530220b944daea10cb271095265b330a`.

For the two forms
\[
L_1(t)=u+bt,\qquad L_2(t)=v+at,
\]
the determinant is
\[
a u-b v=cn.
\]
For sieve primes `ell` below a small fixed power of `T`, `ell!=n`. Away from primes dividing `abc`, the two linear forms therefore exclude two distinct residue classes modulo `ell`. Exceptional local primes contribute only the usual singular factor
\[
\prod_{\ell\mid abc}(1+O(1/\ell))
\ll (\log\log N)^{O(1)}
\]
uniformly. Thus the standard dimension-two Selberg upper bound gives
\[
\#\{t:L_1(t),L_2(t)\text{ both prime on the physical subinterval}\}
\ll
\frac{T}{L^2}(\log\log N)^{O(1)}.
\]
This is a literature-dependent classical sieve input, not a new prime-pair asymptotic.

Summing the parameter lengths uses the exact identity
\[
\sum_{1\le h_1,h_2\le H}\frac1{\max(h_1,h_2)}
=2H-\sum_{m\le H}\frac1m
\ll H.
\]
Since `r_i~R` and `g|k`, for one fixed nonzero bounded shift and fixed prime `n~P`,
\[
\begin{aligned}
\mathcal I_{n,k}^{\ne0}
&\ll \frac{(\log\log N)^{O(1)}}{L^2}
\sum_{h_1,h_2}\sum_{r_1,r_2}
\frac{Gg}{R\max(|h_1|,|h_2|)}\\
&\ll
\boxed{\frac{P}{L^2}(\log\log N)^{O(1)}}
\end{aligned}
\]
for bounded `k`; more generally a harmless divisor factor depending on `k` is explicit. Negative `h` and finitely many sign cells only change constants.

This is the main positive G584 reduction.

## 6. Why the zero shift has a different natural scale

For `k=0`, G562 gives
\[
p_1=p_2=p,
\quad h_1=da,\ h_2=db,
\quad r_1=as,\ r_2=bs,
\quad (a,b)=1.
\]
The number of proportional `(h,r)` representations has the upper-bound scale
\[
HR\sum_{a,b\ll H}\frac1{\max(a,b)^2}
\ll HR\log H.
\]
There is only one giant prime, of cardinality `G/L`. Hence the zero-shift absolute scale is
\[
\ll \frac{G}{L}HR\log H\asymp P
\]
(up to local/divisor factors), whereas the centered nonzero shifts are `P/L^2`.

Thus exact zero-shift centering removes two logarithmic sources at once: one from the collapse `p_1=p_2` to a single prime and one from the harmonic proportional-ratio family. G584 does not claim a matching lower bound for the zero shift and does not use cancellation in its `mu(s)^2` common cofactor.

## 7. Parent-facing interpretation

G562 asked for a centered energy at the level
\[
\mathcal E_h^{cent}\ll Q_0P L^{-2-2\eta}
\]
after fixed restoration logs are charged. G584 shows that, at the raw bounded-shift incidence level, the entire `L^{-2}` part is already explained by exact nonzero-shift geometry plus a classical two-linear-form sieve. The unresolved arithmetic content is therefore only an additional fixed logarithmic saving over this natural sieve scale.

A sharper successor theorem is:

> After exact projection of the `k=0` proportional ratio-prime diagonal, prove for some `delta>0` a signed/root-number weighted nonzero-shift covariance saving `L^{-delta}` over the G584 `P/L^2` incidence bound, uniformly in the fixed adversarial `N`, the prime `n~P`, the finite bounded-shift family, and all exact smooth/gcd one-count cells.

Taking `delta=2 eta` matches the inherited pre-root target once the same fixed log normalization is used. The `P/L^2` bound here is a raw arithmetic-incidence statement: grouped-`eta`, smooth/tensor, material-frequency, gcd-family and dyadic-restoration costs remain the inherited fixed symbolic budget. G584 does not assign a numerical `C_0` and does not hide those costs in `N^{o(1)}`; the parent must charge them exactly as in G550/Route242 before promoting the successor theorem.

Important: a quadratic zero-shift projection by itself is not a proof of the original linear packet. A legal physical implementation must identify the compensating main/diagonal term in the same dispersion identity. G584 sharpens that interface; it does not silently delete a positive diagonal.

## 8. Attempts at the last logarithmic saving

### 8.1 Divisor switching

The new relation `g|k` is already the strongest useful divisor switch in the proportional variables: all common `h/r` divisors are bounded. Switching them produces only the finite divisor family of `k`, not a new long average. It simplifies the hard core but does not itself supply `L^{-delta}`.

### 8.2 Residual Möbius bilinearization

Because the macroscopic residual sign survives as `mu(u_1u_2)`, a plausible target is Möbius orthogonality against the two-prime solution-count kernel after the `d|k` decomposition. Current shifted-Möbius theorems average ordinary additive shifts or use logarithmic weights; they do not give a uniform ordinary Cesaro estimate for these growing affine coefficients coupled to two primes, prime modulus `n`, and the root-number phase. No positive theorem is imported here.

### 8.3 Character/root-number large sieve

Normalized Gauss/root-number factors have modulus one. Any ordinary positive character large sieve or Cauchy step is invariant under multiplication of each character mode by such a unit phase, so it cannot exploit that phase. Separate character moments are already fixed-power supercritical by G550. A useful character theorem must keep cross-character or cross-modulus interference before positivity.

### 8.4 Internal `k` averaging

On a normalized compact material cell the shift set is bounded. Summing over `k!=0` therefore costs only a constant and cannot by itself manufacture `1/log N`. If the full material truncation is restored with a polylogarithmic shift range, its cardinality is part of the inherited fixed frequency-log budget and cannot be called cancellation.

### 8.5 2026 Kloosterman literature

Primary source files rechecked:
- Pascadi, *Non-Abelian Amplification and Bilinear Forms with Kloosterman Sums*; fixed-modulus complete Kloosterman Type-II interfaces.
- Blomer--Pascadi, *Bilinear forms with Kloosterman sums via quadratic characters*, arXiv:2607.24311; fixed-modulus complete-Kloosterman bilinear forms, including the square-root critical improvement.

Their coefficient/modulus quantifiers do not estimate the linked family `a p_1-b p_2=cn` while `(a,b,n,k)` move with the same physical tuple. Applying them after completion/positive Cauchy returns the mismatches already isolated by G561. No current Kloosterman black box closes the remaining logarithm.

A fresh 2026 check also found growing-shift logarithmic Chowla results, but these are logarithmically weighted additive-shift statements; the G584 residual signs occur in an ordinary affine two-residual/two-prime kernel with growing coefficients. No legal attachment was found.

## 9. Checker

`checker.py` verifies:
- all exact equality exponent identities at `beta=9/16,23/40,7/12`;
- `G/(HR)=N^(3-5 beta)` with endpoint exponents `3/16` and `1/12`;
- the finite bounded-shift gcd-divisibility lemma on 2928 nonzero-shift toy hits;
- impossibility of equal prime coordinates under `p>|k|` in those hits;
- the coprime two-linear-form parameterization;
- the exact harmonic-pair identity.

Output: `CHECK=PASS`. Finite tests are diagnostic support only; the algebraic lemmas are proved symbolically above.

## 10. Source hashes

- Route242: `c2063d5eed69fd6595eead5ac313016dd6c14d42186bf8ca9682569e00f220dd`.
- G550 RESULT: `f30c153f3f415b25da5eae0d28d3d073a5004c6164664f7fb74dc2c80585549e`.
- G561 RESULT: `1a553d9e2753199268c446579b03a46b9e06e8105215ef9b730ecb86871fc0c2`.
- G562 RESULT: `eb0855136ad881c54c71aa38f0ae4196523d912f14328a26c37e96c38496dfee`.
- Vaughan Selberg-sieve PDF: `8c4fbd674d0fe5daf8f9b88d8ded5dec530220b944daea10cb271095265b330a`.
- Irving source TeX: `23b836b587bc53733baa04a97f37615cf9c96ad5095e58e7e00642f9ca2f4c8e`.
- Pascadi source TeX: `89bbb2e677d13d8f1f8a0b6e5f3c95bbaaf9152bb67bb6f628a3d5927330425b`.
- Blomer--Pascadi source TeX: `77e8455fe4cc18f7d58aa0da9950023f093a8a300ef5538da92682473e840400`.

## Pre-final verdict

**POSITIVE STRUCTURAL REDUCTION / SHARPER CENTERED INTERFACE, NOT WHOLE-EQUALITY CLOSURE.**

The exact `k!=0` family loses its macroscopic proportional gcd, retains the macroscopic residual Möbius sign, and is dimension-two sieve-small at `P/L^2`. The remaining theorem is an arbitrarily small fixed logarithmic cancellation over this sieve scale, with root-number/Möbius signs preserved before positivity. Whole U1 equality and Goldbach remain OPEN.
