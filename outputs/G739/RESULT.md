# G739 RESULT — centered composite divisor-shell covariance on `N-jp1p2`

Date: 2026-09-01
Durable child: `goldbach-g739-260831`
Logical session: `s_51c7a231535fa54fc6bddfc4`

## Verdict

\[
\boxed{\textbf{NEW CLEAN-LAYER COMPONENT DELETION + EXACT NEAR-FULL-ACTIVE HARD-COLLAR REDUCTION; M2 OPEN}}
\]

Starting from the frozen G712 gcd-one squarefree-composite centered core, G739 proves a new pre-positivity decomposition and a genuine component deletion.

Let

\[
L=\log N,
\qquad
Q=N^{1/2},
\qquad
P^2=QH,
\qquad
J=Q/H,
\qquad
JP^2=Q^2=N.
\]

On the clean gcd-one unit packet, put

\[
M=N-jp_1p_2,
\qquad
(q,j)=1,
\qquad
(Njp_1p_2,q)=1,
\]
with `q~Q` squarefree composite. The G712 arithmetic factor is

\[
\mu(q)\left(1_{q\mid M}-\frac1{\phi(q)}\right).
\]

G739 proves the exact active-subset identity

\[
\boxed{
\mu(q)\left(1_{q\mid M}-\frac1{\phi(q)}\right)
=
\sum_{ab=q\atop a>1}
\mu(a)\Delta_a(M)\frac{\mu(b)}{\phi(b)},
}
\tag{739.1}
\]

where

\[
\Delta_p(M):=1_{p\mid M}-\frac1{p-1},
\qquad
\Delta_a(M):=\prod_{p\mid a}\Delta_p(M).
\]

The factor `a` is the set of local centered constraints selected from the CRT product, while `b=q/a` is the complementary signed factor.

The key new observation is that for fixed `a,b,p_1,p_2`, the function `Delta_a(N-jp_1p_2)` has exact mean zero over reduced `j mod a`. Even after retaining `(j,b)=1`, one has the endpoint-uniform estimate

\[
\boxed{
\max_X
\left|
\sum_{j\le X\atop(j,ab)=1}
\Delta_a(N-jp_1p_2)
\right|
\le
2^{\omega(a)}\tau(b).
}
\tag{739.2}
\]

This remains true with a smooth j-weight at the cost of its sup norm plus total variation.

Averaging the divisor factors globally, rather than taking their worst-case `N^{o(1)}` maxima, converts (739.2) into a genuine logarithmic deletion. For a clean separated tensor/localizer cell with fixed logarithmic seminorm budgets, and for every prescribed fixed `R>0`, there exists a fixed `B=B(R,\text{cell})` such that the complete active-subset range

\[
\boxed{1<a\le J L^{-B}}
\]

contributes

\[
\boxed{
\ll Q^2L^{-R}.
}
\tag{739.3}
\]

Thus this range is arbitrary-fixed-log negligible on the clean gcd-one core.

The surviving active states satisfy

\[
\boxed{a>J L^{-B},\qquad b=q/a\ll H L^B.}
\tag{739.4}
\]

This is the new G739 hard-collar reduction. On the M2 strip, `H=Q^{2\beta-1}` with `1/7<2\beta-1<1/6`, so the complement is at most a small fixed power of `Q` up to logarithms, while the active modulus carries almost all of the physical conductor.

There is an exact character form. On the clean unit packet, for odd squarefree `a`,

\[
\boxed{
\Delta_a(N-jp_1p_2)
=
\frac1{\phi(a)}
\sum_{\chi\bmod a}^{*}
\chi(jp_1p_2\overline N),
}
\tag{739.5}
\]

where `*` denotes primitive characters. Hence the remaining clean shell is exactly a near-full-conductor primitive-character covariance

\[
\boxed{
\sum_{ab\asymp Q\atop a>J L^{-B}}
\frac{\mu(a)\mu(b)}{\phi(a)\phi(b)}
\sum_{\chi\bmod a}^{*}
\sum_{j,p_1,p_2}
A_{ab,j,p_1,p_2}
\chi(jp_1p_2\overline N),
\qquad b\ll H L^B.
}
\tag{739.6}
\]

The full-active face `b=1,a=q` remains. Therefore G739 does not delete the whole centered composite packet.

The theorem in (739.3) is a **clean-layer component theorem**. It is not automatically uniform through every nonsmooth Route249/G571 descendant congruence mask. Full descendant restoration and the hard collar (739.6) remain open.

\[
\boxed{\text{M2 remains OPEN. Binary Goldbach remains OPEN.}}
\]

---

## 1. Evidence status and starting point

G739 obeys the task's evidence-status restriction.

### Frozen evidence used

`outputs/G712/RESULT.md` was read directly and was read-only/frozen when inspected. Its SHA-256 is

```text
8298700637e4c7f304dfab5b03a73ecb580f293074c209b90b190b281dd58dca
```

G712 proves, modulo the already-certified arbitrary-log conductor-lift tail, that the squarefree-composite M2 packet collapses to

1. a gcd-one squarefree-composite physical core;
2. a prime reduced-modulus boundary;
3. exact cancellation of the `g>1` composite reduced-modulus interiors.

On the gcd-one core its centered arithmetic factor is exactly

\[
\boxed{
\mu(q)\left(1_{q\mid N-jp_1p_2}-\frac1{\phi(q)}\right),
\qquad (q,j)=1.
}
\tag{739.7}
\]

G712 also proves that positive divisor switching is exactly critical because

\[
JP^2=Q^2=N.
\]

### G696 status

`outputs/G696/RESULT.md` was read only as **provisional planning evidence**, exactly as required by the G739 task. When G739 inspected it, the current file was not frozen/read-only. None of the new G739 proofs below depends on promoting G696 to certified evidence.

G696's provisional centered CRT formula is consistent with the independently derived identities below, but it is not used as proof of them.

### Other frozen/project context

Frozen G711 and G695 were read for the already-known cross-factor-scale positive-norm saturation and prescribed-factor component context. Route365/367 were read only as maintained/candidate frontier summaries.

---

## 2. Exact active-subset centered CRT identity

Fix squarefree `q`. For every `p|q`, define

\[
\Delta_p(M)=1_{p\mid M}-\frac1{p-1}.
\]

Then

\[
(p-1)1_{p\mid M}=1+(p-1)\Delta_p(M).
\]

Since `q` is squarefree,

\[
1_{q\mid M}
=
\frac1{\phi(q)}
\prod_{p\mid q}\left(1+(p-1)\Delta_p(M)\right).
\]

Subtract the all-principal term `1/phi(q)`. Expanding nonempty prime subsets and writing their product as `a`, with complementary factor `b=q/a`, gives

\[
1_{q\mid M}-\frac1{\phi(q)}
=
\sum_{ab=q\atop a>1}
\frac{\phi(a)}{\phi(q)}\Delta_a(M)
=
\sum_{ab=q\atop a>1}
\frac{\Delta_a(M)}{\phi(b)}.
\]

Multiplying by `mu(q)=mu(a)mu(b)` proves (739.1):

\[
\mu(q)\left(1_{q\mid M}-\frac1{\phi(q)}\right)
=
\sum_{ab=q\atop a>1}
\mu(a)\Delta_a(M)\frac{\mu(b)}{\phi(b)}.
\]

This is an exact algebraic identity. No averaging and no external theorem is used.

The representation is useful only before positivity. If the `a`-family is immediately replaced by absolute values, it can carry essentially the divisor mass of `M`, which is not uniformly bounded by any fixed power of `log N`. G739 therefore never promotes a statewise complementary-Mobius saving to a whole-family saving by absolute `a` restoration.

**Classification:** `proved_lemma`.

---

## 3. Exact reduced-`j` zero mean

Let `q=ab` with `(a,b)=1`, and fix the physical semiprime

\[
u=p_1p_2.
\]

On the clean gcd-one unit packet

\[
(Nu,ab)=1.
\]

For any `d|b`, multiplication by `ud` permutes the reduced residues modulo `a`.

Consider first one prime `p|a`. As `r` runs over reduced residues modulo `p`, exactly one residue satisfies

\[
p\mid N-udr.
\]

At that residue

\[
\Delta_p=1-\frac1{p-1}=\frac{p-2}{p-1},
\]

while at the other `p-2` reduced residues

\[
\Delta_p=-\frac1{p-1}.
\]

Therefore

\[
\sum_{r\bmod p\atop(r,p)=1}\Delta_p(N-udr)=0
\tag{739.8}
\]

and

\[
\sum_{r\bmod p\atop(r,p)=1}
|\Delta_p(N-udr)|
=2\frac{p-2}{p-1}
\le2.
\tag{739.9}
\]

CRT multiplies these local identities. Hence

\[
\boxed{
\sum_{r\bmod a\atop(r,a)=1}
\Delta_a(N-udr)=0,
}
\tag{739.10}
\]

and

\[
\boxed{
\sum_{r\bmod a\atop(r,a)=1}
|\Delta_a(N-udr)|
\le2^{\omega(a)}.
}
\tag{739.11}
\]

Now define

\[
E_{a,b}(X)
=
\sum_{j\le X\atop(j,ab)=1}
\Delta_a(N-ju).
\]

Open the complementary coprimality condition:

\[
1_{(j,b)=1}=
\sum_{d\mid(j,b)}\mu(d).
\]

Thus

\[
E_{a,b}(X)
=
\sum_{d\mid b}\mu(d)
\sum_{k\le X/d\atop(k,a)=1}
\Delta_a(N-udk).
\]

For each `d`, every complete reduced-residue block modulo `a` vanishes by (739.10); one incomplete block remains and is bounded by (739.11). Therefore

\[
\boxed{
|E_{a,b}(X)|
\le2^{\omega(a)}\tau(b).
}
\tag{739.12}
\]

Abel summation immediately gives the weighted version

\[
\left|
\sum_{j\atop(j,ab)=1}
W(j)\Delta_a(N-ju)
\right|
\ll
\bigl(\|W\|_\infty+\operatorname{Var}W\bigr)
2^{\omega(a)}\tau(b).
\tag{739.13}
\]

This is the central new cancellation mechanism in G739.

**Classification:** `proved_lemma`.

---

## 4. Global divisor averages turn the endpoint bound into a fixed-log theorem

A hostile point is essential here: one must **not** replace

\[
2^{\omega(a)}\tau(b)
\]

by its worst-case `N^{o(1)}` bound. The required gain appears only after summing the physical family globally.

Fix one clean separated tensor/localizer cell. Assume its `j`-weight has

\[
\|W\|_\infty+\operatorname{Var}W
\ll L^{C_J}
\tag{739.14}
\]

for a fixed `C_J`, and the total absolute mass of the two prime-supported coefficients is

\[
\ll P^2L^{-2+C_P}
\tag{739.15}
\]

for a fixed `C_P`. The `L^{-2}` is the natural density of the two physical prime boxes. Any further fixed tensor/localizer powers may simply be included in `C_J+C_P`.

Let `A_0<=J` and restrict (739.1) to `a<=A_0`. From (739.13), the absolute post-`j` contribution is bounded by

\[
L^{C_J}
\sum_{a\le A_0}2^{\omega(a)}
\sum_{b\asymp Q/a}
\frac{\tau(b)}{\phi(b)}.
\tag{739.16}
\]

The needed average bounds are elementary.

First,

\[
2^{\omega(a)}\le\tau(a),
\]

so

\[
\sum_{a\le A_0}2^{\omega(a)}
\ll A_0L.
\tag{739.17}
\]

For squarefree `b`,

\[
\frac b{\phi(b)}
=
\prod_{p\mid b}\frac p{p-1}
\le2^{\omega(b)}
=
\tau(b).
\]

Hence

\[
\frac{\tau(b)}{\phi(b)}
\le
\frac{\tau(b)^2}{b}
\le
\frac{d_4(b)}b.
\tag{739.18}
\]

The elementary ordered-factor count

\[
\sum_{n\le X}d_4(n)\ll X(1+\log X)^3
\tag{739.19}
\]

therefore gives, uniformly on every dyadic `b`-range,

\[
\sum_{b\asymp B}\frac{\tau(b)}{\phi(b)}
\ll L^3.
\tag{739.20}
\]

Insert (739.17)--(739.20) into (739.16), and then restore the two-prime coefficient mass (739.15). The small-active clean contribution satisfies

\[
\boxed{
\mathcal C_{\rm small}(A_0)
\ll
A_0P^2L^{C_J+C_P+2}.
}
\tag{739.21}
\]

Now choose

\[
A_0=J L^{-B}.
\]

Since `JP^2=Q^2`,

\[
\boxed{
\mathcal C_{\rm small}(J L^{-B})
\ll
Q^2L^{-B+C_J+C_P+2}.
}
\tag{739.22}
\]

For every desired fixed `R>0`, choose a fixed

\[
B\ge C_J+C_P+R+2
\]

plus any explicitly declared fixed localizer/restoration budget. Then

\[
\boxed{
\mathcal C_{\rm small}(J L^{-B})
\ll Q^2L^{-R}.
}
\tag{739.23}
\]

This is a genuine new G739 component deletion. It is stronger than the requested single extra logarithm on this range.

### Scope guard

The proof uses a clean `j`-weight with controlled variation and the exact unit mask `(j,q)=1`. A descendant condition that introduces additional nonsmooth congruence restrictions in `j` can destroy the exact complete-block cancellation (739.10). G739 therefore does not claim automatic extension of (739.23) through every Route249/G571 descendant state.

**Classification:** `proved component theorem on the clean gcd-one centered core`.

---

## 5. Exact hard collar after the deletion

The undeleted active states satisfy

\[
a>J L^{-B}.
\]

Since `q=ab~Q`,

\[
b\ll\frac{Q}{J}L^B
=H L^B.
\]

Thus

\[
\boxed{
a>J L^{-B},\qquad b\ll H L^B.}
\tag{739.24}
\]

On the maintained M2 strip

\[
\frac47<\beta<\frac7{12},
\qquad
H=Q^{2\beta-1},
\]
so

\[
Q^{1/7}<H<Q^{1/6}
\]

up to endpoint conventions. Therefore the complementary factor is much shorter than the conductor.

This is not merely a dyadic largest-prime-factor statement. It comes from the **centered projector itself**: after all active subsets shorter than the common frequency have been canceled in `j`, only the near-full-active centered subsets remain.

The state `b=1,a=q` is part of this collar. No complementary Möbius sum exists on that face. Consequently a proof that uses only cancellation in `b` cannot close the whole core.

**Classification:** `proved clean-layer reduction`.

---

## 6. Exact primitive-character interpretation of the hard collar

On the clean unit packet, multiplicative character orthogonality gives a more conceptual form of the active factor.

At one prime `p|a`, the centered point mass on the reduced residue group is

\[
1_{j\equiv Nu^{-1}\ (p)}-\frac1{p-1}
=
\frac1{p-1}
\sum_{\chi_p\ne\chi_{0,p}}
\chi_p(ju\overline N).
\]

Taking the product over the distinct primes dividing squarefree `a`, the characters which are nonprincipal at every local prime are exactly the primitive characters modulo `a`. Thus

\[
\boxed{
\Delta_a(N-ju)
=
\frac1{\phi(a)}
\sum_{\chi\bmod a}^{*}
\chi(ju\overline N).
}
\tag{739.25}
\]

For squarefree odd `q`, nonprincipal characters modulo `q` therefore partition by primitive conductor `a|q`, `a>1`. The finite count identity is

\[
\sum_{a\mid q\atop a>1}\phi^*(a)
=
\phi(q)-1,
\qquad
\phi^*(a)=\prod_{p\mid a}(p-2).
\tag{739.26}
\]

Combining (739.1) and (739.25), the hard collar is exactly

\[
\boxed{
\begin{aligned}
\mathcal H_B(N)
={}&
\sum_{ab\asymp Q\atop a>J L^{-B}}
\frac{\mu(a)\mu(b)}{\phi(a)\phi(b)}
\sum_{\chi\bmod a}^{*}
\sum_{j\asymp J}
\sum_{p_1,p_2\asymp P}
A_{ab,j,p_1,p_2}\\
&\qquad\qquad\qquad\times
\chi(jp_1p_2\overline N),
\qquad b\ll H L^B,
\end{aligned}
}
\tag{739.27}
\]

with all clean unit/localizer conditions retained.

Equation (739.27) is a useful successor interface: it converts the remaining centered divisor-shell problem into a near-full-conductor primitive-character covariance, but it does not estimate that covariance.

**Classification:** `proved exact identity / theorem interface`.

---

## 7. A complementary `mu/phi` Mertens lemma

G739 also independently establishes an auxiliary signed-complement lemma. It is not needed for the elementary proof of (739.23), but it describes a possible route inside the collar.

### Lemma G739.A

Fix `A,K>0` and a smooth compactly supported dyadic weight `W` with fixed derivative/variation bounds. Uniformly for every nonzero integer `C` satisfying

\[
|C|\le X^K,
\]

one has

\[
\boxed{
\sum_{(n,C)=1}
\frac{\mu(n)}{\phi(n)}W(n/X)
\ll_{A,K,W}
(\log X)^{-A}.
}
\tag{739.28}
\]

### Proof sketch with exact source interface

On Möbius support,

\[
\frac n{\phi(n)}
=
\sum_{d\mid n}\frac1{\phi(d)},
\]
so

\[
\frac{\mu(n)}{\phi(n)}
=
\sum_{dm=n\atop(d,m)=1}
\frac{\mu(d)}{d\phi(d)}\frac{\mu(m)}m.
\tag{739.29}
\]

For the target-sieved inner Möbius sum use the exact convolution

\[
f_T(n):=\mu(n)1_{(n,T)=1}
=\mu*h_T,
\tag{739.30}
\]

where `h_T` is supported on integers all of whose prime factors divide `T`. Its reciprocal mass is a fixed power of `log X` for polynomial `T`, while a Rankin split gives a super-logarithmically small `d>X^{1/2}` tail.

For the remaining bare Möbius sum, G739 directly read Murty--Vatwani Proposition 3, which gives maximal-endpoint root-minus-fixed-logarithms Bombieri--Vinogradov for `mu`; modulus `1` gives arbitrary fixed logarithmic Mertens cancellation at every scale. Partial summation gives the required `mu(m)/m` bound. Finally

\[
\sum_d\frac1{d\phi(d)}<\infty,
\]

and the large `d` tail is fixed-power small. This proves (739.28).

### Why this does not close the collar

For fixed `a,chi,j,p_1,p_2`, the complement `b` in (739.27) indeed retains `mu(b)/phi(b)`. But applying (739.28) statewise and then estimating the entire `a,chi,j,p_1,p_2` family positively destroys the cancellation which reconstructed the sparse centered incidence. The resulting character family is power-wasteful, not merely logarithmically wasteful.

Thus a successful use of (739.28) must be a **joint** theorem coupling complementary Möbius cancellation with the primitive-character covariance; a statewise estimate followed by triangle inequality is invalid as a whole-M2 argument.

**Classification:** `proved lemma, literature-dependent only through the directly inspected Murty--Vatwani Proposition 3`; whole-collar application remains open.

---

## 8. Hostile mechanism tests

### 8.1 Ramaré/log-derivative prime extraction

For squarefree `q`,

\[
\boxed{
\mu(q)\log q
=-\sum_{p\mid q}\mu(q/p)\log p.
}
\tag{739.31}
\]

This identity is exact. But on every fixed-power prime-factor scale, `log p` is comparable to `log q`, so the apparent division by `log q` is canceled by the inserted `log p`. Freeing the factor scale returns the same cross-scale problem. No unrestricted `L^{-1}` is created.

This agrees with frozen G711's positive direct-sum saturation.

### 8.2 Central divisor complement

Writing the incidence as

\[
qm+jp_1p_2=N,
\qquad q,m\asymp Q,
\]

suggests pairing `q` with `m=M/q`. If `M` is squarefree,

\[
\boxed{
\mu(M/q)=\mu(M)\mu(q).
}
\tag{739.32}
\]

Therefore the pair cancels only for `mu(M)=-1`; for `mu(M)=+1` it reinforces. Divisor complement is not an unconditional cancellation mechanism. A useful theorem would need genuine parity-sensitive covariance in the reflected values `N-jp_1p_2`.

### 8.3 Positive mean-square / additive-combinatorial norm

The localized signed divisor coefficient

\[
A_Q(M)=\sum_{q\asymp Q}\mu(q)1_{q\mid M}
\]

has a positive second moment with the natural `q_1=q_2` diagonal. Cauchy/Parseval therefore erases the physical Möbius sign exactly where the required extra logarithm would have to arise.

The character version (739.27) has the same issue. The product of physical lengths satisfies

\[
JP^2=Q^2,
\]

so a standard positive character large sieve is conductor-square critical. It gives a useful benchmark, not the missing extra logarithm.

### 8.4 Titchmarsh / BFI-style dispersion interface

G739 directly inspected the primary TeX of Assing--Blomer--Li, *Uniform Titchmarsh divisor problems*. Their Type-II dispersion machinery is powerful for its stated shifted-prime/Titchmarsh geometry, but the moving large modulus variables carry structured smooth weights after a specific transformation. The physical `mu(q)` centered squarefree-composite shell in (739.7)/(739.27) is not a literal arbitrary-coefficient slot of the published theorem.

Similarly, the classical BFI/well-factorable paradigm is not a black-box theorem for an unrestricted signed `mu(q)` coefficient on this fixed-reflection shell. Replacing `mu(q)` by a positive/well-factorable majorant would erase the very cross-conductor interference sought here.

No external Titchmarsh/BFI theorem is used positively in G739.

---

## 9. Exact remaining theorem after G739

The new clean hard collar is (739.27):

\[
\sum_{ab\asymp Q\atop a>J L^{-B},\ b\ll H L^B}
\frac{\mu(a)\mu(b)}{\phi(a)\phi(b)}
\sum_{\chi\bmod a}^{*}
\sum_{j,p_1,p_2}
A_{ab,j,p_1,p_2}
\chi(jp_1p_2\overline N).
\]

A sufficient successor theorem is any bound giving a true additional fixed negative logarithm on this collar, uniformly for fixed adversarial `N` and the exact legal descendant/localizer class, before any positive norm erases the signs. In the G712 counting normalization, a clean target is

\[
\boxed{
\mathcal H_B(N)
\ll Q^2L^{-2-\delta}
}
\tag{739.33}
\]

for some fixed `delta>0` after all declared fixed restoration logs are charged. A one-full-log version `Q^2L^{-3}` is cleaner.

Equation (739.33) must see jointly

- the physical `mu(a)mu(b)` signs;
- the primitive-character packet modulo the large active conductor `a`;
- the common frequency `j~J`;
- both physical prime variables;
- the small complement `b<=HL^B`;
- all exact numerator/coprimality descendants.

Statewise complementary-Möbius cancellation followed by a positive character norm is insufficient; so is a positive largest-prime-factor decomposition.

No theorem establishing (739.33) is proved here.

---

## 10. Exact finite diagnostics

`outputs/G739/checker.py` verifies only finite algebra/bookkeeping. The final run reports

```text
G739 EXACT DIAGNOSTICS PASS
active_subset_identity_cases 23433
reduced_j_mean_zero_cases 27455
coprimality_discrepancy_cases 1455
ramare_identity_cases 182
complement_parity_cases 604
primitive_character_count_cases 203
finite checks are diagnostic only
```

The checker tests

- the exact active-subset identity (739.1);
- reduced-`j` zero mean and local `L^1` bound;
- the endpoint discrepancy with complementary coprimality;
- the Ramaré identity;
- complement-Möbius parity;
- the primitive-conductor character-count partition (739.26).

These computations are diagnostic only. The infinite identities and component estimate are proved above.

---

## 11. Claim ledger

| Claim | G739 status |
|---|---|
| frozen G712 centered composite-state collapse | **frozen input** |
| G696 promoted to certified evidence | **NO; provisional planning only** |
| exact active-subset CRT identity (739.1) | **PROVED** |
| exact reduced-`j` mean zero (739.10) | **PROVED** |
| endpoint bound (739.12) | **PROVED** |
| global average divisor factors cost only fixed logs | **PROVED** |
| `a<=J L^-B` clean component arbitrary-fixed-log negligible | **PROVED COMPONENT THEOREM** |
| remaining clean shell has `a>J L^-B`, `b<<H L^B` | **PROVED REDUCTION** |
| primitive-character representation (739.25)--(739.27) | **PROVED** |
| smooth target-uniform `mu/phi` Mertens (739.28) | **PROVED, MV-dependent** |
| statewise `b` cancellation plus triangle over active character states closes M2 | **NO** |
| Ramaré prime extraction gives a free log | **NO** |
| divisor-complement pairing always cancels | **NO** |
| positive mean-square/large-sieve retains physical Möbius interference | **NO** |
| ABL/BFI theorem literally proves the hard collar | **NO literal attachment used/found** |
| automatic restoration through every nonsmooth descendant | **OPEN** |
| hard collar (739.33) | **OPEN** |
| whole M2 | **OPEN** |
| binary Goldbach | **OPEN** |

---

## 12. Provenance

Controlling project files read directly include

```text
67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3  00_RESEARCH_PROTOCOL.md
e3272340440594c4178be872b8b88850e83c0162831c07d331041f00482fac07  tasks/G739.md
8298700637e4c7f304dfab5b03a73ecb580f293074c209b90b190b281dd58dca  outputs/G712/RESULT.md
a5d822b476709932cdcc3124f8b50b38bed3b67ed347f8c34589a9c82d3fc814  outputs/G696/RESULT.md  [provisional evidence only]
28299184bf3433bd08ef1ca9f6caacf7791670a7adff25ee997928a14a0b1d76  outputs/G711/RESULT.md
492530726645317a9817a6ef7a7a758e9f24279d5e1c50f581b3cdfcfdd0b76a  outputs/G695/RESULT.md
```

Positive external theorem read directly:

- M. Ram Murty and Akshaa Vatwani, *A remark on a conjecture of Chowla*, J. Ramanujan Math. Soc. 33 (2018), 111--123, Proposition 3. G739 read the primary text copy `outputs/G644/sources/murty_vatwani_chowla.txt`, SHA-256
  `3fcda2c3e936d66ae4280565d9fc0783b6a41a21f2a721dfc15c872fe28acf61`.

Primary source inspected for a no-attachment comparison:

- Edgar Assing, Valentin Blomer, Junxian Li, *Uniform Titchmarsh divisor problems*, Adv. Math. 393 (2021), 108076; local primary TeX `literature/assing_blomer_li_2005.13915.tex`.

No withdrawn/corrected theorem is used positively. No target averaging is introduced. No Lean/lake command is run. No push is performed. All G739 writes are under `outputs/G739`.

---

## Parent-facing reusable statement

> **G739 centered-composite small-active deletion and hard collar.** On the frozen G712 clean gcd-one squarefree-composite core, write `M=N-jp1p2` and expand
> \[
> \mu(q)(1_{q|M}-1/\phi(q))
> =\sum_{ab=q,a>1}\mu(a)\Delta_a(M)\mu(b)/\phi(b).
> \]
> For fixed squarefree coprime `a,b` on the unit packet, `Delta_a(N-jp1p2)` has zero mean over reduced `j mod a`, and after retaining `(j,b)=1` its endpoint discrepancy is at most `2^{omega(a)}tau(b)`. Summing these divisor factors globally costs only fixed logarithms: `sum_{a<=A}2^{omega(a)}<<A log A` and `sum_{b~B}tau(b)/phi(b)<<log^3 B`. Hence, for every requested fixed log accuracy, choosing fixed `B` sufficiently large makes the complete range `a<=J(log N)^(-B)` arbitrary-fixed-log negligible on a clean separated tensor/localizer cell. The survivor is exactly `a>J(log N)^(-B)`, so `b=q/a<<H(log N)^B`. Moreover
> \[
> \Delta_a(N-jp1p2)=\phi(a)^{-1}\sum_{\chi\bmod a}^{*}\chi(jp1p2\bar N),
> \]
> so the remaining object is a near-full-conductor primitive-character covariance with a small complementary Möbius factor. The full-active face `b=1` survives. Standard positive large-sieve/Parseval, Ramaré prime extraction, divisor complement pairing and current Titchmarsh/BFI interfaces do not supply the missing log. Full descendant-uniform hard-collar control remains open. M2 and Goldbach remain OPEN.
