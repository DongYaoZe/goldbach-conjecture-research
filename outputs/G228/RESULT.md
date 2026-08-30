# G228 RESULT — pre-Cauchy `M_R` cancellation reaches an exact reflected-boundary obstruction

Date: 2026-08-30  
Durable child: `goldbach-g228-260830`  
Logical session: `s_72091ea5fa35fc712ff07c2e`

## Classification

**`PROVED REDUCTION / CURRENT-ROUTE NO-GO / NEW EXACT THEOREM TARGET`.**

The requested strategy—expand one short `mu_{<=R}` sum inside the fixed-`N`
`M_R` kernels **before** absolute values or Cauchy—does have a completely
legal summation order. Completing the new divisor variable against one
von-Mangoldt variable uses

\[
\sum_{kr=t}\Lambda(r)=\log t,
\]

and leaves only a subpower modulus `d<=R`, so the resulting enlarged packets
are controlled by the already-certified low-boundary prime theorem and by
Murty--Vatwani/Siebert--Wolke Mobius Bombieri--Vinogradov.

However, the target kernels exclude `m=1`. The complete convolution needed to
produce `log` necessarily adjoins exactly that missing face. Removing it
restores a critical fixed-`N` reflected correlation. Quantitatively, let

\[
A_R:=\mu_{\le R}*\log=M_R*\Lambda=\Lambda-Q_R
\]

(Dirichlet convolution), and write `oplus` for additive convolution at `N`.
Then the exact identities are

\[
\boxed{K_{PP}=(A_R-\Lambda)\oplus(A_R-\Lambda)},
\qquad
\boxed{K_{PM}=(A_R-\Lambda)\oplus\mu}.
\]

Using the G219-certified Route100 low-boundary asymptotics gives, for every
fixed `A>0`,

\[
\boxed{
K_{PP}(N)=r_\Lambda(N)-\mathfrak S(N)N
          +O_A\!\left(N(\log N)^{-A}\right),
}
\tag{1}
\]

where

\[
r_\Lambda(N)=\sum_{x+y=N}\Lambda(x)\Lambda(y),
\]

and Murty--Vatwani Mobius-BV gives

\[
\boxed{
K_{PM}(N)=-\sum_{r+y=N}\Lambda(r)\mu(y)
          +O_A\!\left(N(\log N)^{-A}\right).
}
\tag{2}
\]

For Route102's literal centered restriction `y>R`, the omitted `y<=R`
endpoint is `N^{o(1)}`, so equally

\[
\boxed{
K_{PM}^{y>R}(N)
=-\sum_{r+y=N,\ y>R}\Lambda(r)\mu(y)
+O_A\!\left(N(\log N)^{-A}\right).
}
\tag{3}
\]

Thus the pre-Cauchy boundary expansion **succeeds algebraically and
analytically on the enlarged packets, but it does not close the target**. It
compresses the remaining difficulty to two explicit reflected boundary
correlations.

Goldbach remains **OPEN**.

---

## 1. Exact derivation

Route102 gives

\[
Q_R=\Lambda-M_R*\Lambda,
\qquad
M_R=\mu_{\le R}*1.
\]

Set

\[
A_R=M_R*\Lambda=\mu_{\le R}*\log.
\]

Because `M_R(1)=1`,

\[
\sum_{m\mid n,m>1}M_R(m)\Lambda(n/m)
=A_R(n)-\Lambda(n)=-Q_R(n).
\]

Therefore, coefficientwise and with no estimates,

\[
K_{PP}
=A_R\oplus A_R-2\Lambda\oplus A_R+\Lambda\oplus\Lambda,
\tag{4}
\]

\[
K_{PM}=A_R\oplus\mu-\Lambda\oplus\mu.
\tag{5}
\]

The three enlarged packets in (4)--(5) are precisely low-boundary objects:

\[
(A_R\oplus\mu)(N)
=\sum_{d\le R}\mu(d)
  \sum_{dt+y=N}\log t\,\mu(y),
\tag{6}
\]

\[
(\Lambda\oplus A_R)(N)
=\sum_{d\le R}\mu(d)
  \sum_{dt+s=N}\log t\,\Lambda(s),
\tag{7}
\]

\[
(A_R\oplus A_R)(N)
=\sum_{d,e\le R}\mu(d)\mu(e)
  \sum_{dt+eu=N}\log t\log u.
\tag{8}
\]

Murty--Vatwani Proposition 3, checked directly in the cached primary PDF,
controls (6) with arbitrary logarithmic saving. Route100/G219 gives

\[
\Lambda\oplus A_R
=\mathfrak S(N)N+O_A(NL^{-A}),
\]

and its low-low theorem gives the same for `A_R\oplus A_R`; the Route086
centered `d=1` atom separating the latter from the ordinary double-log packet
is only `O(\mathfrak S R^2L)=N^{o(1)}`. Substitution into (4)--(5) proves
(1)--(2).

A separate finite checker in
`outputs/G228/check_boundary_identities.py` tested the exact identities on
294 `(R,N)` pairs (`2<=R<=7`, `6<=N<=54`) and found no mismatch. This is only
a diagnostic; the displayed convolution algebra is the proof.

---

## 2. The legal summation order and gcd sectors

Expand one boundary coefficient as

\[
M_R(m_1)=\sum_{d\mid m_1,d\le R}\mu(d),
\qquad m_1=dk.
\]

If all `k>=1` are summed before absolute values, then `k` and the associated
`Lambda(r)` combine to `log t`. In the PP kernel the equation becomes

\[
dt+m_2s=N.
\]

For `g=(d,m_2)`, solutions require `g|N`, and after division

\[
(m_2/g)s\equiv N/g\pmod{d/g}.
\]

The live-prime modulus is therefore

\[
\boxed{d/g\le R=N^{o(1)}},
\]

not a dangerous macroscopic moving modulus. If the residue is nonprimitive,
a genuine prime `s` must divide `d/g`; hence it is `<=R`. Proper prime powers
with base dividing `d/g` can remain because the kernel is von Mangoldt rather
than pure-prime. They are **not** discarded separately: G219's
von-Mangoldt low-boundary theorem includes them in the full enlarged packet.

For PM, complete regrouping gives simply

\[
dt+y=N,
\]

so `y==N (mod d)` with `d<=R`; the Murty--Vatwani theorem maximizes over all
residue classes and needs no coprimality hypothesis.

Thus the complete regrouping has **no hidden gcd or modulus-range defect**.
The obstruction is exactly the deleted `m=1` face.

---

## 3. Why the `m=1` face cannot be removed by dyadic partitioning

The smoothing identity needs all `k>=1`:

\[
\sum_{k\mid t}\Lambda(t/k)=\log t.
\]

But at `d=1` the target condition `m=dk>1` means `k>=2`, and exactly

\[
\boxed{
\sum_{k\mid t,k\ge2}\Lambda(t/k)=\log t-\Lambda(t).
}
\tag{9}
\]

Let `{I_j}` be any dyadic partition of `k>=2` and set

\[
L_j(t)=\sum_{k\mid t,k\in I_j}\Lambda(t/k).
\]

Individual boxes may fit Type-I/II, Maynard, Fouvry--Radziwill, Runbo Li,
Yang, or Wright parameter ranges, but after all target boxes are recombined,

\[
\sum_jL_j(t)=\log t-\Lambda(t).
\]

Hence:

- including `k=1` makes the coefficient smooth but changes the kernel;
- omitting it produces exactly the reflected `-Lambda` term;
- omitting additional dyadic boxes loses part of the target.

This is an **exact dyadic no-escape identity**, not an exponent heuristic.

---

## 4. Both direct prime orientations and their exponent windows

On a fixed-share PP box write

\[
m_1\asymp N^\alpha,
\quad m_2\asymp N^\beta,
\quad r\asymp N^{1-\alpha},
\quad s\asymp N^{1-\beta}.
\]

If one tries to sum `r` as a classical BV prime modulo `m_2`, the formal
root-range condition is

\[
\boxed{\alpha+2\beta<1.}
\tag{10}
\]

The reflected orientation, summing `s` modulo `m_1`, formally requires

\[
\boxed{2\alpha+\beta<1.}
\tag{11}
\]

(up to gcd and logarithmic margins). On the diagonal these give only
`t<1/3`.

But even **inside** (10) or (11), classical prime BV does not estimate the
actual PP box: after the AP prime is chosen, the quotient on the other side
is still required to be prime. Freezing that quotient removes the AP sum.
So these inequalities describe only a relaxed one-prime progression, not a
controlled sector of `K_PP`.

After `m_1=dk`, the product `kr` has total length `N^{1+o(1)}`. Current
Maynard/FR/Runbo-Li/Yang theorems can control centered product congruence
packets in appropriate factorable/unbalanced ranges, but the fixed-N equation
still requires

\[
s=(N-dkr)/m_2
\]

to be prime. The reflected product orientation leaves `r` as the prime
quotient instead. None of the checked theorem statements attaches this
second quotient-prime condition.

For PM, direct Mobius-BV would formally place `m` below the root range
(`alpha<1/2`), but the progression values `y==N (mod m)` carry the extra
weight that `(N-y)/m` is prime. Murty--Vatwani does not provide such a
prime-quotient weighted theorem. Complete `k,r` regrouping is the only
orientation that removes this condition, and then (9) produces the boundary
`Lambda\oplus mu` term.

Therefore **no new positive-density sector of the actual fixed-N PP/PM
kernels is certified by these current theorem interfaces**. What is fully
controlled is the enlarged complete-`k` packet.

---

## 5. Why Maynard / Li / Yang / Wright / FR do not bypass (1)--(2)

Primary sources were independently checked.

- **Maynard III:** controls centered product-progression discrepancies over a
  structured modulus family. It does not require the quotient after the
  congruence to be another prime.
- **Runbo Li v6:** its bilinear modulus theorem is a prime AP discrepancy
  theorem with factorized divisor-bounded modulus weights. Concurrent
  G222/G224 also show its exponent support is the same Route097 window and
  its printed residue parameter is fixed. Neither feature creates the missing
  reflected-prime theorem.
- **Yang 2026:** controls convolution-type prime AP discrepancies with
  well-factorable modulus weights; again no second prime quotient is present.
- **Fouvry--Radziwill / Wright:** control unbalanced multiplicative
  convolution discrepancies in fixed residue classes (Wright improves the
  fixed-factor Kloosterman interface). Their theorems still concern product
  congruence distribution, not a binary fixed-N prime condition on the
  quotient.

The failure is therefore **theorem-class mismatch**, not merely failure to
optimize a modulus exponent.

---

## 6. Strength of the two residual correlations

Equation (1) is especially sharp. If one could prove at the desired scale

\[
K_{PP}(N)=o(N/\log N),
\]

then immediately

\[
r_\Lambda(N)=\mathfrak S(N)N+o(N/\log N).
\]

Proper prime-power representations contribute only `O(N^{1/2+o(1)})` and the
even-N singular series is positive. Thus this is already essentially the
binary Goldbach asymptotic and would imply Goldbach for all sufficiently
large even integers (with the usual finite remainder handled separately).

Likewise (2) says a closure estimate for `K_PM` is, up to an already
arbitrary-log-small packet, exactly a pointwise fixed-N prime--Mobius
reflection estimate

\[
\sum_{r+y=N}\Lambda(r)\mu(y)=o(N/\log N).
\]

No theorem of this pointwise strength is supplied by the checked sources.

So G228 does not merely fail to find the right exponent. It proves that this
specific complete-short-divisor/BV strategy terminates at two correlations
that are themselves of target-level difficulty.

---

## 7. Reconciliation with concurrent G221--G227

- **G221:** exact two-toggle boundaryization compresses internal high-divisor
  parity to cutoff crossings but does not estimate the final boundary
  convolution. This is compatible with G228's reflected-face obstruction.
- **G225:** Route102 algebra is exact; its `M_R` prime recursion needs `p||m`
  or radicalization, and the kernels are von-Mangoldt/prime-power kernels.
  G228 does not use the faulty recursion and explicitly separates proper
  prime powers.
- **G226:** `sum M_R^2 >> X`, confirming that early Cauchy destroys the only
  strong signed first-moment information.
- **G227:** reduced-AP cancellation for `M_R` is strong but arbitrary
  nonprimitive AP cancellation is false. G228 never invokes such a
  nonprimitive `M_R` estimate; the only nonprimitive class after the legal
  complete regrouping is a small-base von-Mangoldt endpoint.

---

## 8. Parent-safe conclusion

The parent may safely record the following:

> Expanding one `M_R` as `sum_{d<=R,d|m}mu(d)` **before** absolute values has a
> legal complete summation order. Completing the complementary divisor
> variable against `Lambda` converts it to `log`, and all remaining AP
> moduli are `<=R`; Mobius-BV / Route100 then control the enlarged packets
> with arbitrary logarithmic saving. But the target restriction `m>1`
> deletes exactly the `d=k=1` face. Consequently
> `K_PP = r_Lambda - mathfrak S(N)N + O_A(N log^{-A}N)` and
> `K_PM = -Lambda oplus mu + O_A(N log^{-A}N)` (with the same statement after
> the Route102 `y>R` restriction). Any dyadic partition of `k>=2` recombines
> to `log-Lambda`, so no dyadic/Maynard rearrangement removes this face.
> Direct AP orientations retain the opposite quotient-prime/Mobius
> condition and are outside current BV/product-AP theorem statements. Thus
> the requested pre-Cauchy route reaches an exact target-level reflected
> correlation rather than a new closable modulus sector.

**Status of strong Goldbach: OPEN.**

## Provenance / files

Research trace: `outputs/G228/TRACE.md`  
Finite diagnostic: `outputs/G228/check_boundary_identities.py`  
Diagnostic output: `outputs/G228/check_boundary_identities.txt`

Primary/project sources read include Routes082/097/100/102/103/104;
G153/G183/G195/G197/G219/G220 and concurrent G221--G227; cached primary
Murty--Vatwani, Maynard III, Fouvry--Radziwill, Runbo Li v6, Yang 2026, and
Wright 2026 sources.

No Lean/lake command was run. No push was performed. All child writes are
under `outputs/G228/`.