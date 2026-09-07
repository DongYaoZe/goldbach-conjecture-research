# G934 RESULT — Hybrid Bettin–Chandee plus Parseval on the M2 top shell

Date: 2026-09-01
Durable child: `goldbach-g934-260901`
Logical session: `s_b0422a5581a6015b6d2b3318`

## Verdict

\[
\boxed{\textbf{STRUCTURAL NO-GO FOR THE LITERAL CURRENT BC + PARSEVAL HYBRID}}
\]

The hostile-certified one-sided Cauchy + complete Parseval repair and G824's literal Bettin--Chandee estimate are **alternative ways of spending the same reciprocal oscillation**, not two independent gains that can be multiplied on the remaining M2 top collar.

More precisely, on the literal top shell `v=r/d=1` (and equally on a fixed polylogarithmic near-top collar after harmless `s,v=L^{O(1)}` bookkeeping), write

\[
Q=N_0^{1/2},\qquad H=Q^\eta,\qquad P=Q^\beta,
\qquad \beta=\frac{1+\eta}{2},
\qquad \frac17<\eta<\frac16,
\qquad P^2=QH.
\tag{934.1}
\]

For one fixed legal lift `s` and top modulus `d=r\asymp Q/s`, the exact pre-Parseval packet has the form

\[
S_d
=\sum_{p_2\asymp P} b_2(p_2)
A_d(\overline{p_2}),
\tag{934.2}
\]

where

\[
A_d(x)
=\sum_{h\asymp H}\sum_{p_1\asymp P}
 a_h b_1(p_1)
 e_d\!\left(N_0h\,\overline{s p_1}\,x\right).
\tag{934.3}
\]

On each certified separated tensor cell the coefficient is the product `a_h b_1(p_1)` shown above; inherited unit masks and fixed-complexity smooth/tensor factors are absorbed into these one-variable factors and `b_2`. This is exactly the G867/G868 top-shell coordinate, and no target average is used.

G867 applies one Cauchy in `p_2`:

\[
|S_d|^2
\le \|b_2\|_2^2\,\mathcal M_d,
\qquad
\mathcal M_d
:=\sum_{p_2\asymp P}^{\rm prime}
|A_d(\overline{p_2})|^2.
\tag{934.4}
\]

Then positivity permits completion to all residues and exact Parseval. On `d>8HP` the resulting collision relation is diagonal, giving

\[
|S_d|\ll \frac{P\sqrt{Hd}}{\log P}L^{O(1)}
\tag{934.5}
\]

for prime-indicator normalization. At `d\asymp Q` this is `P^2/\log P`; G868/G869 show that the one prime-density logarithm is exactly consumed by the physical Route125 factor `\asymp\log N`, leaving the top collar at critical `Q^2L^{0+O(1)}` scale. Thus one more genuine negative logarithm is still required.

G934 tests every direct place where the G824 Bettin--Chandee gain might be inserted into this architecture. The result is negative for exact structural reasons.

### Main no-double-count conclusion

1. **BC before Cauchy/Parseval is just G824.** It spends the original linear reciprocal phase
   \[
   e_d\!\left(N_0h\overline{s p_1p_2}\right)
   \]
   across the joint `(h,p_1,p_2,d)` family. On the literal top shell it remains power-supercritical by
   \[
   Q^{4\eta/5-1/20},
   \]
   so it is weaker than the Parseval repair for the top-collar purpose.

2. **BC after complete Parseval is impossible without reusing spent oscillation.** After (934.4) is completed to all residues, additive orthogonality removes the reciprocal phase exactly and leaves only a positive diagonal energy. There is no residual Kloosterman-fraction phase on which G824 can legally be applied.

3. **The only nontrivial hybrid location is before completion, on the sampled second moment `\mathcal M_d`.** Expanding `\mathcal M_d` gives the exact TT* kernel
   \[
   \boxed{
   \mathcal M_d
   =\sum_{p_2}
   \sum_{h,p_1}\sum_{h',p_1'}
   a_hb_1(p_1)\overline{a_{h'}b_1(p_1')}
   e_d\!\left(
   N_0(hp_1'-h'p_1)
   \overline{s p_1p_1'p_2}
   \right).
   }
   \tag{934.6}
   \]
   This is the exact remaining oscillatory object.

4. **Fixing the conjugate copy and the modulus makes a legal BC form, but BC then loses its modulus-family strength and is worse than trivial by a fixed power.** Fix `(h',p_1',d)`. The conjugate factor depending on `p_2` may be absorbed into the `m=s p_1p_2` coefficient, so the remaining inner sum is a genuine Bettin--Chandee form with
   \[
   A=H,\qquad M\asymp P^2=QH,\qquad N\asymp Q,
   \tag{934.7}
   \]
   but with the `n`-coefficient supported at this single fixed `d`, hence `\|\beta\|_2=1`. With prime density,
   \[
   \|\alpha\|_2\ll \frac P{\log P},\qquad
   \|\nu\|_2\ll H^{1/2}.
   \tag{934.8}
   \]
   Direct substitution into the primary Bettin--Chandee `M\ge N` proof-level bound gives
   \[
   I_{h',p_1';d}
   \ll \frac{Q^{11/8+2\eta}+Q^{29/20+39\eta/20}}{\log P}
   Q^{o(1)}.
   \tag{934.9}
   \]
   The trivial prime-counting bound for the same fixed `(h',p_1',d)` inner sum is
   \[
   I_{h',p_1';d}
   \ll \frac{H P^2}{(\log P)^2}
   =\frac{Q^{1+2\eta}}{(\log P)^2}.
   \tag{934.10}
   \]
   Hence the two BC branches are worse than trivial by respectively
   \[
   Q^{3/8}\log P
   \tag{934.11}
   \]
   and
   \[
   Q^{9/20-\eta/20}\log P,
   \tag{934.12}
   \]
   where
   \[
   \frac{53}{120}\le \frac9{20}-\frac\eta{20}\le \frac{31}{70}.
   \tag{934.13}
   \]
   Thus **the fixed-modulus BC insertion cannot improve even the pre-Parseval sampled moment, let alone supply the missing logarithm**.

5. **Keeping `d` variable to recover the genuine G824 modulus average breaks the separated-coefficient interface after TT*.** With `(h',p_1')` frozen but `d` varying, the conjugate factor
   \[
   e_d\!\left(-N_0h'\overline{s p_1'p_2}\right)
   \]
   depends jointly on `p_2` and `d`; it cannot be absorbed into either a pure `m`-coefficient or a pure `d`-coefficient. Equivalently, combining the two phases as in (934.6) produces a coefficient supported on a joint graph
   \[
   (a,m)=\big(hp_1'-h'p_1,\ s p_1p_1'p_2\big),
   \]
   i.e. a matrix coefficient `\gamma_{a,m}`, whereas the Bettin--Chandee theorem accepts separated arbitrary sequences `\nu_a\alpha_m\beta_d`. Low representation multiplicity of this graph does not imply rank-one/separated factorization. Any nuclear/SVD decomposition cost would be a new theorem/input and cannot be silently treated as free.

6. **Global Cauchy across the conductor family preserves `\mu(r)` but destroys the fixed-modulus Parseval identity.** Cross terms then involve different moduli `d,d'`; there is no common finite additive group on which the G867 exact orthogonality applies. Therefore this route is not “BC plus the same Parseval repair”; it is a genuinely new cross-level theorem problem.

Consequently the current scalar Bettin--Chandee theorem and the current fixed-modulus Parseval theorem cannot be sequentially combined to obtain a further logarithm without either (i) double-counting already-spent reciprocal oscillation, (ii) leaving the theorem's separated coefficient class, or (iii) abandoning the fixed-modulus orthogonality that supplies the `H` repair.

\[
\boxed{
\textbf{The best current top-shell estimate remains the Parseval critical-scale bound, not a product of BC and Parseval gains.}
}
\tag{934.14}
\]

This is a no-go only for the **literal current interfaces**. It is not a theorem that every conceivable BC-inspired TT* or spectral hybrid is impossible.

---

## 1. Exact top-shell chronology

The G824 exact divisor phase is

\[
e_d\!\left(N_0h\overline{e s p_1p_2}\right),
\tag{934.15}
\]

where `e=r/d`. On the literal top shell `v=e=1` this is

\[
\boxed{
e_d\!\left(N_0h\overline{s p_1p_2}\right).
}
\tag{934.16}
\]

This is the same physical reciprocal phase that appears in the G867 packet. There are not two copies of it.

The chronology is therefore:

- before Cauchy: the phase is linear and G824-compatible across `(h,p_1,p_2,d)`;
- after one-sided Cauchy but before completion: the phase becomes the TT* difference phase (934.6);
- after completion + Parseval: the phase is consumed by exact orthogonality and only collision energy remains.

The physical first and second primes are counted once. The TT* conjugate copy is introduced by squaring in Cauchy; it is not a second physical prime pair that can supply another independent prime-density factor.

No physical Möbius, `\kappa`, or root-number sign is reused after positivity. The fixed-`d` Parseval repair does not use the outer `\mu(r)` sign; that sign remains a legal resource only until the final conductor triangle, but exploiting it requires a new cross-level theorem rather than a second application of the same fixed-modulus argument.

---

## 2. Exact TT* expansion

From (934.3),

\[
\begin{aligned}
|A_d(\overline{p_2})|^2
&=
\sum_{h,p_1}\sum_{h',p_1'}
 a_hb_1(p_1)\overline{a_{h'}b_1(p_1')}\\
&\qquad\times
 e_d\!\left(
 N_0\left(h\overline{s p_1p_2}
 -h'\overline{s p_1'p_2}\right)
 \right).
\end{aligned}
\tag{934.17}
\]

Since every displayed factor is a unit modulo `d`,

\[
h\overline{s p_1p_2}
-h'\overline{s p_1'p_2}
\equiv
(hp_1'-h'p_1)\overline{s p_1p_1'p_2}\pmod d,
\tag{934.18}
\]

which proves (934.6) exactly.

The diagonal collision in complete Parseval is much stronger than any estimate: because `d>8HP`,

\[
h\overline{p_1}\equiv h'\overline{p_1'}\pmod d
\Longrightarrow
hp_1'=h'p_1
\Longrightarrow
(h,p_1)=(h',p_1').
\tag{934.19}
\]

But this identity appears only after enlarging the positive `p_2` sample moment to the full additive system. Once that enlargement has been made, the prime sampling information has been deliberately discarded. A later BC step cannot recover it.

---

## 3. Why the fixed-`d` BC calculation is the only literal post-Cauchy insertion

Fix `(h',p_1',d)` in (934.17). Then

\[
\begin{aligned}
I_{h',p_1';d}
:=\sum_{p_2}\sum_{h,p_1}
 c_{h,p_1}
 e_d\!\left(N_0h\overline{s p_1p_2}\right)
 e_d\!\left(-N_0h'\overline{s p_1'p_2}\right).
\end{aligned}
\tag{934.20}
\]

Because `d,h',p_1'` are fixed, the second exponential is a 1-bounded function of `p_2` alone and can be absorbed into the theorem-facing coefficient indexed by

\[
m=s p_1p_2.
\]

The representation multiplicity of `m` by ordered prime pairs is divisor-bounded, so the prime-normalized coefficient has

\[
\|\alpha\|_2\ll P/\log P.
\tag{934.21}
\]

The `h` coefficient has norm `\ll H^{1/2}` and the fixed modulus is represented by one nonzero `n` coefficient, so `\|\beta\|_2=1`. The theorem scale parameter remains `N\asymp Q`, because `d\asymp Q`; setting the support norm to one does **not** change the dyadic magnitude entering the BC powers.

The primary Bettin--Chandee source proves, for `M\ge N`,

\[
\mathcal B(M,N,A)
\ll
\|\alpha\|\|\beta\|\|\nu\|(MN)^\varepsilon
\left(1+\frac{|\vartheta|A}{MN}\right)^{1/4}
\left(
A^{1/2}M^{1/2}N^{3/8}
+A^{7/20}M^{3/5}N^{7/20}
\right).
\tag{934.22}
\]

Here

\[
A=H,\qquad M=QH,\qquad N=Q,\qquad |\vartheta|\asymp N_0=Q^2,
\tag{934.23}
\]

so

\[
\frac{|\vartheta|A}{MN}\asymp1.
\tag{934.24}
\]

Substituting (934.21)--(934.23) yields exactly (934.9).

The first BC branch has exponent excess `3/8` over the trivial fixed-`d` sum; the second has excess `9/20-\eta/20`, between `31/70` and `53/120`. Hence there is no hidden endpoint where fixed-`d` BC becomes logarithmically useful.

**Status:** exact algebra + direct primary-source substitution.

---

## 4. Why varying `d` restores BC only by leaving the theorem class

The genuine strength of G824 comes from keeping the denominator family `d` inside the trilinear form. But after TT*, the combined phase is

\[
e_d\!\left(
N_0 a\overline m
\right),
\qquad
 a=hp_1'-h'p_1,
\qquad
 m=s p_1p_1'p_2.
\tag{934.25}
\]

The coefficient attached to `(a,m)` is generated by the same tuple `(h,h',p_1,p_1',p_2)`. It is therefore a joint coefficient `\gamma_{a,m}`, not a product of an arbitrary `a`-sequence and an arbitrary `m`-sequence.

For `p_1\ne p_1'`, fixing `(a,p_1,p_1')` determines at most one `(h,h')` in the physical box because any two solutions differ by multiples of `(p_1,p_1')` and `H<P`. This bounded multiplicity is useful arithmetic information, but it does not turn `\gamma_{a,m}` into rank one. The published BC theorem is not a matrix-coefficient theorem and gives no bound in terms of the Frobenius norm of a general `\gamma_{a,m}`.

Therefore a successful use of the BC philosophy **inside** (934.6) would require a genuinely stronger theorem, not a legal reapplication of G824.

---

## 5. Prime-density log cannot be counted twice

G868's hostile audit established that the one-sided Cauchy/Parseval route has

\[
\|b_1\|_2\|b_2\|_2
\asymp \frac P{\log P}
\tag{934.26}
\]

at the clean arithmetic level: two prime supports produce exactly one total `1/\log P` because each is square-rooted.

In the fixed-`d` BC insertion above, the theorem-facing pair coefficient has

\[
\|\alpha\|_2\asymp P/\log P.
\tag{934.27}
\]

This is the **same two-prime counting density reorganized into one `L^2` norm**, not a new second `1/\log P`. Multiplying (934.26) and (934.27) would count the physical prime sparsity twice.

The TT* conjugate variables `h',p_1'` arise from squaring and are paid for inside the second moment; they do not represent a new physical prime family with an independent density gain.

---

## 6. Successor theorem target

G934 does not close the top collar, but it identifies exactly what a genuine BC-inspired hybrid would have to prove.

### Target A: prime-inverse TT* restriction / matrix-BC theorem

For the actual physical coefficient array on the polylog near-top collar, prove for some fixed `\delta>0`

\[
\boxed{
\mathcal M_d(C)
=\sum_{p_2\asymp P}^{\rm prime}
\left|\sum_{h,p_1}c_{h,p_1}
 e_d(C h\overline{p_1p_2})\right|^2
\ll
 d\sum_{h,p_1}|c_{h,p_1}|^2\,L^{-2\delta},
\qquad c_{h,p_1}=a_hb_1(p_1)
\text{ on each separated cell}.
}
\tag{934.28}
\]

This is the exact G869 sampled-moment target, now recognized as the correct **TT*** form of any useful “BC + Parseval” hybrid. A theorem proving (934.28) may use Bettin--Chandee-style reciprocal technology internally, but it is strictly stronger/different than the present scalar BC theorem.

Equivalently, one needs a matrix-coefficient Kloosterman-fraction estimate for the kernel (934.6) that controls the joint `(a,m)` coefficient without a power-sized rank/nuclear-norm loss.

### Target B: signed cross-level substitute

Keep the still-unspent outer `\mu(r)` before the final conductor triangle and prove a moving-modulus estimate of the schematic form

\[
\boxed{
H^{-1}
\sum_s\frac1{\phi(s)}
\sum_{r\asymp Q/s}\mu(r)\,\mathcal E_{r,s}^{\rm top}
\ll Q^2L^{-\delta}.
}
\tag{934.29}
\]

Such a theorem would replace, not supplement, the fixed-modulus positive Parseval restoration. It requires cross-level cancellation and cannot be obtained by applying complete Parseval separately for each `r` and then reusing `\mu(r)`.

No current project theorem proves (934.28) or (934.29).

---

## 7. Primary-source audit

Primary source read directly from the cached arXiv source archive:

Sandro Bettin and Vorrapan Chandee, *Trilinear forms with Kloosterman fractions*, arXiv:1502.00769; published in *Advances in Mathematics* 328 (2018), 1234--1262.

The source line used positively is the `M\ge N` completion-of-proof inequality displayed in (934.22). The current arXiv record and the published Elsevier article remain available; no correction, retraction, or withdrawal affecting this theorem was found in the 2026-09-01 audit.

No Wright theorem or other external theorem is used positively in G934.

---

## 8. Claim ledger

| Claim | G934 status |
|---|---|
| G867/G868 one-sided Cauchy + Parseval H repair | **hostile-certified project input** |
| G869 localization to polylog top collar | **frozen project input / contextual** |
| G824 literal BC phase map | **frozen project input / independently re-read primary formula** |
| top TT* identity (934.6) | **PROVED EXACTLY** |
| BC after complete Parseval | **ILLEGAL / oscillation already spent** |
| BC before Parseval | **just G824; fixed-power top deficit remains** |
| fixed-`d` BC after freezing conjugate copy | **LEGAL BUT WORSE THAN TRIVIAL BY FIXED POWER** |
| fixed-`d` first BC excess over trivial | **`Q^(3/8) log P`** |
| fixed-`d` second BC excess over trivial | **`Q^(9/20-eta/20) log P`** |
| varying-`d` TT* kernel fits published separated BC coefficients | **NO** |
| low representation multiplicity repairs factorization | **NO; multiplicity is not rank-one factorization** |
| prime-density log from BC and Parseval can be multiplied | **NO; same physical prime sparsity** |
| current literal BC+Parseval hybrid yields missing log | **NO** |
| matrix/TT* reciprocal theorem could still succeed | **OPEN successor target** |
| signed cross-level `mu(r)` theorem could still succeed | **OPEN successor target** |
| M2 | **OPEN** |
| binary Goldbach | **OPEN** |

---

## 9. Provenance

```text
67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3  00_RESEARCH_PROTOCOL.md
33073a264ad42278480327dd801e14eac227d7bf4bbbdcf2448093811cc59716  tasks/G934.md
728d4ac9eed486b5eaafb108ea69fe9577a28405186248b08361e3f6df35e045  outputs/G824/RESULT.md
352a1a01714fc57095709f2e1a99622fb0fd12bddc85979795307adb23582ba0  outputs/G867/RESULT.md
215b6272bea1857b3233c20187736eb464eeadd418e233a1a1324e202c16ac3a  outputs/G868/RESULT.md
408b5db7dee69b4ce8052cda5b201d367076011b3cae30938877b66db47de57b  outputs/G869/RESULT.md
2755e3fdbf4f5e12e5ec1763fb3fcfff2bfc5d5874657e8a105fce8bc49cbb22  literature/bettin_chandee_1502.00769_source
```

G932/G933 were not used positively; at the G934 run they were task packets without frozen RESULT evidence in the local workspace.

---

## Bottom line

The hoped-for easy hybrid does not exist. The G824 and G867 gains are not orthogonal resources. Bettin--Chandee needs the reciprocal phase to remain a **linear separated trilinear form over the varying modulus family**. Parseval recovers the missing `H` only after one-sided Cauchy turns that same phase into a fixed-modulus TT* energy and then exact orthogonality consumes it.

The only place where both ideas visibly coexist is the uncompleted TT* kernel (934.6). There the present BC theorem either becomes fixed-modulus and loses by a large fixed power, or, if the modulus is kept variable, encounters a genuinely matrix-valued `(a,m)` coefficient outside the published theorem class.

Therefore the next “BC + Parseval” advance must be a **new TT* / matrix-coefficient reciprocal theorem**, quantitatively at least strong enough to prove the sampled inverse-prime restriction gain (934.28), or a new signed cross-level substitute using the still-live outer `\mu(r)` before positivity.

\[
\boxed{\textbf{No extra logarithm is proved by the literal hybrid. M2 and binary Goldbach remain OPEN.}}
\]
