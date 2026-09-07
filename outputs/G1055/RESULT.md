# G1055 RESULT — structured low-entropy bounded-skeleton M2 theorem

Date: 2026-09-01 (+08:00)  
Logical session: `s_a20f2ce45b21d48517e8707f`

## Verdict

\[
\boxed{\textbf{NEW POSITIVE-DENSITY OBSTRUCTION + SHARP ANALYTIC SUCCESSOR INTERFACE; NO M2 CLOSURE.}}
\]

G1055 attacks the structured low-entropy survivor left by frozen G992,

\[
r=Aqm',
\]

where the bounded giant-prime skeleton `A` carries more than half of `log r` and the tail has a canonical mesoscopic largest prime

\[
Y=\exp((\log X)^a)<q<X^{1/(4k)},\qquad 0<a<1/2.
\]

The main new result is negative but decisive:

> **The nonsmooth low-entropy survivor is not a sparse exceptional set.**  For every fixed `k>=2` and `0<a<1/2`, it contains a canonical one-giant-prime subfamily of cardinality `>>_{k,a} X` inside `r\asymp X`.

Thus no deterministic refinement of G992 followed only by one-count cardinality bounds and absolute values can create a global negative logarithm.  The density-transfer mechanism of G992 has reached its exact limit: a genuine reciprocal/Mobius cancellation theorem is required.

The positive-density core is extremely simple.  Put

\[
\gamma=\frac1{4k},\qquad T=X^\gamma,
\qquad Y=\exp((\log X)^a),
\]

and let

\[
\mathcal M(X)=\{m\le T/2:\ \mu^2(m)=1,\ P^+(m)>Y\}.
\]

For every `m in M(X)` and every prime

\[
\frac Xm<\ell\le\frac{2X}{m},
\]

the conductor

\[
\boxed{r=\ell m}
\]

lies in `[X,2X]`, is squarefree, has exactly one G992 canonical giant block, and belongs to the nonsmooth low-entropy survivor with

\[
A=\ell,\qquad q=P^+(m),\qquad m'=m/q.
\]

Moreover these representations are unique, and

\[
\boxed{\#\{\ell m:\ m\in\mathcal M(X),\ X/m<\ell\le2X/m\}\gg_{k,a}X.}
\]

The proof uses only frozen G992's elementary harmonic smooth-tail bound plus a current explicit prime-counting inequality of Dusart.  No target averaging is introduced.

G1055 also audits the closest obvious reciprocal-prime theorem.  Fouvry--Shparlinski 2011, Theorem 3.3, gives for arbitrary integer moduli

\[
\sum_{u\sim U}\max_{(b,u)=1}
\left|\sum_{x<p\le2x}e_u(b\bar p)\right|
\ll_\varepsilon
\left(U^{13/10}x^{3/5}+U^{13/12}x^{5/6}\right)U^\varepsilon.
\]

After the G926 reciprocity coordinate `u=s p_1p_2`, applying this theorem to the giant skeleton prime and then summing the tail absolutely gives powers

\[
E_1=\frac{13}{5}\beta+\frac35+\frac{2\gamma}{5},
\qquad
E_2=\frac{13}{6}\beta+\frac56+\frac\gamma6.
\]

Already at the most favorable M2 endpoint `beta=4/7`,

\[
E_1\ge2+\frac3{35},\qquad
E_2\ge2+\frac1{14},
\]

before any inherited restoration cost.  Hence this black-box attachment misses the `Q^2` wall by a fixed power throughout M2.  Applying the same theorem in the original conductor-modulus orientation is worse.

Therefore the weakest sufficient successor is now very explicit: a **bounded-skeleton semiprime-modulus reciprocal theorem** which obtains only a negative logarithm, not a power saving, on the exact G992 survivor before level positivity.  It must retain the physical `h,p_1,p_2`, the target-dependent numerator and masks, and the tail Möbius sign.  On the positive-density one-giant core the conductor sign is

\[
\mu(\ell m)=-\mu(m),
\]

so all nontrivial Möbius oscillation lives in the nonsmooth tail; skeleton sparsity cannot supply the missing log.

\[
\boxed{\textbf{M2 remains OPEN. Binary Goldbach remains OPEN.}}
\]

---

## 1. Frozen starting point

Frozen/hash-valid G992 gives, for one top-shell inducing-lift scale

\[
X=Q/s,
\]

and fixed integer `k>=2`, the canonical threshold

\[
T=X^{1/(4k)}.
\]

Every low-block-rank conductor has

\[
r=A m,
\]

with

\[
1\le\omega(A)\le k-1,
\qquad A>X^{1/2+3/(4k)},
\qquad p\mid A\Rightarrow p\ge T,
\]

and

\[
P^+(m)<T.
\]

For

\[
Y=\exp((\log X)^a),\qquad 0<a<1/2,
\]

G992 already deletes the `Y`-smooth part of the tail up to a nearly-one-log density gain.  The remaining exact survivor is

\[
r=A q m',
\qquad
Y<q=P^+(m)<T,
\qquad P^+(m')<q.
\tag{1.1}
\]

Frozen G926 gives the exact top-shell reciprocal coordinate.  With

\[
u=s p_1p_2,
\]

additive reciprocity turns the varying conductor phase into a reciprocal phase modulo the physical composite modulus `u`, while keeping the fixed adversarial target and the physical `h,p_1,p_2` variables.

Frozen G868 gives the clean fixed-level majorant

\[
|T_r|\ll\frac{P\sqrt{Hr}}{\log P},
\tag{1.2}
\]

and proves that restoring the full unrestricted conductor density reaches exactly the clean `Q^2` wall after the Route125 physical logarithm is restored.

No unfinished sibling result is used positively in G1055.

---

## 2. A positive-density one-giant-prime core

Fix `k>=2` and `0<a<1/2`.  Put

\[
\gamma=\frac1{4k},\qquad T=X^\gamma,
\qquad Y=\exp((\log X)^a),
\tag{2.1}
\]

and define

\[
\mathcal M(X)
=
\{m\le T/2:\mu^2(m)=1,\ P^+(m)>Y\}.
\tag{2.2}
\]

For each `m in M(X)`, let `ell` run over primes in

\[
X/m<\ell\le2X/m.
\tag{2.3}
\]

Set

\[
r=\ell m.
\tag{2.4}
\]

### Lemma 2.1 — exact structural inclusion

Every sufficiently large `X` conductor (2.4) lies in the G992 nonsmooth low-entropy survivor (1.1), with exactly one canonical giant block.

### Proof

Because `m<=T/2`,

\[
\ell>\frac Xm\ge2X^{1-\gamma}.
\tag{2.5}
\]

In particular `ell>T>m` for sufficiently large `X`, so `(ell,m)=1` and `r` is squarefree.

Under the G992 canonical block algorithm, `ell` is a singleton giant block.  Every prime factor of `m` is `<T`, but the product of all those remaining primes is

\[
m<T.
\]

Therefore they never complete even one small composite block; they remain the final tail.  The total canonical block count is exactly one, hence `<k`.

The skeleton is `A=ell`.  We must verify the G992 giant-skeleton lower bound.  Since

\[
1-\gamma\ge\frac12+3\gamma
\]

is equivalent to

\[
k\ge2,
\]

(2.5) gives

\[
A=\ell>X^{1/2+3/(4k)}.
\tag{2.6}
\]

Finally `m` is not `Y`-smooth by construction.  Set

\[
q=P^+(m).
\]

Then

\[
Y<q\le m<T,
\]

and squarefreeness gives the unique factorization

\[
m=q m',\qquad P^+(m')<q.
\]

This is exactly (1.1).

**Classification:** `proved_lemma`, exact algebra plus the frozen G992 definition.

---

## 3. Harmonic mass of admissible tails is macroscopic

The crucial point is that `M(X)` has harmonic mass of order `log X`, not `loglog X`.

Let

\[
Z=T/2.
\]

For every non-squarefree integer `n`, some prime square divides `n`.  Therefore

\[
\sum_{\substack{n\le Z\\\mu^2(n)=0}}\frac1n
\le
\sum_p\sum_{p^2j\le Z}\frac1{p^2j}
\le
H_Z\sum_p\frac1{p^2},
\tag{3.1}
\]

where `H_Z=sum_{n<=Z}1/n`.

Using only

\[
\sum_p\frac1{p^2}
\le
\sum_{n=2}^\infty\frac1{n^2}
\le
\frac14+\int_2^\infty\frac{dt}{t^2}
=\frac34,
\tag{3.2}
\]

we get the elementary lower bound

\[
\boxed{
\sum_{\substack{n\le Z\\\mu^2(n)=1}}\frac1n
\ge\frac14H_Z.
}
\tag{3.3}
\]

Frozen G992 Lemma 4.1 proves, for the same `Y`,

\[
\sum_{\substack{n\le Z\\\mu^2(n)=1\\P^+(n)\le Y}}\frac1n
\ll (\log Y)^2
=(\log X)^{2a}.
\tag{3.4}
\]

Since `2a<1` and

\[
\log Z=\gamma\log X+O(1),
\]

(3.3)--(3.4) imply, for sufficiently large `X`,

\[
\boxed{
\sum_{m\in\mathcal M(X)}\frac1m
\gg_k \log X.
}
\tag{3.5}
\]

No smooth-number theorem beyond frozen G992 is needed.

**Classification:** new `proved_lemma`.

---

## 4. Prime completion gives positive conductor density

To turn (3.5) into a conductor count, G1055 uses a current explicit prime-counting result.

Pierre Dusart, *Explicit estimates of some functions over primes*, Ramanujan J. 45 (2018), 227--251, DOI `10.1007/s11139-016-9839-4`, Corollary 5.3, gives explicit two-sided bounds of the shape

\[
\frac{x}{\log x-1}\le\pi(x)
\]

for sufficiently large `x`, together with a matching explicit upper bound

\[
\pi(x)\le\frac{x}{\log x-1.112}
\]

on its stated range.  The weaker earlier constants in the cached primary source already suffice.  These inequalities imply

\[
\boxed{
\pi(2z)-\pi(z)\gg\frac z{\log z}
}
\tag{4.1}
\]

for all sufficiently large `z`.

### Correction audit

Dusart's author page links a correction dated 26 February 2018.  The correction explicitly repairs two typing errors in Theorem 3.5 concerning a `psi(x)` bound.  It does not replace or alter the Section 5 prime-counting Corollary used here.  Thus (4.1) is taken from the corrected/current published interface, not from an unchecked stale theorem.

For `m in M(X)`, put `z=X/m`.  Since `m<=T/2`,

\[
z\ge2X^{1-\gamma}\to\infty.
\]

Hence uniformly over all such `m`,

\[
\#\{\ell\text{ prime}:X/m<\ell\le2X/m\}
\gg
\frac{X}{m\log X}.
\tag{4.2}
\]

The representation `r=ell m` is unique: `ell>m`, so `ell=P^+(r)` on this core.  Summing (4.2) and using (3.5),

\[
\begin{aligned}
\#\mathcal D(X)
&:=
\#\{\ell m:m\in\mathcal M(X),\ X/m<\ell\le2X/m\}\\
&\gg
\frac X{\log X}
\sum_{m\in\mathcal M(X)}\frac1m\\
&\gg_{k,a}X.
\end{aligned}
\tag{4.3}
\]

Therefore

\[
\boxed{
\#\mathcal D(X)\gg_{k,a}X.
}
\tag{4.4}
\]

This is a literal positive-density subfamily of the G992 nonsmooth low-entropy survivor.

**Classification:** new `proved_lemma`, literature-dependent only on the explicitly audited prime-counting inequality.

---

## 5. Deterministic decomposition has reached its limit

G992's conductor-density transfer lemma says that a subfamily of cardinality

\[
\ll X L^{-\delta}
\]

would contribute the same negative logarithmic density factor at the clean physical `Q^2` scale.

Equation (4.4) proves that the remaining low-entropy survivor cannot be deleted this way.  In fact it contains a subfamily of full constant-order conductor density.

This has a stronger methodological consequence.

Suppose one continues to deterministically factor the tail, sort its prime factors, peel its largest prime repeatedly, or dyadically partition all resulting factor scales.  If after every such refinement one takes absolute values and bounds each cell solely by its cardinality, then summing the cells restores the original conductor count exactly.  A one-count partition cannot convert the positive-density set (4.4) into a globally logarithmically sparse set.

Thus:

\[
\boxed{
\text{deterministic anatomy can expose variables, but counting alone cannot supply the missing log.}
}
\tag{5.1}
\]

The G992 iteration route is therefore stopped for a principled reason, not merely because another decomposition was not found.

The canonical mesoscopic factor `q=P^+(m)` remains useful only as an analytic variable for a reciprocal/Mobius theorem.

---

## 6. Sign chronology on the positive-density core

On the one-giant core,

\[
r=\ell m
\]

with both factors squarefree and coprime.  Therefore

\[
\boxed{
\mu(r)=\mu(\ell)\mu(m)=-\mu(m).
}
\tag{6.1}
\]

The giant prime contributes only the constant sign `-1`.  All conductor-Mobius oscillation is carried by the nonsmooth tail `m`.

No sign has been spent in the density proof.  The count (4.4) uses positivity only to prove that sparsity is impossible; it does not claim a lower bound for the actual oscillatory M2 contribution.

This sharply identifies the analytic object a successor theorem must exploit:

- the reciprocal oscillation in the giant prime and/or the tail;
- the tail Möbius sign `mu(m)`;
- or joint cancellation with the physical `p_1,p_2,h` sample.

Skeleton primality by itself cannot be credited with another conductor-density logarithm once the tail is allowed to range harmonically.

---

## 7. Closest current reciprocal theorem: Fouvry--Shparlinski 2011

The primary source was directly inspected:

Étienne Fouvry and Igor E. Shparlinski, *On a ternary quadratic form over primes*, Acta Arith. 150 (2011), 285--314, DOI `10.4064/aa150-3-5`, Theorem 3.3, printed p.301.

Cached project primary PDF:

`outputs/G355/sources/fouvry_shparlinski_2011.pdf`

SHA-256:

`DFF49B00D5E506A73ECFEAB2FD4AB3CCFDC8ED6F5774C939538EBFEDAE707CFF`.

The theorem states, for

\[
S_u(b;x)=\sum_{x<p\le2x\atop(p,u)=1}e_u(b\bar p),
\]

that for every `epsilon>0`,

\[
\boxed{
\sum_{u\sim U}\max_{(b,u)=1}|S_u(b;x)|
\ll_\varepsilon
\left(U^{13/10}x^{3/5}+U^{13/12}x^{5/6}\right)U^\varepsilon,
}
\tag{7.1}
\]

uniformly for `1<=x<=U^(3/2)`.

The modulus `u` is an arbitrary integer; this is the correct modulus class for the G926 reciprocal coordinate.  The theorem is therefore a genuine candidate interface, not a prime-modulus mismatch.

No correction notice affecting Theorem 3.3 appeared on the publisher/Mathdoc record inspected.  G1055 uses (7.1) only for a negative interface audit, not as a positive M2 estimate.

---

## 8. Reciprocity orientation: theorem misses by a fixed power

Apply G926 additive reciprocity and work in the most favorable idealization:

\[
u=s p_1p_2\asymp U,
\qquad U=Q^{2\beta+o(1)},
\]

and on the one-giant core

\[
r=\ell m,
\qquad \ell\asymp X/m=Q^{1+o(1)}/m.
\]

For fixed `m`, the reciprocal phase is a reciprocal-prime phase in `ell` modulo `u`; the numerator can be swallowed by the maximum in (7.1) on the primitive slice.  The physical semiprime moduli form only a subset of all `u~U`, so enlarging to the full modulus family is legal for an upper bound.  Ordered `(p_1,p_2)` factorization has bounded multiplicity after fixing `s` and a separated cell.

If the tail is restored by absolute values over `m<=T`, the first Fouvry--Shparlinski term gives

\[
U^{13/10}Q^{3/5}
\sum_{m\le T}m^{-3/5}
\ll
U^{13/10}Q^{3/5}T^{2/5},
\tag{8.1}
\]

and the second gives

\[
U^{13/12}Q^{5/6}
\sum_{m\le T}m^{-5/6}
\ll
U^{13/12}Q^{5/6}T^{1/6}.
\tag{8.2}
\]

Since

\[
T=Q^{\gamma+o(1)},
\qquad \gamma=\frac1{4k},
\]

the `Q` exponents are

\[
\boxed{
E_1=\frac{13}{5}\beta+\frac35+\frac{2\gamma}{5},
}
\tag{8.3}
\]

and

\[
\boxed{
E_2=\frac{13}{6}\beta+\frac56+\frac\gamma6.
}
\tag{8.4}
\]

Both are increasing in `beta`.  At the most favorable M2 edge `beta=4/7`, even before the positive tail-restoration terms,

\[
\frac{13}{5}\frac47+\frac35
=\frac{73}{35}
=2+\frac3{35},
\tag{8.5}
\]

and

\[
\frac{13}{6}\frac47+\frac56
=\frac{29}{14}
=2+\frac1{14}.
\tag{8.6}
\]

Hence

\[
\boxed{
E_1>2+\frac3{35},\qquad E_2>2+\frac1{14}
}
\tag{8.7}
\]

throughout the entire M2 interval, with still larger exponents after tail restoration.

This is a fixed-power miss.  Semiprime support or prime-density logarithms cannot repair it.

The audit is deliberately favorable to the theorem: it ignores every inherited positive polylogarithmic restoration cost, treats `s` as subpower, and tests the primitive numerator slice.  Therefore (7.1) is not a black-box solution of G1055.

---

## 9. Original conductor-modulus orientation is worse

One can instead avoid G926 reciprocity and apply (7.1) with the varying conductor `r~Q` as modulus and one physical prime, say `p_2~P=Q^beta`, as the reciprocal-prime variable.  Restoring the other physical prime `p_1` trivially costs `P` up to logarithms, while `H^{-1}` cancels the trivial `h` count.

The two resulting powers are

\[
F_1=\frac{13}{10}+\frac35\beta+\beta
=\frac{13}{10}+\frac85\beta,
\tag{9.1}
\]

and

\[
F_2=\frac{13}{12}+\frac56\beta+\beta
=\frac{13}{12}+\frac{11}{6}\beta.
\tag{9.2}
\]

At `beta=4/7`,

\[
F_1=\frac{31}{14}>2,
\qquad
F_2=\frac{179}{84}>2.
\tag{9.3}
\]

Thus the original-modulus attachment has an even larger fixed-power deficit.

This confirms that the missing theorem is not obtained by merely choosing the other obvious Fouvry--Shparlinski orientation.

---

## 10. Weakest sufficient successor theorem

The positive-density theorem shows that a successor does **not** need a spectacular power saving.  It needs a genuinely new negative logarithm before level positivity.

Let `E_{s,k,a}` denote the exact G992 nonsmooth low-entropy survivor on one `r~X=Q/s` shell, including all inherited unit/mask/root-number/kappa data.  A sufficient theorem is the following.

### Bounded-skeleton reciprocal target

For some fixed `eta>0`, uniformly over every legal separated physical cell and fixed adversarial even target `N`, prove

\[
\boxed{
\left|
\sum_{r\in E_{s,k,a}}
\mu(r)\Xi_{r,s}
\sum_{h\asymp H}\sum_{p_1,p_2\asymp P}
W_{r,s}(h,p_1,p_2)
 e_r(C_{r,s,N}h\overline{p_1p_2})
\right|
\ll
L^{-\eta}
\sum_{r\in E_{s,k,a}}
\frac{P\sqrt{Hr}}{\log P},
}
\tag{10.1}
\]

with the saving produced before any positive direct-sum/level norm spends `mu(r)`.

After the exact G868 lift and physical restoration, (10.1) gives a clean `Q^2L^{-eta}` gain.  If the inherited tensor/endpoint restoration costs `L^{C_rest}`, then one needs simply

\[
\eta>C_{rest}+\delta
\]

to obtain a final `Q^2L^{-delta}` component theorem.

Equation (10.1) is intentionally only logarithmically stronger than the current boundary.  It is therefore a weaker requirement than any power-saving Fouvry--Shparlinski replacement.

### More structural reciprocal form

On the positive-density one-giant core, G926 reciprocity rewrites the hard variable as

\[
\mu(\ell m)e_u(-B h\overline{\ell m})
=-\mu(m)e_u(-B h\bar\ell\bar m),
\qquad u=s p_1p_2.
\tag{10.2}
\]

Thus a more specialized theorem may act jointly on

\[
(m,\ell,p_1,p_2,h)
\]

with `m<=T`, `P^+(m)>Y`, and `ell~X/m`.  Crucially it must exploit either the `mu(m)` tail sign or genuine bilinear reciprocal cancellation between `m` and `ell`; an `L^1` modulus-average theorem that restores `m` positively is too weak by Section 8.

For general bounded skeleton `A`, designate one canonical giant prime `ell|A` and absorb the remaining at most `k-2` giant primes into a bounded-complexity auxiliary skeleton.  Uniformity in that auxiliary skeleton plus one-count dyadic scale restoration is enough to cover the full G992 survivor.

This is the sharpest successor interface obtained by G1055.

---

## 11. Why repeated largest-prime peeling is not a solution

One might continue

\[
m=q_1m_1,
\qquad q_1=P^+(m),
\]

then peel

\[
m_1=q_2m_2,
\qquad q_2=P^+(m_1),
\]

and so on until the remainder is `Y`-smooth.

The positive-density core shows why this does not by itself solve the problem.  The tail set `m<=T` with `P^+(m)>Y` has harmonic mass `>>log X`.  Peeling its prime factors is a deterministic bijective reparameterization.  If every resulting state is bounded positively, the total harmonic mass is restored.

A bounded number of peeled primes can create fixed-omega sparsity on individual sectors, but the complementary unbounded peel depth restores the same high-factor-count/low-entropy phenomenon one level lower.  The obstruction is therefore recursive unless cancellation is used.

This is the exact sense in which G1055 terminates the deterministic-decomposition branch.

---

## 12. Diagnostics

`outputs/G1055/checker.py` verifies:

- the skeleton exponent inequality
  \[
  1-\frac1{4k}\ge\frac12+\frac3{4k}
  \quad(k\ge2);
  \]
- the exact Fouvry--Shparlinski reciprocal-orientation gaps
  \[
  3/35,\qquad 1/14;
  \]
- the original-orientation endpoint powers
  \[
  31/14,\qquad 179/84;
  \]
- the elementary squarefree harmonic union bound `3/4`;
- numerical sanity of the Dusart-derived dyadic prime lower bound.

Output:

```text
GIANT_SKELETON_EXPONENT_IDENTITY_PASS
FS_RECIPROCITY_GAP_TERM1 3/35
FS_RECIPROCITY_GAP_TERM2 1/14
FS_DIRECT_EXPONENTS 31/14 179/84
SQUAREFREE_HARMONIC_UNION_BOUND 3/4
DUSART_DYADIC_LOWER_SANITY_PASS
ALL_G1055_DIAGNOSTICS_PASSED
```

Finite diagnostics are not used as proof of the infinite statements.

---

## 13. Claim ledger

| Claim | G1055 status |
|---|---|
| G992 low-entropy survivor has exact `A q m'` form | **frozen/hash-valid input** |
| G868 clean unrestricted conductor wall is `Q^2` | **frozen/hash-valid input** |
| G926 reciprocity modulus is `u=s p1 p2` | **frozen/hash-valid input** |
| one-giant family `r=ell m`, `m<T/2`, is inside G992 survivor | **NEW proved lemma** |
| admissible nonsmooth squarefree tails have harmonic mass `>> log X` | **NEW proved lemma** |
| nonsmooth low-entropy survivor contains `>>X` conductors | **NEW proved lemma** |
| conductor-density counting can delete the full survivor | **NO; refuted by positive density** |
| repeated deterministic peeling + positivity can manufacture a global log | **NO; structural obstruction** |
| Fouvry--Shparlinski 2011 Thm 3.3 applies to arbitrary integer moduli | **PRIMARY SOURCE VERIFIED** |
| G926-reciprocity black-box F-S attachment reaches `Q^2` | **NO; fixed-power deficit >= `Q^(1/14-o(1))`** |
| original conductor-modulus F-S orientation reaches `Q^2` | **NO; worse fixed-power deficit** |
| a logarithmic signed bounded-skeleton reciprocal theorem would suffice | **YES; exact successor interface** |
| such a theorem is currently proved here | **NO / OPEN** |
| M2 closed | **NO** |
| binary Goldbach proved | **NO — OPEN** |

---

## 14. Provenance

Directly read project inputs:

```text
4af50b1e93c0e7991aac7811a36c88dd7216e407022b6fa3c74e2b9ed4abc9d9  tasks/G1055.md
67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3  00_RESEARCH_PROTOCOL.md
ba3d09e7856d6f31340bf477c31126254d1f44231fea873711aebe0f08e67faa  G992 RESULT
38a68e2fd3161a88b6a3f11a679bcd53ec6da307a6470744bd7badddf8fc397f  G926 RESULT
215b6272bea1857b3233c20187736eb464eeadd418e233a1a1324e202c16ac3a  G868 RESULT
```

Primary external sources checked:

1. Pierre Dusart, *Explicit estimates of some functions over primes*, Ramanujan Journal 45 (2018), 227--251, DOI `10.1007/s11139-016-9839-4`; current Section 5 prime-counting bounds checked against the author's publication page and correction notice.  Cached earlier primary TeX used for direct formula inspection:
   `outputs/G766/sources/Dusart_Estimates2.tex`, SHA-256
   `684c06ddd78deb4b7a7a6d0b3d275fc9fb3d8c1cca6e3acb8cdd8c9d9763befc`.
2. Étienne Fouvry and Igor E. Shparlinski, *On a ternary quadratic form over primes*, Acta Arith. 150 (2011), 285--314, DOI `10.4064/aa150-3-5`, Theorem 3.3.  Cached primary PDF SHA-256
   `DFF49B00D5E506A73ECFEAB2FD4AB3CCFDC8ED6F5774C939538EBFEDAE707CFF`.

No target averaging.  No Lean/lake.  No push.  All G1055 writes are confined to `outputs/G1055`.

---

## Parent-facing conclusion

G1055 closes an important ambiguity in the G992 branch.

The low-entropy nonsmooth survivor is not merely a small pathological residue waiting for a finer counting partition.  It contains a positive-density family with one giant prime `ell` and a squarefree nonsmooth tail `m<T/2`.  The tail has harmonic mass `>>log X`; the prime-completion factor contributes the reciprocal `1/log X`; the two exactly cancel in conductor density, producing `>>X` legal survivor conductors.  Thus the one-log ceiling observed in G992 is not an artifact of a weak upper bound.  On this branch, pure sparsity is genuinely exhausted.

This also explains what the next theorem must do.  On the one-giant core, `mu(ell m)=-mu(m)`: the giant skeleton carries no useful sign, and the hard oscillation sits in the mesoscopic nonsmooth tail together with the reciprocal phase.  Repeated deterministic largest-prime peeling merely reparameterizes that mass unless some sign or reciprocal cancellation is used before positivity.

The closest arbitrary-modulus reciprocal-prime theorem, Fouvry--Shparlinski 2011 Theorem 3.3, does not bridge the gap in either natural orientation.  After G926 reciprocity its best term is still at least `Q^(2+1/14-o(1))` even before tail and restoration costs; the original conductor-modulus orientation is worse.  Therefore a black-box application of that theorem is ruled out.

The correct successor is now narrow: prove a logarithmic, vector-valued bounded-skeleton reciprocal estimate on the exact physical semiprime-modulus packet, retaining `mu(m)`, `h,p1,p2`, masks and the fixed target until the saving is produced.  Only a negative logarithm beyond the G868 majorant is required; a power saving is unnecessary.

\[
\boxed{\textbf{M2 remains OPEN. Goldbach remains OPEN.}}
\]
