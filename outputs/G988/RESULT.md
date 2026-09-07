# G988 RESULT —semiprime/composite-modulus Möbius reciprocal theorem for M2

Date: 2026-09-01 (+08:00)
Durable child: `goldbach-g988-260901`
Logical session: `s_d52a009e98e3f70f9d0142b5`

## Verdict

\[
\boxed{\textbf{THE SCALAR COMPOSITE-MODULUS LOG BARRIER IS ALREADY CROSSED; THE JOINT PHYSICAL-PACKET LOG THEOREM REMAINS OPEN.}}
\]

G988 reopens the exact reciprocity endpoint isolated by G926.  The main new finding is a correction/refinement of the earlier literature interface:

> **Korolev 2018, Theorem 1 already gives an almost full `1/log` saving for the relevant long reciprocal sum at an arbitrary integer modulus.**  In particular, the balanced semiprime/composite modulus `u=s p_1p_2` is **not** by itself an obstruction to a fixed negative logarithm.

On the clean top `v=1` cell, after additive reciprocity and after freezing the legal external lift/descendant/tensor labels, the scalar conductor sum is

\[
R_{s,h,p_1,p_2}
=
\sum_{r\asymp X\atop (r,u)=1}
\mu(r)V_{s,h,p_1,p_2}(r)
 e_u(-Nh\bar r),
\qquad
X=Q/s,
\qquad
u=s p_1p_2\asymp sP^2,
\tag{0.1}
\]

where

\[
P=Q^\beta,
\qquad
H=Q^{2\beta-1},
\qquad
P^2=QH,
\qquad
\frac47<\beta<\frac7{12},
\qquad
s\le (\log N)^B.
\tag{0.2}
\]

The weight `V` contains the legal smooth `r`-localizer and the Archimedean reciprocity factor

\[
e\!\left(\frac{Nh}{r s p_1p_2}\right).
\tag{0.3}
\]

For every fixed legal normalized tensor cell its scaled variation is bounded; indeed on the physical box

\[
\frac{Nh}{r u}
\asymp
\frac{Q^2H}{(Q/s)(sQH)}
\asymp 1.
\tag{0.4}
\]

Take Korolev's Theorem 1 with the fixed choice `epsilon=1/4`.  Since

\[
\frac{X}{u^{3/4}}
\asymp
Q^{1-3\beta/2}s^{-7/4},
\tag{0.5}
\]

the hostile endpoint `beta=7/12` still has the fixed power margin

\[
\boxed{
\frac{X}{u^{3/4}}
\gg Q^{1/8}(\log N)^{-7B/4}
=Q^{1/8-o(1)}.
}
\tag{0.6}
\]

Also

\[
\frac{u}{X}\asymp s^2Q^{2\beta-1}\gg Q^{1/7-o(1)},
\tag{0.7}
\]

so the theorem's upper condition `x<=u` is automatic.  Thus the clean weighted dyadic form satisfies

\[
\boxed{
R_{s,h,p_1,p_2}
\ll
X\frac{\log\log u}{\log u}
}
\tag{0.8}
\]

uniformly on the generic numerator-coprime physical cell, with constants depending only on the fixed smooth cell class.  Since `log u asymp log Q asymp log N`, (0.8) implies for every fixed `delta<1`

\[
\boxed{
R_{s,h,p_1,p_2}
\ll_\delta X(\log N)^{-\delta}.
}
\tag{0.9}
\]

This is a genuine positive theorem-level result for the **scalar** G926 reciprocity core and it holds at arbitrary composite modulus.  It does not require the G926 high-`omega` factor-entropy decomposition.

However, this does **not** close the top shell or M2.  Korolev is scalar in the inverse variable: applying it requires `s,h,p_1,p_2` (hence the modulus `u`) to be fixed.  Restoring those physical variables absolutely throws away the joint `h x p_1 x p_2` Parseval structure that G868/G825 used to recover the full material factor `H`.

On the clean normalized prime-indicator ledger, direct scalar Korolev restoration gives, after the physical Route125 macroscopic `L=log N` weight,

\[
\begin{aligned}
\mathfrak T_{\rm scalar\ Kor}
&\ll
\frac{L}{H}
\sum_{s\le L^B}\frac1{\phi(s)}
\cdot H
\cdot \left(\frac{P}{\log P}\right)^2
\cdot \frac{Q/s}{\log Q}\log\log Q\\
&\ll
Q P^2\,
\frac{L\log\log Q}{(\log P)^2\log Q}\\
&\asymp
\boxed{
Q^2H\frac{\log\log Q}{L^2}
}.
\end{aligned}
\tag{0.10}
\]

Here

\[
\sum_s\frac1{s\phi(s)}<\infty,
\qquad
P^2=QH,
\qquad
\log P\asymp\log Q\asymp L.
\tag{0.11}
\]

The ratio of (0.10) to the critical G868 scale `Q^2` is

\[
\boxed{
H\frac{\log\log Q}{L^2}.
}
\tag{0.12}
\]

But throughout M2

\[
Q^{1/7}<H<Q^{1/6},
\tag{0.13}
\]

up to endpoint conventions, so (0.12) is polynomially large.  Even if one gifts away the physical macroscopic `L` factor completely, scalar restoration still leaves `H loglog(Q)/L^3`, hence remains polynomially supercritical.  Therefore no rearrangement of the scalar `1/log` estimate closes the whole packet by positive restoration.

The opposite order also fails for a precise chronology reason.  G868's one-sided Cauchy plus complete Parseval removes the `H` power loss and reaches the clean `Q^2` boundary, but it does so level by level and then restores levels positively.  Frozen G872 proves that after this positive direct-sum stage multiplication by `mu(r)` is a unitary sign gauge.  The surviving cross-`r` Möbius information has been erased and Korolev cannot be invoked afterwards.

Thus G988 identifies an exact theorem-order dichotomy:

\[
\boxed{
\begin{array}{ll}
\text{Korolev first:} & \text{gets }L^{-1+o(1)}\text{ in }r\text{ but loses the physical }H\text{ recovery};\\[2mm]
\text{Parseval first:} & \text{recovers }H\text{ but spends the }\mu(r)\text{ sign before any cross-level gain.}
\end{array}}
\tag{0.14}
\]

The minimal successor theorem is therefore **not** another scalar composite-modulus Möbius theorem.  It is a **Parseval-compatible / vector-valued semiprime-modulus Korolev theorem** which keeps the full physical `h,p_1,p_2` packet coherent while obtaining a negative logarithm in the `r` direction before sign-blind positivity.

One clean sufficient cellwise formulation is: with `X=Q/s`, prove for some fixed `delta>0`

\[
\boxed{
\begin{aligned}
&\left|
\sum_{r\asymp X}^{sf}\mu(r)
\sum_{h\asymp H}\sum_{p_1,p_2\asymp P}
W_{r,s}(h,p_1,p_2)
 e_{s p_1p_2}(-Nh\bar r)
\right|\\
&\qquad\ll
L^{-\delta-C_{\rm rest}}
\cdot
X\frac{P\sqrt{HX}}{\log P},
\end{aligned}}
\tag{0.15}
\]

uniformly over the exact legal masks/descendants, or prove the corresponding estimate directly for the nonseparable physical weight so that no separate `L^{C_rest}` tensor nuclear-norm restoration is required.  The right side is exactly a logarithmic improvement over the signed sum of the G868 per-level Parseval baseline.

No current theorem audited here proves (0.15).  Hence

\[
\boxed{\textbf{M2 remains OPEN. Binary Goldbach remains OPEN.}}
\]

---

## 1. Controlling project inputs and chronology

The task has no STRICT BLIND fence.  Positive project inputs were read frozen/read-only where required:

```text
38a68e2fd3161a88b6a3f11a679bcd53ec6da307a6470744bd7badddf8fc397f  outputs/G926/RESULT.md
215b6272bea1857b3233c20187736eb464eeadd418e233a1a1324e202c16ac3a  outputs/G868/RESULT.md
b72d161ab844a16c0d30c5838055d181b6ffc6b73acbba1b974926d2b5a24876  outputs/G872/RESULT.md
a25ffc0d1a14c0b7fc6f1fde9b1b1ad6478fdcded7b4d0eae7f0790112fa2775  outputs/G825/RESULT.md
b4c59c72043e4c53a00ab5a11b73aa8f2f8f4966c7ec33a67287b71ebb47ef45  outputs/G794/RESULT.md
9cbec6c9b849400b344666cbee62516d2bc7d70f36d5f816c28bc869e61a8a8e  outputs/G491/RESULT.md
5cf953e51d31926570b17b32aecc861bd22e8548f89b6667c71885613e301392  outputs/G462/RESULT.md
3ff988ffa98bf1aad33df3ae9681fd67f508c527c6bfdc4e32dcaac5d4b3461e  outputs/G742/RESULT.md
```

Task/protocol hashes at the gate:

```text
b5243764ad41ea7e8dcf6d4d99d2a67b37329e16fa07297cbb49884f2545d1f4  tasks/G988.md
67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3  00_RESEARCH_PROTOCOL.md
```

`N` remains one fixed adversarial sufficiently large even target throughout.  No target average is introduced.  No post-positive Möbius/root-number/kappa sign is reused.

---

## 2. Exact top-shell reciprocity coordinate

Frozen G926 starts from the `v=1`, `d=r` shell.  On the exact G794/G825 top divisor,

\[
C_r\equiv N\bar s\pmod r,
\]

so the phase is exactly

\[
e_r\!\left(Nh\overline{s p_1p_2}\right).
\tag{2.1}
\]

For

\[
u=s p_1p_2,
\qquad
(r,u)=1,
\]

additive reciprocity gives

\[
\boxed{
e_r(Nh\bar u)
=e\!\left(\frac{Nh}{ru}\right)e_u(-Nh\bar r).
}
\tag{2.2}
\]

This is exact algebra.  The first factor is not discarded; it is absorbed into the one-variable `r` weight on a fixed tensor cell.  Its normalized derivatives are harmless because of (0.4).

The exact prime sign in Korolev's notation restricts to `(r,u)=1`, so the inverse-variable unit mask is theorem-native rather than an extra restoration.  The squarefree restriction is already encoded by `mu(r)=0` on nonsquarefree integers.

The legal small lift satisfies `s<=L^B`.  G742/G825 certify that after fixing one legal tensor/descendant state, the remaining `r` dependence is a one-variable smooth localizer, while the Route125/kappa and finite descendant coefficients are external cell data.  Accordingly the positive Korolev claim below is made for this normalized clean cell.  If a parent route enlarges the theorem class to include an additional arbitrary nonsmooth `r`-dependent coefficient, Korolev does not automatically cover that enlargement; such an enlargement belongs to the successor coefficient-uniformity requirement.

---

## 3. Primary source: Korolev 2018 Theorem 1

Primary source vendored for G988:

```text
7fec569881822e0efc731e2875301e2553e3bf1d7e426c04beb841d78f17a9e5  outputs/G988/sources/korolev_1610.09171.tex
```

Bibliographic record:

M. A. Korolev, *Kloosterman sums with multiplicative coefficients*, Izvestiya: Mathematics **82** (2018), no. 4, 647—61; DOI `10.1070/IM8633`; arXiv:1610.09171.

The paper defines

\[
S_q(x;f)
=\sum_{n\le x\atop(n,q)=1}
f(n)e_q(an^*+bn),
\qquad (a,q)=1,
\tag{3.1}
\]

for multiplicative `f` with `|f(n)|<=1` in Theorems 1—.  Theorem 1 states that for every fixed `0<epsilon<1/2`, every sufficiently large **integer** `q`, and

\[
q^{1/2+\epsilon}\ll x\le q,
\tag{3.2}
\]

one has

\[
\boxed{
|S_q(x;f)|
\le
562x\frac{\log\log q}{\epsilon\log q}.
}
\tag{3.3}
\]

The modulus in Theorem 1 is not assumed prime.  This is the key G988 point.  Korolev's later Theorem 5 gives a fixed **power** for `f=mu`, but Theorem 5 is prime-modulus only.  G462 correctly rejected Theorem 5 for the M2 semiprime modulus because it was seeking a fixed `N`-power.  G988 asks for only a fixed negative logarithm, so Theorem 1 is the stronger relevant interface and changes the conclusion at that target strength.

### Current-status audit

On 2026-09-01 the current MathNet/Izvestiya record still lists the published 2018 article and its English version, with received date 24 Nov 2016 and revised manuscript date 20 Mar 2017.  The live record is

`https://www.mathnet.ru/php/archive.phtml?jrnid=im&option_lang=eng&paperid=8633&wshow=paper`.

The arXiv record `https://arxiv.org/abs/1610.09171` also remains live.  A targeted current search found no later correction or withdrawal record.  G988 therefore treats the published theorem as current.  This status statement is an audit of the available records, not a claim that no unindexed discussion could exist.

---

## 4. Literal theorem matching in M2

Take

\[
q=u=s p_1p_2\asymp sQ^{2\beta},
\qquad
x=X=Q/s,
\qquad
f=\mu,
\qquad
b=0,
\qquad
a=-Nh.
\tag{4.1}
\]

### 4.1 Length lower bound

Choose once and for all

\[
\epsilon=1/4.
\tag{4.2}
\]

Then

\[
\frac{X}{u^{1/2+\epsilon}}
=\frac{X}{u^{3/4}}
\asymp
Q^{1-3\beta/2}s^{-7/4}.
\tag{4.3}
\]

At the two M2 endpoints the `Q` exponent is

\[
1-\frac32\cdot\frac47=\frac17,
\qquad
1-\frac32\cdot\frac7{12}=\frac18.
\tag{4.4}
\]

Thus uniformly

\[
X\ge u^{3/4}Q^{1/8-o(1)},
\tag{4.5}
\]

which is much stronger than the theorem threshold.

### 4.2 Upper length bound

\[
\frac uX
\asymp
s^2Q^{2\beta-1}
\ge Q^{1/7-o(1)},
\tag{4.6}
\]

so `X<u` and also `2X<u` for sufficiently large `N`.  Therefore dyadic differencing of the initial-sum theorem is legal.

### 4.3 Numerator coprimality

Korolev requires `(a,u)=1`.  The exact primitive numerator/lift cell already has `(Nh,s)=1`.  Since `p_i~P>H`, one has `p_i\nmid h`; the only generic failure is `p_i\mid N`.  Frozen G462 proves that a fixed adversarial target has only `O(1)` such primes in the `P` box and that freezing one of them reduces the physical two-prime family to a fixed-power-small layer.  Hence the difficult generic packet satisfies

\[
(Nh,u)=1.
\tag{4.7}
\]

### 4.4 Smooth dyadic weight

Theorem 1 is stated for an initial interval.  Apply it at `X` and `2X`, then use Abel summation for the normalized smooth dyadic localizer.  The additional factor (0.3) has bounded scaled derivatives by (0.4).  Therefore the clean weighted form (0.8) follows with no polynomial loss.

**Classification:** primary-source literature + exact M2 exponent matching + standard Abel summation.

---

## 5. What G988 positively proves

### Lemma 5.1 —scalar arbitrary-composite reciprocal log saving

For every fixed legal normalized top-shell tensor cell, every generic physical `s,h,p_1,p_2`, and sufficiently large fixed adversarial `N`,

\[
\sum_{r\asymp Q/s\atop(r,s p_1p_2)=1}
\mu(r)V(r)e_{s p_1p_2}(-Nh\bar r)
\ll
\frac{Q}{s}\frac{\log\log N}{\log N}.
\tag{5.1}
\]

In particular, for every fixed `delta<1`,

\[
\ll_\delta \frac Qs(\log N)^{-\delta}.
\tag{5.2}
\]

This answers one literal part of G988 affirmatively:

\[
\boxed{
\text{the actual semiprime/composite modulus admits a fixed negative logarithm in the scalar Möbius reciprocal variable.}
}
\tag{5.3}
\]

The G926 claim that FKM cannot attach remains true; FKM is prime-modulus.  What changes is that FKM is not needed for the weaker logarithmic target.  Korolev's arbitrary-integer-modulus Theorem 1 already supplies it.

Likewise, the G926 high-`omega` factor-entropy obstruction is not needed to obtain the scalar `L^{-1+o(1)}` estimate.  It may remain relevant to attempts seeking a fixed power or a different multilinear implementation, but it is not the first obstruction at the G988 logarithmic strength.

---

## 6. Why the scalar theorem does not close the physical packet

The exact physical top packet is not one scalar reciprocal sum.  It contains all `h,p_1,p_2` simultaneously and the Route125 normalization `H^{-1}`.

If Korolev is applied first, the modulus `u=s p_1p_2` must be frozen.  The only automatic restoration is therefore an `L^1` restoration over the physical variables.  On a normalized prime-indicator cell,

\[
\sum_h|a_h|\ll H,
\qquad
\sum_{p_i}|b_i(p_i)|\ll \frac P{\log P}.
\tag{6.1}
\]

Using (5.1) and

\[
\sum_{s\le L^B}\frac1{s\phi(s)}\ll1
\tag{6.2}
\]

gives before the macroscopic Route125 `L` factor

\[
\ll
Q P^2\frac{\log\log Q}{(\log P)^2\log Q}
\asymp
Q^2H\frac{\log\log Q}{L^3}.
\tag{6.3}
\]

Restoring the physical macroscopic weight `asymp L` gives (0.10).

Because

\[
H=Q^{2\beta-1},
\qquad
\frac17<2\beta-1<\frac16,
\tag{6.4}
\]

no fixed power of `1/log N` can compensate this loss.  The scalar theorem therefore improves the wrong norm.

This is stronger than saying merely that the full tensor/Mellin restoration may cost `L^{C_rest}`.  Even granting all fixed logarithmic restoration costs for free, the missing factor is polynomial (`H`), not logarithmic.

**Classification:** proved exponent/no-go calculation.

---

## 7. Why G868 cannot simply be combined afterwards

Frozen G868 proves, for one top level `r`, the clean joint physical estimate

\[
|T_r|
\ll
\frac{P\sqrt{Hr}}{\log P}.
\tag{7.1}
\]

The whole point of (7.1) is that one Cauchy step and complete additive Parseval recover the full material `H` that scalar positive restoration loses.

But (7.1) is a positive levelwise bound.  Frozen G872 proves that after putting the levels into a positive Hilbert direct sum, multiplying level `r` by `mu(r)` is unitary and cannot improve the norm.  Therefore the sequence

1. apply G868/Parseval levelwise;
2. then invoke Möbius cancellation over `r`

is illegal: step 1 has already replaced the signed physical data by positive level energies.

Conversely, the sequence

1. apply Korolev in `r` for each fixed `h,p_1,p_2`;
2. then claim the G868 `H` recovery

is also illegal: the Korolev scalarization has already frozen/separated the variables whose joint collision geometry produces (7.1).

This establishes (0.14) as a proof-order obstruction, not just an exponent mismatch.

---

## 8. Sharp successor theorem

The weakest useful new input should preserve both pieces simultaneously:

- the cross-`r` signed reciprocal structure used by Korolev;
- the joint `h x p_1 x p_2` square-root/Parseval strength used by G868.

A convenient normalized baseline for fixed `s` is obtained by summing the G868 per-level bound over `X=Q/s` levels:

\[
X\frac{P\sqrt{HX}}{\log P}.
\tag{8.1}
\]

Indeed,

\[
\frac L H
\sum_s\frac1{\phi(s)}
X\frac{P\sqrt{HX}}{\log P}
\asymp Q^2,
\tag{8.2}
\]

because `P/\sqrt H=\sqrt Q` and `sum_s s^{-3/2}/phi(s)<infinity`.

Hence the exact missing theorem is only a logarithmic improvement over (8.1), but it must occur **before** the sign is erased.  One sufficient target is (0.15).

Equivalent descriptions are:

1. a Hilbert/vector-valued extension of Korolev for the family of semiprime moduli `s p_1p_2`, with the physical coefficient vector and one-count masks;
2. a semiprime-modulus-averaged Möbius reciprocal theorem whose norm matches the G868 Parseval norm rather than the scalar `L^1` norm;
3. a pre-positivity cross-level covariance theorem that produces `L^{-delta}` directly on the actual physical top packet.

If proved directly for the original nonseparable physical weight, any fixed `delta>0` surviving the exact fixed cell/descendant bookkeeping would suffice.  If proved only cellwise after the current tensor nuclear decomposition, it must save `L^{-delta-C_rest}` for an explicit exponent large enough to pay that restoration.

No theorem read in G988 supplies this vector-valued/joint estimate.  The task therefore returns this as the minimal successor rather than asking again for a scalar arbitrary-modulus theorem that is already known.

---

## 9. Sign, mask, and one-count chronology

1. `N` is fixed and adversarial throughout.
2. `mu(r)` is used only inside the scalar Korolev theorem or inside the stated open joint target.  It is never reintroduced after G868/G872 positivity.
3. Additive reciprocity is exact and its Archimedean factor is retained in the smooth weight.
4. The inverse-unit condition `(r,u)=1` is retained; Korolev's primed sum imposes it natively.
5. The essential lift mask `(h,s)=1` is retained.
6. The generic numerator condition `(Nh,u)=1` is checked.  `p_i|N` exceptions are treated as the frozen G462 fixed-power-small layer, not silently discarded.
7. Both physical primes occur exactly once.  No symmetry duplicate is added.
8. The physical material variable `h` occurs exactly once and no target/material average is introduced.
9. Route125/kappa, numerator, lift and descendant data are frozen as legal cell coordinates before the scalar theorem; no erased sign is reused.
10. No post-Poisson descendant family is multiplied on top of the pre-Poisson packet.
11. The positive scalar statement is not advertised for an arbitrary extra nonsmooth `r`-dependent coefficient; such coefficient-uniformity is explicitly part of the open successor if needed.

---

## 10. Diagnostics

`outputs/G988/checker.py` verifies exact rational exponent bookkeeping:

```text
Korolev eps=1/4 length margin Q^ 1/8 at hostile beta=7/12
M2 H exponent range Q^[ 1/7 , 1/6 ]
Direct scalar restoration ratio to critical Q^2 after physical L is H*loglog(Q)/L^2, hence polynomially divergent.
G988 CHECK PASS
```

These are finite symbolic diagnostics only.  The theorem application itself rests on the printed Korolev theorem and the displayed exact scale inequalities.

---

## 11. Claim ledger

| Claim | G988 status |
|---|---|
| top `v=1` reciprocity modulus is `u=s p_1p_2` | frozen G926 / exact |
| reciprocal source length is `X=Q/s` | frozen/exact |
| Korolev Theorem 1 accepts arbitrary integer modulus | **PRIMARY SOURCE YES** |
| Korolev Theorem 1 accepts `f=mu` | **YES; multiplicative and `|mu|<=1`** |
| fixed `epsilon=1/4` is legal across all M2 | **PROVED; worst margin `Q^(1/8-o(1))`** |
| weighted clean scalar G988 core gains `loglog/log` | **PROVED LITERATURE-DEPENDENT COMPONENT** |
| scalar semiprime/composite modulus itself blocks a fixed negative log | **NO —REFUTED AT SCALAR LEVEL** |
| G926 high-omega factor entropy is needed for scalar log saving | **NO** |
| Korolev scalar theorem preserves G868's joint `H` recovery automatically | **NO** |
| absolute `h,p1,p2` restoration after scalar Korolev is critical/subcritical | **NO; leaves `Q^2 H loglog/L^2` after physical `L`** |
| G868 Parseval may be applied first and `mu(r)` reused afterwards | **NO; frozen G872 sign-gauge obstruction** |
| full exact top packet gets a fixed negative log from current theorem | **NOT PROVED** |
| minimal successor | **Parseval-compatible/vector-valued semiprime-modulus Korolev theorem** |
| M2 closed | **NO** |
| binary Goldbach proved | **NO —OPEN** |

---

## Parent-facing bottom line

G988 changes the diagnosis of the G926 reciprocity endpoint in an important but limited way.

The composite/semiprime modulus is **not** the scalar logarithmic barrier.  Korolev's published 2018 Theorem 1 works for arbitrary sufficiently large integer modulus and, because the M2 inverse-variable interval `Q/s` is much longer than `(s p_1p_2)^(3/4)`, gives

\[
\sum_{r\asymp Q/s}\mu(r)V(r)e_{s p_1p_2}(-Nh\bar r)
\ll
\frac Qs\frac{\log\log N}{\log N}
\]

for every fixed generic physical `s,h,p_1,p_2` cell.  Thus G926's factor-entropy machinery is unnecessary if the only question is whether a **single fixed semiprime/composite reciprocal sum** admits a negative logarithm.

The true wall is now sharper: the known scalar theorem and the known `H`-recovering Parseval theorem live on opposite sides of a destructive separation.  Korolev first forces scalarization in `h,p_1,p_2` and leaves a polynomial factor `H`; Parseval first recovers `H` but turns `mu(r)` into an unusable sign gauge.  The next theorem must combine those two mechanisms in one estimate.

Accordingly the correct successor is a vector-valued / semiprime-averaged Korolev theorem at the G868 Parseval norm, saving one fixed logarithm before positivity while retaining the literal physical `h,p_1,p_2`, lift masks, descendants, and fixed target.

No such theorem is established here.

\[
\boxed{\textbf{M2 remains OPEN. Binary Goldbach remains OPEN.}}
\]

