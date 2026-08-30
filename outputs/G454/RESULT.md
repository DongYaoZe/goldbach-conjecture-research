# G454 RESULT — short frequency splits off a fully controllable resonance, leaving a \(\sqrt K\) nonresonant barrier

Date: 2026-08-30  
Durable child: `goldbach-g454-260830`  
Logical session: `s_dfd77dbf7713f6a8f11f597c`

**Classification:** `proved_lemmas / certified_subcomponent / sharpened_open_theorem_target`. Goldbach remains **OPEN**.

## Verdict

For the hostile M1 three-prime fiber isolated by G407/G419,

\[
u=p\,t_1t_2,
\qquad
\kappa(u)=(\mu*\mu)(u)=-8,
\]

preserving the actual Route125 short frequency

\[
Q=N^{1/2},\qquad M=N^\beta,\qquad
H=M/Q=N^{\beta-1/2}
\]

does produce a genuinely new decomposition that is invisible after complete-frequency Parseval.

Write

\[
P=N^\tau,\qquad T_i=N^{\sigma_i},
\qquad PT_1T_2=M,
\]

with

\[
\frac47<\beta<\frac7{12},
\qquad
m_-:=2-3\beta\le\tau\le m_+:=4\beta-2,
\]

and on G419's hostile face choose

\[
\sigma_1=a-\varepsilon,
\qquad
\sigma_2=b-\tau+\varepsilon,
\]

where

\[
a=3\beta-\frac32,\qquad b=\frac32-2\beta,
\]

and `epsilon>0` is sufficiently small relative to the fixed cell margins. Then the exact primitive phase is

\[
\boxed{
 e_q\!\left(Nh\,\overline{p t_1t_2}\right)
 =e_q\!\left(N(h\overline{t_2})(\overline p\,\overline{t_1})\right).
}
\tag{1}
\]

The new conclusions are:

1. **Short-frequency collision rigidity.** Throughout M1,
   \[
   HT_2\ll N^{m_++o(1)}<N^{1/3+o(1)}\ll q.
   \]
   Therefore
   \[
   h_1\overline{t_2^{(1)}}\equiv h_2\overline{t_2^{(2)}}\pmod q
   \]
   lifts to the integer equality
   \[
   h_1t_2^{(2)}=h_2t_2^{(1)}.
   \]
   For distinct prime `t_2` this forces both primes to divide the corresponding frequencies. Hence, away from the explicit resonance `t_2|h`, the map
   \[
   (h,t_2)\longmapsto h\overline{t_2}\pmod q
   \]
   is injective.

2. **The resonant sector is actually deletable.** On `t_2|h`, write `h=k t_2`. Then
   \[
   \boxed{
   e_q\!\left(Nh\overline{p t_1t_2}\right)
   =e_q\!\left(Nk\overline{p t_1}\right).
   }
   \tag{2}
   \]
   The lost `t_2` family is exactly paid by the change of Poisson normalization because
   \[
   K:=H/T_2=PT_1/Q.
   \]
   For the hostile face the effective product exponent is
   \[
   \xi:=\log_N(PT_1)=\tau+\sigma_1
   =\frac12+\log_NK.
   \]
   The certified Route153 second Fouvry--Shparlinski window
   \[
   4\xi-2<\tau<\frac32-2\xi
   \]
   holds on **every fixed-margin strict M1 hostile cell**. Thus the whole resonant subpacket is `N^{1-delta}` for some cell-dependent fixed `delta>0` after the already-certified Route125 weight/frequency bookkeeping.

3. **The nonresonant joint Cayley benchmark is much better than complete-h Parseval.** After the standard smooth tensor/Mellin separation of the exact Route125 amplitude, Shparlinski's classical bilinear Lemma 5.2 applied to the two residue blocks
   \[
   U_q=\{h\overline{t_2}:t_2\nmid h\},
   \qquad
   V_q=\{\overline{p t_1}\}
   \]
   gives
   \[
   \boxed{
   |S_q^{\rm nr}|
   \ll M\,(1+K)^{1/2}N^{o(1)},
   }
   \tag{3}
   \]
   where
   \[
   \boxed{
   K=\frac{PT_1}{Q}=\frac{H}{T_2}.
   }
   \tag{4}
   \]
   Consequently the normalized Route125 nonresonant packet satisfies
   \[
   \boxed{
   |\mathcal T_{\rm nr}|
   \ll N(1+K)^{1/2}N^{o(1)}.
   }
   \tag{5}
   \]

4. **On the hostile face the remaining power defect is only `sqrt(K)`.** Using `a+m_-=1/2`,
   \[
   \boxed{
   \log_NK=\tau-m_- -\varepsilon.
   }
   \tag{6}
   \]
   Hence
   \[
   0<\log_NK<7\beta-4<\frac1{12}
   \]
   on a strict hostile interior cell, and the amplitude defect is
   \[
   \boxed{
   K^{1/2}<N^{1/24}.
   }
   \tag{7}
   \]
   This is the exact refined obstruction. G419's direct formulation asked for cancellation comparable to one full `H`; after exploiting the actual short frequency jointly with the smaller tiny prime, the genuinely missing extra cancellation is only `sqrt(K)` beyond (3).

5. **Positive energy alone cannot remove this last factor in a coefficient-uniform theorem.** The `V_q` residue multiplicity necessarily has mean-square scale at least `(#V)^2/q` by Cauchy. Since `PT_1=QK`, the generic product-residue energy contains a `K`-fold off-diagonal occupancy term. Thus a positive `L^2` theorem uniform for arbitrary bounded coefficients cannot simply replace the factor `(1+K)^{1/2}` in (3) by a fixed power saving. The next theorem must exploit cancellation **before** the `p t_1` multiplicities are squared — for example a signed q-average, a reciprocal incidence theorem with phase cancellation, or a genuinely multilinear short-frequency estimate.

6. **No current theorem audited here supplies that final `sqrt(K)` gain.** The 2025 Milićević--Qin--Wu and Pascadi results are major new general-composite-modulus theorems for bilinear forms with the **complete Kloosterman kernel** `Kl_2(cmn;q)`. They do not directly bound the incomplete reciprocal kernel in (1). Completing a Route125 physical factor converts the phase to a Kloosterman sum whose remaining physical product occurs through a modulus-dependent inverse, and the dual coefficient array is q-dependent/full-length; this destroys precisely the short-frequency/tiny-factor structure used above. The 2025 Blomer--Risager--Shparlinski modulus-average theorem likewise averages `S(m,n;c)` for fixed integer parameters `m,n`, not parameters containing `\overline{pt_1}\pmod q`. Therefore these sources are genuine near-misses, not legal attachments.

Accordingly, **no nonempty fixed-power whole-M1 region is deleted by G454**. But G454 does delete a nontrivial resonance component throughout the strict hostile geometry and reduces the open theorem target to a much weaker and more precise nonresonant statement.

The weakest useful theorem target is now:

> For every fixed strict M1 hostile cell, after removing `t_2|h`, prove for the exact Route125 bounded-variation/tensorized coefficient class
> \[
> \boxed{
> \sum_{q\sim Q}
> \left|
> \sum_{0<|h|\ll H}
> c_h
> \sum_{\substack{p\sim P,t_1\sim T_1,t_2\sim T_2\\t_2\nmid h}}
> c_{p,t_1,t_2}
> e_q\!\left(Nh\overline{pt_1t_2}\right)
> \right|
> \ll_A \frac{QM}{(\log N)^A}
> }
> \tag{8}
> \]
> for arbitrarily large fixed `A` (or merely enough logarithmic power to dominate the fixed Route125 bookkeeping).
>
> Relative to the proved joint Cayley benchmark
> \[
> QM K^{1/2+o(1)},
> \]
> this asks for only a `K^{1/2}` cancellation, plus logarithms. On the hostile face this is at most `N^{1/24-o(1)}` and is exactly `N^{(\tau-m_- -\varepsilon)/2}` cellwise.

After the original `H^{-1}` Poisson prefactor, (8) gives

\[
\frac{QM}{H}(\log N)^{-A}
=Q^2(\log N)^{-A}
=N(\log N)^{-A},
\]

which is `o(N/log N)` for sufficiently large fixed `A`.

---

## 1. Exact M1 hostile geometry

Use the certified M1 notation

\[
Q=N^{1/2},\quad M=N^\beta,\quad H=M/Q,
\]

\[
a=3\beta-\frac32,
\quad m_-=2-3\beta,
\quad m_+=4\beta-2,
\quad b=\frac32-2\beta.
\]

For

\[
\frac47<\beta<\frac7{12}
\]

we have

\[
0<a<m_-<m_+<b<\beta,
\]

and the exact identities

\[
a+m_-=\frac12,
\qquad b-m_-=\beta-\frac12,
\qquad m_+-m_-=7\beta-4.
\tag{9}
\]

The G407/G419 hostile three-prime fiber is

\[
u=p t_1t_2,
\]

with

\[
\log_Np=\tau\in(m_-,m_+),
\]

\[
\sigma_1=a-\varepsilon,
\qquad
\sigma_2=b-\tau+\varepsilon,
\tag{10}
\]

for sufficiently small `epsilon>0`. Then

\[
\sigma_1+\sigma_2=\beta-\tau
\]

and both tiny factors lie below the Route162 tiny cap.

Because all three factors are distinct primes,

\[
\kappa(pt_1t_2)=(-2)^3=-8.
\tag{11}
\]

There is no arithmetic sign oscillation on this cell.

---

## 2. Exact short-frequency phase

The certified Route125 Poisson phase on the primitive layer is

\[
e_q(Nh\overline u),
\qquad (Nh,q)=1,
\]

so on `u=pt_1t_2`

\[
\boxed{
 e_q(Nh\overline{pt_1t_2})
 =e_q\bigl(N(h\overline{t_2})(\overline p\,\overline{t_1})\bigr).
}
\tag{12}
\]

The exact smooth Route125 amplitude depends on the product `u` and on `(q,h,N)`. On a fixed compact smooth cell it has uniform derivative bounds. A standard Mellin separation in the product variable writes it as an `N^{o(1)}`-L1 superposition of tensor coefficients in `p,t_1,t_2`, with the remaining scalar dependence absorbed into the `h` coefficient. This is the smooth analogue of G381's certified bounded-variation/Abel separation and does not alter any power exponent below.

The arithmetic coefficient itself is the constant `-8` on the hostile fiber.

---

## 3. Short-frequency collision lemma

### Lemma G454-A

Let `t,t'` be primes in a fixed dyadic tiny interval `T<t,t'<=2T`, and let `0<|h|,|h'|<=H`. Suppose

\[
4HT<q.
\tag{13}
\]

Then

\[
h\bar t\equiv h'\bar t'\pmod q
\]

implies

\[
ht'=h't
\tag{14}
\]

as an equality of integers. If `t!=t'`, then necessarily

\[
t\mid h,\qquad t'\mid h'.
\tag{15}
\]

Hence on the nonresonant set `t\nmid h` the map `(h,t)->h\bar t (mod q)` is injective.

**Proof.** Multiply the congruence by `tt'`. The difference `ht'-h't` has absolute value `<4HT<q`, so the congruence modulo `q` forces equality. If the primes are distinct, coprimality in the equality forces the two divisibilities. ∎

### Why (13) is automatic in M1

Every tiny factor satisfies `sigma<=a+o(1)`. Therefore

\[
\log_N(HT)
\le \beta-\frac12+a+o(1)
=4\beta-2+o(1)
=m_++o(1).
\]

But throughout strict M1,

\[
m_+<\frac13<\frac12=\log_Nq.
\]

Thus (13) holds with a fixed power margin. This is precisely the information erased by completing the `h` interval to all residues modulo `q`.

---

## 4. Resonance `t_2|h` collapses to a certified direct-FS packet

Assume first that `T_2<=H`; otherwise the nonzero-frequency resonance is empty. Put

\[
h=k t_2,\qquad 0<|k|\ll K:=H/T_2.
\]

Then (2) holds exactly. Define

\[
X:=PT_1=M/T_2,
\qquad
K=X/Q.
\tag{16}
\]

For one fixed `t_2`, the remaining `(q,k,p,t_1)` packet is literally a Route125 direct-FS shape at total lifted product `X`, with effective exponent

\[
\xi=\log_NX=\tau+\sigma_1.
\]

Summing the `t_2` family absolutely costs `T_2` at power scale, while the original prefactor is `H^{-1}`. Since

\[
T_2/H=K^{-1},
\]

this is exactly the Poisson normalization required for the effective frequency length `K`. There is no hidden factor-family restoration.

On the hostile face,

\[
\xi=\tau+a-\varepsilon.
\tag{17}
\]

The certified Route153 second branch requires

\[
4\xi-2<\tau<\frac32-2\xi.
\tag{18}
\]

The two gaps are

\[
\tau-(4\xi-2)
=2-3\tau-4a+4\varepsilon,
\tag{19}
\]

\[
\frac32-2\xi-\tau
=\frac32-3\tau-2a+2\varepsilon.
\tag{20}
\]

Both decrease with `tau`, so the hostile worst case is `tau=m_+`. There they become

\[
14-24\beta+4\varepsilon
=24\left(\frac7{12}-\beta\right)+4\varepsilon>0,
\tag{21}
\]

and

\[
\frac{21}{2}-18\beta+2\varepsilon
=18\left(\frac7{12}-\beta\right)+2\varepsilon>0.
\tag{22}
\]

Thus (18) holds uniformly with fixed margin on every fixed strict M1 hostile cell. Also `xi<7/12` and both physical reciprocal variables are below `Q`, so the exact source-length hypotheses remain legal.

Therefore

\[
\boxed{\mathcal T_{\rm res}\ll N^{1-\delta_{\rm res}}}
\tag{23}
\]

for some fixed `delta_res>0` depending on the cell margin.

This is a genuinely new positive subcomponent obtained only after preserving the short frequency.

---

## 5. Nonresonant joint energy

After removing `t_2|h`, Lemma G454-A gives a simple `U`-energy. For one tensor mode define

\[
A_q(u)=
\sum_{\substack{0<|h|\ll H,\ t_2\sim T_2\\
t_2\nmid h,\ h\bar t_2\equiv u\;(q)}}
\alpha_h\gamma_{t_2}.
\]

For bounded coefficients, injectivity gives

\[
\boxed{
\sum_u|A_q(u)|^2\ll HT_2N^{o(1)}.
}
\tag{24}
\]

For the other block put

\[
B_q(v)=
\sum_{\substack{p\sim P,t_1\sim T_1\\
\overline{pt_1}\equiv v\;(q)}}
\beta_p\delta_{t_1}.
\]

Let

\[
X=PT_1.
\]

The congruence `p_1t_1^{(1)}=p_2t_1^{(2)} (mod q)` has, after fixing one product, only `O(1+X/q)` possible integer products in the relevant dyadic range, and each integer has `N^{o(1)}` divisor representations. Hence

\[
\boxed{
\sum_v|B_q(v)|^2
\ll X\left(1+\frac Xq\right)N^{o(1)}.
}
\tag{25}
\]

Shparlinski 2017, Lemma 5.2 (the classical Vinogradov bilinear inequality) gives for arbitrary residue-set coefficients

\[
\left|\sum_{u,v}A_q(u)B_q(v)e_q(Nuv)\right|
\le
q^{1/2}\|A_q\|_2\|B_q\|_2.
\]

Using `q~Q`, (24), (25), `M=XT_2`, and `H=XT_2/Q`, this simplifies exactly to

\[
\boxed{
|S_q^{\rm nr}|
\ll M\left(1+\frac XQ\right)^{1/2}N^{o(1)}.
}
\tag{26}
\]

Set

\[
K=X/Q=H/T_2.
\]

Summing over `q~Q` and restoring `H^{-1}` gives (5).

### Comparison with G419 complete-frequency energy

G419's one-tiny-factor Cauchy plus complete-h Parseval produced the two excess factors `T_2` and `H`. The exact short-frequency collision analysis does not need to pay those independently. It reorganizes them into the single occupancy parameter

\[
K=H/T_2.
\]

Thus the surviving amplitude excess is only `sqrt(K)`.

---

## 6. Exact hostile value of K

From (10),

\[
\log_NX=\tau+a-\varepsilon.
\]

Since `a+m_-=1/2`,

\[
\boxed{
\log_NK
=\tau+a-\varepsilon-\frac12
=\tau-m_- -\varepsilon.
}
\tag{27}
\]

The same identity follows from `K=H/T_2` because

\[
\left(\beta-\frac12\right)-\left(b-\tau+\varepsilon\right)
=\tau-m_- -\varepsilon.
\]

For a hostile interior choice `epsilon<tau-m_-`, `K` is a positive power. Its maximum possible exponent is

\[
m_+-m_-=7\beta-4<\frac1{12}.
\tag{28}
\]

Hence

\[
\boxed{
\text{missing amplitude gain}
=K^{1/2}
=N^{(\tau-m_- -\varepsilon)/2}
<N^{1/24}.
}
\tag{29}
\]

This is the sharp new quantitative target delivered by G454.

---

## 7. Why a purely positive energy theorem cannot be the missing theorem

Let `n_v` be the number of `(p,t_1)` pairs giving a residue `v=\overline{pt_1} (mod q)`. If there are `A` such pairs, then simply by Cauchy

\[
\sum_v n_v^2\ge \frac{A^2}{\varphi(q)}.
\tag{30}
\]

On a prime dyadic box `A=X/(\log N)^{O(1)}`. Thus a coefficient-uniform positive energy theorem necessarily permits an off-diagonal scale

\[
\frac{X^2}{q(\log N)^{O(1)}}
=rac{XK}{(\log N)^{O(1)}}.
\tag{31}
\]

This is precisely the `K` term whose square root appears in (26). Therefore one cannot hope for a universal bound

\[
\sum_v|B_q(v)|^2\ll X K^{-\eta}
\]

on the relevant arbitrary/bounded coefficient class when `K` is a fixed power.

This does **not** prove the actual exponential sum is large. It proves that the remaining gain cannot come from merely sharpening a positive residue-energy upper bound. It must use oscillation between residue classes/moduli before the multiplicities are squared.

The constant hostile value `kappa=-8` reinforces this diagnosis: there is no hidden sign oscillation in the physical coefficient that a positive energy accidentally discarded.

---

## 8. Current-literature theorem checks

### 8.1 Shparlinski 2017

Igor E. Shparlinski, *On short products of primes in arithmetic progressions*, arXiv:1705.06087.

Primary HTML was checked directly. Lemma 5.1 gives reciprocal-product collision bounds and Lemma 5.2 is the arbitrary-set bilinear inequality used in Section 5. Lemma 5.3 obtains multi-prime bounds by grouping variables. The published displayed multi-prime estimates use common prime cutoffs and do not themselves supply the unequal q-averaged `sqrt(K)` improvement needed here.

G454 uses only the source-legal elementary Lemma 5.2; the unequal collision estimates (24)--(25) are proved directly above.

### 8.2 Milićević--Qin--Wu 2025

Djordje Milićević, Xinhua Qin, Xiaosheng Wu, *Bilinear forms with Kloosterman sums and moments of twisted L-functions*, arXiv:2511.07550 (2025), Theorem 1.1.

This important current theorem gives power-saving Type-II estimates for arbitrary sequences and arbitrary moduli, even below the Polya--Vinogradov range. Its kernel is the complete normalized Kloosterman sum

\[
\mathrm{Kl}_2(cmn;q).
\]

The Route125 kernel is instead a single incomplete reciprocal phase `e_q(Nh\bar u)`. Completing `t_2` yields Kloosterman sums of the schematic form

\[
S(1,Nhk\overline{pt_1};q),
\]

so the remaining physical variables occur through modular inverses. Reindexing those inverse residues destroys the short interval supports required by the theorem; completing them instead produces q-dependent dual arrays of full modulus length. Therefore Theorem 1.1 is not a legal replacement for (8).

### 8.3 Pascadi 2025

Alexandru Pascadi, *Non-abelian amplification and bilinear forms with Kloosterman sums*, arXiv:2511.08445 (2025).

This independently gives strong composite-modulus bilinear estimates, including savings up to `c^{-1/12}` for favorable composite moduli. But its object is again

\[
\sum_{m,n}\alpha_m\beta_n S(am,n;c),
\]

not a short incomplete reciprocal phase with three physical factors. The same completion/inverse-support mismatch prevents a direct attachment.

### 8.4 Blomer--Risager--Shparlinski 2025

Valentin Blomer, Morten S. Risager, Igor E. Shparlinski, *Triple sums of Kloosterman sums and the discrepancy of modular inverses*, arXiv:2411.17823v3 (2025), Theorem 1.1, proves

\[
\mathcal K(M_1,M_2;X)
\ll
\left(M_1M_2X+(M_1M_2)^{2/3}X^{7/6}\right)
(M_1M_2X)^{o(1)},
\]

with the second term disappearing under a smooth modulus weight. This is a genuine strong average over Kloosterman moduli, but its integer Kloosterman parameters are fixed independently of the modulus. The Route125 completion described above contains `\overline{pt_1}\pmod q` inside the Kloosterman parameter. Hence this theorem also does not legally sum the G454 family.

### 8.5 Bourgain--Garaev / Irving / FS / BC / Wright

G419 already performed a stronger-than-needed hostile audit of the older reciprocal theorems: arbitrary higher Irving moments, optimized general-modulus Bourgain--Garaev bilinear grouping, prime-modulus multilinear Bourgain--Garaev, Baker, Fouvry--Shparlinski two-block groupings, Bettin--Chandee and Wright. G454 does not repeat those groupings. The only reuse is Route153 after the *new exact resonance collapse* (2), where the theorem-facing object has genuinely changed.

No currently published theorem identified in the G454 search provides (8) for the full composite `q~N^{1/2}` family with the exact unequal short-frequency geometry.

---

## 9. The sharpened theorem target

The strongest useful way to state the remaining problem is not “prove diagonal three-factor energy.” That is far stronger than necessary and is structurally incompatible with the unavoidable product-residue occupancy.

Instead define the nonresonant primitive material-frequency sum

\[
\mathcal S_{\rm nr}:=
\sum_{q\sim Q}
\left|
\sum_{0<|h|\ll H}
 c_h
 \sum_{\substack{p\sim P,t_1\sim T_1,t_2\sim T_2\\t_2\nmid h}}
 c_{p,t_1,t_2}
 e_q(Nh\overline{pt_1t_2})
\right|.
\tag{32}
\]

The proved classical joint-energy envelope is

\[
\boxed{
\mathcal S_{\rm nr}
\ll QM K^{1/2}N^{o(1)}.
}
\tag{33}
\]

A sufficient new theorem is

\[
\boxed{
\mathcal S_{\rm nr}
\ll_A QM(\log N)^{-A}
}
\tag{34}
\]

for the exact Route125 smooth coefficient class, uniformly on each fixed hostile M1 cell and for sufficiently large fixed `A`.

Thus the exact new gain demanded beyond known energy is

\[
\boxed{K^{1/2}=N^{(\tau-m_- -\varepsilon)/2}<N^{1/24}.}
\tag{35}
\]

The theorem may be q-averaged; no fixed-q estimate is required. It may retain substantial positive off-diagonal energy; it only needs cancellation between those off-diagonal states before absolute squaring.

Possible theorem mechanisms consistent with this target include:

- a q-averaged short reciprocal incidence theorem for the structured pair of sets `h/t_2` and `1/(pt_1)`;
- a dispersion identity which centers the unavoidable `X^2/q` product-residue occupancy before Cauchy;
- a four-variable short-frequency large sieve whose diagonal includes the occupancy main term and whose centered remainder gains `sqrt(K)`;
- a direct three-factor reciprocal theorem using the prime support of `p,t_1,t_2` but valid for the complete squarefree/composite q family.

A theorem that merely improves the positive `B_q` energy cannot work for the reason in Section 7.

---

## 10. What G454 changes in the obstruction map

G419's endpoint statement was that complete-frequency Parseval misses by the factors `T_2` and `H`, and it proposed recovering roughly one full `H` by a new three-factor theorem.

G454 refines that as follows.

1. The actual short-frequency geometry creates an exact resonance/nonresonance decomposition.
2. The resonance is already within current certified FS after cancelling `t_2` against `h`.
3. The nonresonant `h/t_2` residues are injective.
4. The joint Vinogradov/Cayley inequality converts the two old missing factors into one much smaller occupancy parameter
   \[
   K=H/T_2.
   \]
5. The only remaining fixed-power defect is `sqrt(K)`, with exponent strictly below `1/24` over all M1 and equal cellwise to `(tau-m_- -epsilon)/2`.
6. The occupancy term is intrinsic to positive energy, so the theorem should be designed as a centered/signed q-average rather than as stronger Parseval.

This is a substantive narrowing of the M1 analytic target, but not a whole-M1 deletion.

---

## Final classification

| Claim | G454 verdict |
|---|---|
| exact `(q,h,p,t1,t2)` primitive phase | **PROVED / inherited Route125 formula** |
| `HT2<q` with fixed power margin in M1 | **PROVED** |
| nonresonant `(h,t2)->h/t2 mod q` injectivity | **PROVED** |
| only cross-`t2` collisions are `t2|h` resonances | **PROVED** |
| resonant phase loses `t2` exactly | **PROVED** |
| hostile resonant packet lies in certified Route153 FS branch | **YES, throughout strict hostile M1** |
| resonant subpacket deletion | **CERTIFIED COMPONENT, fixed power** |
| joint short-frequency Cayley benchmark | **`N sqrt(1+K) N^o` after Route125 normalization** |
| hostile `K` exponent | **`tau-m_- -epsilon`** |
| remaining amplitude defect | **`sqrt(K)<N^(1/24)`** |
| positive coefficient-uniform energy can remove the `K` occupancy | **NO; Cauchy occupancy lower scale forbids this architecture** |
| Milićević--Qin--Wu / Pascadi complete-Kloosterman bilinear theorems attach directly | **NO, kernel/inverse-support mismatch** |
| Blomer--Risager--Shparlinski modulus-average Kloosterman theorem attaches directly | **NO, modulus-dependent inverse parameter mismatch** |
| nonempty fixed-power whole-M1 region deleted | **NO** |
| weakest explicit new target | **q-averaged nonresonant bound (34), i.e. `sqrt(K)` gain beyond joint energy plus log budget** |
| Goldbach conjecture | **OPEN** |

## Provenance

Project inputs read directly: `00_RESEARCH_PROTOCOL.md`, `tasks/G454.md`, G407, G419, G381, Routes125, 153, 156, 162, 168.

Primary/current literature checked directly:

- I. E. Shparlinski, *On short products of primes in arithmetic progressions*, arXiv:1705.06087, especially Lemmas 5.1--5.3.
- D. Milićević, X. Qin, X. Wu, *Bilinear forms with Kloosterman sums and moments of twisted L-functions*, arXiv:2511.07550, especially Theorem 1.1 and the kernel definition.
- A. Pascadi, *Non-abelian amplification and bilinear forms with Kloosterman sums*, arXiv:2511.08445, especially the Type-II kernel and main-results interface.
- V. Blomer, M. S. Risager, I. E. Shparlinski, *Triple sums of Kloosterman sums and the discrepancy of modular inverses*, arXiv:2411.17823v3, Theorems 1.1 and 1.3.
- Older Bourgain--Garaev/Irving/FS/BC/Wright sources were already primary-audited in G419; G454 reused their conclusions only after deriving the new short-frequency decomposition.

No Lean/lake command was used. No push was performed.
