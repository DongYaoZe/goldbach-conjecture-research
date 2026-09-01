# G742 RESULT — M2 near-primitive signed Gauss/root-number bypass before common-frequency positivity

Date: 2026-09-01 (+08:00)  
Durable child: `goldbach-g742-260831`  
Logical session: `s_34f46807f77dbc6e28b495f8`

## Verdict

\[
\boxed{\textbf{NEW EXACT }\epsilon_\chi^2\textbf{ / SIGNED KLOOSTERMAN-DIVISOR-SHELL NORMAL FORM}}
\]

and

\[
\boxed{\textbf{CURRENT FIXED-MODULUS KLOOSTERMAN + POSITIVE FOURIER-BLOCK RESTORATION DOES NOT CLOSE THE LOG WALL}}
\]

G742 returns to the original near-primitive primitive-character M2 covariance **before h-Poisson, before primitive-projector positivity, and before any positive direct-sum norm**.  It keeps the fixed adversarial target `N`, the physical conductor Möbius sign, the Route125/`kappa` cell sign, the inducing lift and its exact `(h,s)=1` mask, and the numerator/coprimality descendants as literal external coordinates.

The main new exact observation is that one may dualize **one physical prime polynomial** additively modulo the primitive conductor.  The original single Gauss/root-number factor then becomes `epsilon_chi^2`.  Summing primitive characters with this squared root number produces an **exact complete-Kloosterman divisor shell**, not merely a heuristic spectral resemblance.

For odd squarefree primitive conductor `r` and `(t,r)=1`,

\[
\boxed{
\sum_{\chi\bmod r}^{*}\epsilon_\chi^2\chi(t)
=
\frac1r\sum_{d\mid r}
\mu(r/d)\phi(d)
S\!\left(1,\overline{(r/d)}^{\,2}\bar t;d\right),
}
\tag{0.1}
\]

where

\[
\epsilon_\chi:=\frac{\tau_r(\chi)}{\sqrt r}
\]

and `S(m,n;c)` is the classical complete Kloosterman sum.  Multiplying by the **physical** conductor factor `mu(r)/phi(r)` gives

\[
\boxed{
\frac{\mu(r)}{\phi(r)}
\sum_{\chi\bmod r}^{*}\epsilon_\chi^2\chi(t)
=
\frac1{r\phi(r)}\sum_{d\mid r}
\mu(d)\phi(d)
S\!\left(1,\overline{(r/d)}^{\,2}\bar t;d\right).
}
\tag{0.2}
\]

Thus the physical Möbius sign is not erased.  On the top shell `d=r`, it becomes literally

\[
\boxed{\frac{\mu(r)}rS(1,\bar t;r).}
\tag{0.3}
\]

For the M2 variables after one-prime dualization,

\[
\bar t\equiv -Nha\,\overline{s p_2}\pmod r,
\]

so the top shell is equivalently a genuine fixed-modulus bilinear Kloosterman kernel

\[
\boxed{
\frac{\mu(r)}rS(A_{r,s,p_2}a,h;r),
\qquad
A_{r,s,p_2}\equiv -N\overline{s p_2}\pmod r.
}
\tag{0.4}
\]

This is a real structural advance over the earlier statement that root numbers “might” admit a spectral attack: the root-number covariance is now connected by an exact identity to the kernel class of current complete-Kloosterman theorems.

However the first physical prime polynomial becomes a **full conductor-width additive Fourier vector** `a mod r`.  Current 2026 fixed-modulus Kloosterman theorems are strong on one interval/block, but a blockwise application followed by even the most optimistic positive Cauchy restoration of the full Fourier width costs more power than the theorem saves.  This remains true under an idealized continuous choice of the best conductor divisor in Pascadi's Theorem 7.1.

Therefore G742 does **not** obtain the extra fixed negative logarithm required for the unrestricted near-primitive squarefree-composite family.  The remaining theorem must retain coherence across the full prime-Fourier vector, and preferably across conductor/divisor shells, **before** a positive norm spends the surviving `mu/root-number/kappa` phases.

\[
\boxed{\text{M2 remains OPEN. Binary Goldbach remains OPEN.}}
\]

---

## 1. Starting packet and scale

On the balanced M2 strip

\[
\frac47<\beta<\frac7{12},
\qquad
Q=N^{1/2},
\qquad
H=Q^{2\beta-1},
\qquad
P=Q^\beta,
\qquad
P^2=QH.
\tag{1.1}
\]

The hostile-certified conductor decomposition leaves the near-primitive primitive-conductor family `r=Q^(1-o(1))`.  On one fixed legal lift/descendant/tensor cell, suppressing only notation and **not** any physical sign, the primitive-character factor has the shape

\[
\frac{\mu(r)}{\phi(r)}
\sum_{\chi\bmod r}^{*}
\tau_r(\chi)\overline{\chi(N)}
\chi(s)
H_{s,\chi}
P_{1,\chi}P_{2,\chi},
\tag{1.2}
\]

with

\[
H_{s,\chi}
=
\sum_{h\asymp H\atop(h,s)=1}a_h\overline{\chi(h)},
\qquad
P_{i,\chi}
=
\sum_{p_i\asymp P}b_i(p_i)\chi(p_i).
\tag{1.3}
\]

The exact inducing-lift coefficient, target/numerator factors, Route125 `kappa` sign, squarefree/unit masks and the corrected descendant variables multiply (1.2) as fixed legal cell data.  G742 never sets `s=1` in the full argument and never removes `(h,s)=1`; it simply performs the transform below **inside a fixed legal state**.

This is important after G718: the old Route365 `j=svk` state collapse is refuted once the essential `(h,s)=1` mask is retained.  G742 does not use that obsolete collapse.

The frozen G679 prime-conductor benchmark shows that the clean physical tensor already reaches the literal `N/log N` boundary.  Consequently the strategically missing gain is only a fixed negative logarithm (after the declared fixed restoration budget), not a new fixed power of `N`.

**Classification:** hostile-certified/current project starting geometry plus frozen G679 benchmark.

---

## 2. Exact one-prime additive dualization

For fixed primitive `chi mod r`, define the additive Fourier transform of the first prime polynomial

\[
B_r(a):=
\sum_{p_1\asymp P}b_1(p_1)e_r(ap_1).
\tag{2.1}
\]

The Gauss identity gives, exactly,

\[
\boxed{
P_{1,\chi}
=
\frac1{\tau_r(\bar\chi)}
\sum_{a\bmod r}
\bar\chi(a)B_r(a).
}
\tag{2.2}
\]

Indeed

\[
\sum_{a\bmod r}\bar\chi(a)e_r(ap)
=
\chi(p)\tau_r(\bar\chi).
\]

Because `chi` is primitive,

\[
\tau_r(\chi)\tau_r(\bar\chi)=\chi(-1)r,
\]
so

\[
\boxed{
\frac{\tau_r(\chi)}{\tau_r(\bar\chi)}
=
\chi(-1)\epsilon_\chi^2.
}
\tag{2.3}
\]

Now fix one `h`, `p_2`, `a` and the legal lift/descendant coordinates.  The remaining character factor in (1.2) is

\[
\chi(-1)\chi(s)\chi(p_2)
\overline{\chi(Nha)}
=
\chi(t),
\tag{2.4}
\]

where

\[
\boxed{
t\equiv -s p_2\overline{Nha}\pmod r,
\qquad
\bar t\equiv -Nha\overline{s p_2}\pmod r.
}
\tag{2.5}
\]

Thus one physical prime dualization converts the primitive-character core exactly to

\[
\boxed{
\sum_{\chi\bmod r}^{*}\epsilon_\chi^2\chi(t).
}
\tag{2.6}
\]

No h-Poisson transform and no positive norm has occurred.  Every physical exterior sign is still available linearly.

**Classification:** proved exact algebraic transform.

---

## 3. Primitive `epsilon^2` projector = Kloosterman divisor shell

### Theorem 3.1

Let `r` be odd and squarefree and `(t,r)=1`.  Then (0.1) holds:

\[
\sum_{\chi\bmod r}^{*}\epsilon_\chi^2\chi(t)
=
\frac1r\sum_{d\mid r}
\mu(r/d)\phi(d)
S\!\left(1,\overline{(r/d)}^{\,2}\bar t;d\right).
\tag{3.1}
\]

### Proof

Open the two Gauss sums:

\[
\sum_{\chi}^{*}\epsilon_\chi^2\chi(t)
=
\frac1r
\sum_{x,y\bmod r}^{\times}
 e_r(x+y)
\sum_{\chi\bmod r}^{*}\chi(txy).
\tag{3.2}
\]

For squarefree `r`, the primitive-character projector on units is

\[
\boxed{
\sum_{\chi\bmod r}^{*}\chi(z)
=
\sum_{d\mid r\atop z\equiv1\ (d)}
\mu(r/d)\phi(d).
}
\tag{3.3}
\]

This follows prime-by-prime: at a prime `p`, summing all nonprincipal characters gives `p-2` if `z=1 mod p` and `-1` otherwise, exactly the local expansion of the right side.

Insert (3.3) into (3.2).  Fix `d|r` and put `e=r/d`.  The congruence is

\[
txy\equiv1\pmod d.
\]

CRT separates the `d` and `e` coordinates.  The two unrestricted `e`-unit sums contribute `c_e(1)^2=1` because `e` is squarefree.  On the `d` coordinate substitute

\[
x'=\bar e x.
\]

Then

\[
\bar e(x+y)
\longrightarrow
x'+\bar e^{\,2}\bar t\,\bar x',
\]

which is exactly

\[
S\!\left(1,\bar e^{\,2}\bar t;d\right).
\]

Summing the divisor projector coefficients proves (3.1).  ∎

Multiplying by `mu(r)/phi(r)` and using squarefreeness,

\[
\mu(r)\mu(r/d)=\mu(d),
\]

gives (0.2).

**Classification:** new proved exact identity.

---

## 4. The exact M2 signed Kloosterman-shell normal form

Combining Sections 2 and 3, one fixed legal M2 lift/descendant/tensor cell becomes a linear sum over

\[
r,\ s,\ h,\ p_2,\ a
\]

of the prime Fourier coefficient `B_r(a)` times

\[
\boxed{
\frac1{r\phi(r)}
\sum_{d\mid r}
\mu(d)\phi(d)
S\!\left(
1,
- Nha\,\overline{s p_2}\,
\overline{(r/d)}^{\,2};
 d
\right).
}
\tag{4.1}
\]

All inverses are understood on the inherited unit support.  The external Route125/`kappa`, lift, numerator and localizer coefficients remain exactly where they were; (4.1) is linear in them.

The top shell `d=r` is

\[
\boxed{
\frac{\mu(r)}r
S\!\left(1,-Nha\overline{s p_2};r\right)
=
\frac{\mu(r)}r
S(A_{r,s,p_2}a,h;r).
}
\tag{4.2}
\]

Therefore:

1. the physical conductor Möbius sign survives as `mu(r)` on the top complete-Kloosterman shell;
2. every proper shell also retains a literal Möbius sign `mu(d)`;
3. root-number orthogonality is not an independent random source — after one exact dualization it becomes arithmetic interference between complete-Kloosterman divisor shells;
4. unlike the direct primitive-projector reassembly of Route204, the theorem-facing kernel after dualizing one prime is now genuinely a **complete Kloosterman sum**, so modern fixed-modulus Kloosterman technology is a literal local near-match rather than the wrong kernel.

Proper shells are not discarded.  For a fixed small quotient `r/d`, their size differs only by constants/powers of that quotient, not automatically by a negative power of `N`.  A future successful theorem may use cancellation **between** shells; G742's negative result below applies only when shells/blocks are estimated positively enough to lose that interference.

**Classification:** new proved exact normal form and scope guardrail.

---

## 5. The full additive Fourier width is the new obstruction

Since `P<r` throughout M2, Parseval for (2.1) gives

\[
\boxed{
\sum_{a\bmod r}|B_r(a)|^2
=r\sum_{p_1}|b_1(p_1)|^2.
}
\tag{5.1}
\]

Thus the first physical prime does not become a short dual variable.  Its additive transform occupies the whole residue interval

\[
a\bmod r,
\]

of length `r`.

This is the decisive distinction from a hypothetical short Voronoi dual.  A fixed-modulus Kloosterman theorem may be applied on an interval/block in `a`, but restoring all such blocks is part of the physical theorem and cannot be omitted.

No claim is made that `B_r(a)` is random or pointwise small.  Only its exact Parseval norm is used.

**Classification:** proved exact Fourier-norm fact.

---

## 6. Pascadi 2026 blockwise attachment: exact restoration no-go for this architecture

G742 directly audited Alexandru Pascadi, *Non-Abelian Amplification and Bilinear Forms with Kloosterman Sums*, GAFA (published 21 August 2026), especially Theorem 7.1.

For a fixed squarefree conductor `r`, the theorem estimates

\[
\sum_{m,n}\alpha_m\beta_nS(am,n;r)
\]

and, for a factorization parameter `d|r`, has the relevant sixth-root bracket

\[
\left(
\frac{dM^3N}{r^3}
+
\frac{fM^2}{r^2}
+
\frac{f}{d^2}
\right)^{1/6},
\tag{6.1}
\]

where for squarefree `r` and `d|r` the optimistic choice is `f=d`.

The local kernel (4.2) is literal Pascadi shape for fixed `(r,s,p_2)`.

Put

\[
H=r^\eta,
\qquad
\eta=2\beta-1\in\left(\frac17,\frac16\right),
\tag{6.2}
\]

and split the full `a`-range into blocks of length

\[
M=r^\theta.
\tag{6.3}
\]

There are `r^(1-theta)` blocks.  Even if all block contributions could be restored by the best positive Cauchy step, the unavoidable block-count cost is

\[
\boxed{r^{(1-\theta)/2}.}
\tag{6.4}
\]

### 6.1 Blocks at least as long as `H`

Assume `theta>=eta` and write the ideal divisor size as

\[
d=r^\delta.
\]

The three powers inside (6.1) are

\[
\delta+3\theta+\eta-3,
\qquad
\delta+2\theta-2,
\qquad
-\delta.
\tag{6.5}
\]

G742 optimizes over **continuous** `0<=delta<=1`.  This is deliberately more favorable than the literal theorem, because an actual divisor of the exact optimal size need not exist.

If

\[
\theta+\eta\le1,
\]

the ideal per-block saving exponent is

\[
\boxed{s(\theta)=\frac{1-\theta}{6}.}
\tag{6.6}
\]

But the Cauchy restoration cost is `(1-theta)/2`, so

\[
\boxed{
s(\theta)-\frac{1-\theta}{2}
=-\frac{1-\theta}{3}<0.
}
\tag{6.7}
\]

If

\[
1-\eta\le\theta<1-\eta/3,
\]

the ideal per-block saving is

\[
\boxed{s(\theta)=\frac{3-3\theta-\eta}{12}.}
\tag{6.8}
\]

Then

\[
\boxed{
s(\theta)-\frac{1-\theta}{2}
=-\frac{3(1-\theta)+\eta}{12}<0.
}
\tag{6.9}
\]

For

\[
\theta\ge1-\eta/3,
\]
there is no positive power saving from this bracket even before restoration.

### 6.2 Blocks shorter than `H`

If `theta<eta`, swap the theorem's two lengths.  A crude bound already suffices: the sixth-root factor cannot provide more than `r^{-1/6}` of saving, whereas

\[
\frac{1-\theta}{2}
>
\frac{1-\eta}{2}
>
\frac5{12}.
\]

Hence short blocks are even farther from paying for their restoration.

### 6.3 Conclusion of the test

Therefore, even after granting:

- an ideal continuous divisor `d=r^delta` on every block;
- no loss from the fixed lift/descendant coordinates;
- the best Cauchy rather than triangle restoration;
- no cost from proper-shell bookkeeping;

one still has

\[
\boxed{
\text{local Pascadi saving}<\text{full prime-Fourier block restoration cost}.
}
\tag{6.10}
\]

This is an architecture no-go for

\[
\boxed{
\text{one-prime Gauss dualization}
\to
\text{shell/blockwise fixed-modulus Kloosterman estimate}
\to
\text{positive block restoration}.
}
\tag{6.11}
\]

It is **not** an impossibility theorem for a full-vector spectral transform, cross-shell cancellation, or cross-conductor signed covariance.

**Classification:** literature-dependent local theorem + proved exponent/restoration no-go for the stated architecture.

---

## 7. Finite exact/exponent diagnostics

`outputs/G742/CHECKER.py` performs two independent diagnostics.

### 7.1 Exact `epsilon^2` identity

It enumerates primitive characters for small odd squarefree conductors and compares the left side of (3.1) to the Kloosterman divisor shell.  Preserved output:

```text
PASS epsilon^2 Kloosterman-shell cases=284 maxerr=2.124e-13
```

### 7.2 Restoration barrier

It samples the full M2 `eta` interval, additive-Fourier block exponents and continuous divisor sizes.  Preserved output:

```text
PASS Pascadi block-restoration cells=3990 max(saving-Cauchy_cost)=-0.023810
G742 EXACT/EXPONENT DIAGNOSTICS PASS
finite checks are diagnostic only
```

The finite character computation is diagnostic confirmation of an algebraic theorem already proved in Section 3.  The exponent grid is diagnostic confirmation of the exact inequalities in Section 6.

---

## 8. Other spectral/root-number interfaces

### 8.1 Kwan–Leung 2025

Kwan–Leung, *Character sum, reciprocity, and Voronoi formula*, BLMS 57 (2025), proves a sophisticated character-sum reciprocity identity and tracks root-number factors through Petersson/Poisson/Voronoi transforms.

This is strong structural evidence that squared/root-number phases can survive genuine automorphic transformations.  But the printed result is an **identity tied to automorphic Fourier coefficients and fixed character data**, not a varying-squarefree-conductor inequality for the Route125 full prime-Fourier vector.  G742 imports no positive bound from it.

### 8.2 Blomer–Pascadi 2026

The project's hostile-audited current primary TeX gives strong fixed-modulus bilinear complete-Kloosterman estimates.  After (4.2) the kernel is now correct, but the same full-`a mod r` Fourier-width problem remains.  No printed theorem was found which keeps all Fourier blocks coherent while simultaneously retaining the conductor Möbius sign and the lift/descendant coordinates.

### 8.3 Ordinary positive character large sieves

They remain fixed-power/logarithmically critical because multiplying coefficients by unit phases `mu(r) epsilon_chi` does not change a positive Hilbert norm.  G742 therefore does not return to the already-audited positive direct-sum architecture.

**Classification:** structural/literature near-matches only; no additional positive estimate.

---

## 9. Exact descendant and sign ledger

The task requires that the bypass not gain its saving by silently deleting difficult descendants.  G742 satisfies that requirement as follows.

1. **Fixed adversarial target.** `N` is fixed throughout.  No target average is introduced.
2. **Inducing lift.** The lift `s` remains in (2.5)/(4.1).  The exact mask `(h,s)=1` remains in the h-sum.  No obsolete `j=svk` collapse is used.
3. **Numerator/target/coprimality descendants.** G742's dualization is pointwise in these finite/polylogarithmic labels.  Their masks and coefficients are carried into the Fourier/Kloosterman coefficient family.  A future analytic theorem must be coefficient-uniform over them; G742 does not claim automatic restoration from a clean theorem.
4. **Physical Möbius sign.** `mu(r)` is retained linearly until (0.2), where it becomes `mu(d)` on the divisor shell.  After a positive blockwise Cauchy step in Section 6, that sign is declared spent and is never reused.
5. **Root number.** `epsilon_chi` is not treated as a random sign.  It is transformed exactly to `epsilon_chi^2`, then exactly to the Kloosterman shell.
6. **Route125 / kappa sign.** It is an external linear cell coefficient through Sections 2–4.  It is not reused after any positive norm.
7. **One-count structure.** One physical prime polynomial is transformed once; no duplicate factor labels are introduced.
8. **Proper shells.** They remain part of the exact identity.  The negative theorem comparison does not claim they are negligible.

Thus the new normal form is compatible with the corrected G718 mask-aware lift geometry, although no whole-family analytic estimate is proved.

---

## 10. Weakest useful successor theorem after G742

The cleanest successor is no longer a vague “root-number large sieve.”  G742 exposes a more concrete target.

Let `B_r(a)` be the physical prime Fourier transform (2.1), retain the exact legal lift/descendant coefficients, and let the signed divisor shell be (4.1).  A sufficient new theorem would give, after the natural two-prime density and all declared fixed logarithmic restoration budgets are accounted for, **any additional fixed negative logarithm** in the full linear aggregate

\[
\boxed{
\sum_{r\asymp Q}^{sf}
\sum_{s,\mathrm{desc}}
\sum_{a\bmod r}
\sum_{h\asymp H}
\sum_{p_2\asymp P}
\mathcal A_{r,s,\mathrm{desc}}(a,h,p_2)
\frac1{r\phi(r)}
\sum_{d\mid r}
\mu(d)\phi(d)
S(A_{d,r/d,s,p_2}a,h;d),
}
\tag{10.1}
\]

**before** blockwise/direct-sum positivity.

Equivalent useful theorem languages are:

- a full-prime-Fourier-vector Kloosterman large sieve retaining cross-block coherence;
- a signed cross-conductor spectral reciprocity theorem retaining `mu(r)` and the complete divisor shell;
- a mixed same-character moment directly giving `L^{-delta}` in the original near-primitive Gauss covariance;
- a trace formula in which the proper `d|r` shells and top shell are one coherent spectral object rather than separately normed families.

A fixed power of `Q` would be far stronger than needed.  The present strategic target is only a fixed negative logarithm beyond the fixed restoration ledger.

No current audited theorem proves (10.1).

---

## 11. Claim ledger

| Claim | G742 status |
|---|---|
| near-primitive signed primitive-character cubic covariance is the live M2 wall | **maintained project input** |
| G718 mask-aware lift correction supersedes Route365 state collapse | **frozen hostile input** |
| one-prime additive dualization (2.2) | **PROVED exact** |
| `tau(chi)/tau(bar chi)=chi(-1) epsilon_chi^2` | **PROVED exact** |
| primitive `epsilon^2` projector identity (3.1) | **NEW PROVED LEMMA** |
| physical `mu(r)` becomes shell `mu(d)` | **NEW PROVED consequence** |
| top shell is `mu(r)/r S(Aa,h;r)` | **NEW PROVED consequence** |
| proper shells are automatically power-small | **NO / not claimed** |
| first-prime Fourier vector has full conductor width | **PROVED by exact transform/Parseval** |
| Pascadi Theorem 7.1 is a literal local kernel match for fixed top shell | **PRIMARY-SOURCE PASS** |
| ideal blockwise Pascadi gain pays positive full-width restoration | **NO / PROVED NEGATIVE for this architecture** |
| Kwan–Leung directly gives the required varying-conductor inequality | **NO / structural near-match only** |
| positive Hilbert large sieve can exploit root-number phase after norming | **NO** |
| cross-shell or cross-conductor signed spectral theorem is impossible | **NO / explicitly not claimed** |
| required extra fixed logarithm | **OPEN** |
| whole M2 deletion | **OPEN** |
| binary Goldbach | **OPEN** |

---

## 12. Provenance

Direct task/project inputs include:

```text
659440924DDF2C80A1E9B15A85B8E7C5DCAA3BA3B840A2EBC4FDA370C3E1B158  tasks/G742.md
71EBCFEBED4A2437010CFA94F821495FE9D895D76F27E4F35839EB8F674F7379  Wave32 BATCH_23 manifest
92BC30A96972EC5575F51A46C63479C87DCF5A3E2738A8C2659B30981AA28707  Route190
72F6814C81327637C814EF99CD08C1E275A396E436037A1259D184A896F31F0F  Route204
11564B68AA26E732550CB61DA477218D66D9DA610653BE02F657848AFC59E099  Route249
8E45694C560D88FC25146E122F0E2A5596952E086F192416886DC2F466BEBB07  Route338
4B6EF0A5EA687CE758C0091834808DB91837B0C94AAE89A0CFA0315B8121FD27  Route324
DB61C69482A754FBF5B57434BE75A56B50973A11F6D571D60D8AB848E7EF20D3  G679 RESULT
492530726645317A9817A6EF7A7A758E9F24279D5E1C50F581B3CDFCFDD0B76A  G695 RESULT
28299184BF3433BD08EF1CA9F6CAACF7791670A7ADFF25EE997928A14A0B1D76  G711 RESULT
56C500EF238421DA614BBEC9B87CA2EC7D64A234FAB2DFFC4D6E2F09A53DF485  G718 RESULT
```

Task-owned source audit:

```text
ED62ED6A1CAA37E3219310EBA22776D102C6118EDAB1F5790F3E9747A59C8384  outputs/G742/SOURCE_AUDIT.md (pre-freeze hash)
```

Primary/current sources directly audited for the theorem-interface classification include:

- Alexandru Pascadi, *Non-Abelian Amplification and Bilinear Forms with Kloosterman Sums*, GAFA (2026), published 21 August 2026, Theorem 7.1 and highlighted balanced-composite applications;
- Chung-Hang Kwan and Wing Hong Leung, *Character sum, reciprocity, and Voronoi formula*, BLMS 57 (2025), 3797–3823;
- the project-cached hostile-audited Blomer–Pascadi 2026 primary TeX for the fixed-modulus complete-Kloosterman comparison;
- Iwaniec 2022 only through the frozen G679 benchmark, not as a new positive G742 theorem.

No withdrawn/corrected theorem is used positively.  No target average is used.  No Lean/lake is used.  No push is performed.

---

## Bottom line

G742 does not find the missing logarithm, but it materially sharpens the direct pre-positivity route.

Dualizing exactly one physical prime converts the single Gauss/root-number weight to `epsilon_chi^2`; primitive-character summation then gives an exact signed complete-Kloosterman divisor shell.  The top conductor term is literally

\[
\frac{\mu(r)}rS(Aa,h;r),
\]

so current Kloosterman technology finally has the **right local kernel**.

The obstruction moves one level deeper: the physical prime becomes a full conductor-width Fourier vector.  Current fixed-modulus theorems win on one block, but even an idealized best-divisor Pascadi gain is strictly smaller than the Cauchy cost of restoring all Fourier blocks.  Therefore shellwise/blockwise positivity cannot supply the extra logarithm.

The next theorem should act on the entire prime-Fourier/Kloosterman divisor shell coherently, preserving cross-block, cross-shell and preferably cross-conductor signs until after cancellation has occurred.  That is a more precise target than a generic root-number large sieve, but it remains genuinely new mathematics.

\[
\boxed{\textbf{No M2 deletion is proved. Goldbach remains OPEN.}}
\]
