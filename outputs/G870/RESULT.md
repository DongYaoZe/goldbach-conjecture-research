# G870 RESULT — hostile source/interface audit of G828 level-d spectralization

Date: 2026-09-01 (+08:00)
Logical session: `s_0778c0bcf1c7e472830bb693`

## Executive verdict

\[
\boxed{\textbf{REPAIR-PASS: THE CORE LEVEL-}d\textbf{ SPECTRALIZATION AND }V_d\textbf{ REDUCTION SURVIVE HOSTILE AUDIT.}}
\]

G870 independently audits frozen/hash-valid G828, including the finite Kloosterman completion, the Ramanujan baseline subtraction, the isolation of the physical modulus `c=d` inside the level-`d` infinity-cusp Kuznetsov formula, Drappeau's regular and exceptional spectral large sieves, the coefficient norms, and the fixed-target masks.

The central theorem-facing bound of G828 is correct after two explicit repairs to its statement:

\[
\boxed{
|\mathcal T_d^{\circ}(C)|
\ll
(\log N)^{O(1)}\sqrt{dH\,V_d},
}
\tag{870.1}
\]

where

\[
V_d=\sum_{r\in(\mathbb Z/d\mathbb Z)^\times}
\left|F_d(r)-\frac{T_d}{\phi(d)}\right|^2,
\tag{870.2}
\]

\[
F_d(r)=\sum_{p_1p_2\equiv r\,(d)}b_1(p_1)b_2(p_2),
\qquad
T_d=\sum_{p_1,p_2}b_1(p_1)b_2(p_2).
\tag{870.3}
\]

The two repairs are:

1. **Unit-mask repair.** G828 writes only `(h,s)=1` in the displayed `h`-sum, but its Ramanujan identity
   \[
   c_d(Ch)=\mu(d)
   \tag{870.4}
   \]
   also needs `(h,d)=1`. This condition is not a new assumption: it is inherited from the primitive-character support because the pre-Poisson packet contains
   \[
   u=s p_1p_2\overline{Nh}\pmod r,
   \tag{870.5}
   \]
   with `r=vd`. Hence `(Nh,r)=1` on every nonzero physical term, so `(h,r)=1` and therefore `(h,d)=1`. The repaired coefficient is
   \[
   a_h^{\rm phys}=a_h\,1_{(h,s)=1}\,1_{(h,r)=1}
   \tag{870.6}
   \]
   together with any already-separated one-variable localizer masks. Drappeau's spectral large sieve accepts arbitrary coefficients, so carrying this missing mask costs nothing analytically.

2. **Scale repair.** The physical M2 relation is
   \[
   \boxed{P^2=QH,}
   \tag{870.7}
   \]
   not the globally exact identity `P^2=dH` printed several times in G828. On the near-primitive/top divisor collar one has `d\asymp Q` up to the already-controlled lift/divisor factor, so `P^2=dH` is legitimate only as a power-scale shorthand there. The exact reduction (870.1) itself does not use `P^2=dH`. Since `d\le r\ll Q(\log N)^{O(1)}`, the sufficient variance theorem
   \[
   \boxed{V_d\ll P^2(\log N)^{O(1)}}
   \tag{870.8}
   \]
   still implies the critical per-cell bound
   \[
   |\mathcal T_d^{\circ}(C)|\ll P^2(\log N)^{O(1)}.
   \tag{870.9}
   \]
   Away from the literal near-primitive top, (870.8) is stronger than necessary rather than weaker.

With those repairs, G870 finds **no hidden power loss** in the Kuznetsov step. In particular, the feared small-Bessel exceptional spectrum is handled legally. If the additive index cell has `b\asymp A` and the material packet has `h\asymp H`, then

\[
X_A\asymp\frac{\sqrt{AH}}d.
\tag{870.10}
\]

Drappeau's primary Hankel estimate gives regular-spectrum size only `O(1+|\log X_A|)` and exceptional growth

\[
X_A^{-2|t|}
\asymp
\left(\frac dA\right)^{|t|}
\left(\frac dH\right)^{|t|}.
\tag{870.11}
\]

His individual-level exceptional large sieve permits exactly

\[
Y_A=d/A,
\qquad
Y_H=d/H,
\tag{870.12}
\]

at the endpoint `Y\le d/M` for coefficient length `M=A` or `M=H`. Thus the two Cauchy factors absorb (870.11) with regular-spectrum quality. No unproved Selberg/Ramanujan input is being inserted.

The `c=d` geometric isolation also passes. At the infinity cusp for `\Gamma_0(d)`, the geometric moduli are exactly

\[
\mathcal C(\infty,\infty)=d\mathbb N.
\tag{870.13}
\]

Partition `b` and, if needed, `h` into fixed-ratio cells such that the resulting Bessel-argument range has ratio strictly smaller than `2`. A smooth test function may then equal `1` on the whole `c=d` interval and have support disjoint from its halved copy; every `c=kd`, `k\ge2`, is therefore removed exactly. This does not require a modulus average.

The exact Ramanujan baseline is also salvageable globally after correcting the scale ledger. For a fixed divisor state `r=vd`, its centered/uniform split is

\[
B_d(a)=\frac{T_d}{\phi(d)}c_d(-a)+B_d^\circ(a),
\tag{870.14}
\]

and on the repaired unit support the uniform contribution is

\[
\mathcal T_d^{\rm base}(C)
=
\frac{\mu(d)T_d}{\phi(d)}
\sum_h a_h^{\rm phys}.
\tag{870.15}
\]

Thus, using `|T_d|\ll P^2(\log N)^{O(1)}`,

\[
|\mathcal T_d^{\rm base}|
\ll \frac{P^2H}{d}(\log N)^{O(1)}.
\tag{870.16}
\]

The G790 outer divisor coefficient is `1/\phi(v)`, `v=r/d`. Therefore the correct aggregate divisor ledger is

\[
\begin{aligned}
\sum_{d\mid r}\frac1{\phi(r/d)}|\mathcal T_d^{\rm base}|
&\ll
P^2H
\sum_{dv=r}\frac1{d\phi(v)}(\log N)^{O(1)}\\
&=
\frac{P^2H}{r}
\sum_{v\mid r}\frac v{\phi(v)}(\log N)^{O(1)}\\
&\ll
\frac{P^2H}{r}N^{o(1)}.
\end{aligned}
\tag{870.17}
\]

On the M2 scale `P^2=QH` and `r=Q^{1-o(1)}` this is

\[
\ll H^2N^{o(1)}.
\tag{870.18}
\]

After the inherited `H^{-1}` normalization and conductor/lift restoration, this is `QH N^{o(1)}`, power-small relative to the critical `Q^2` because `H/Q=Q^{2\beta-2}`. Thus G828's *final* baseline conclusion survives, although its displayed per-`d` substitution `P^2=dH` should not be used globally.

Accordingly the hostile classification is:

> **G870 certification.** The exact centered level-`d` transform and the inequality (870.1) are certified theorem interfaces for each legal tensor/descendant cell, provided the inherited unit masks are written explicitly. The centered semiprime variance `V_d` is indeed the remaining positive per-level arithmetic norm. What is *not* certified is any theorem proving diagonal-scale `V_d` for every physical fixed modulus, nor a global M2 deletion obtained by silently replacing `P^2=QH` with `P^2=dH` on every divisor shell.

The fixed-modulus variance remains

\[
\boxed{
V_d
=\frac1{\phi(d)}
\sum_{\chi\bmod d\atop\chi\ne\chi_0}
|P_1(\chi)P_2(\chi)|^2,
}
\tag{870.19}
\]

for factorized prime coefficients, with

\[
P_i(\chi)=\sum_{p\asymp P}b_i(p)\chi(p).
\tag{870.20}
\]

No theorem establishing the needed diagonal-scale bound for the full fixed-adversarial physical family is proved here. Thus M2 and binary Goldbach remain open.

\[
\boxed{\textbf{G828 CORE }V_d\textbf{ REDUCTION: CERTIFIED AFTER REPAIR. M2 OPEN. GOLDBACH OPEN.}}
\]

---

## 1. Dependency gate and chronology

Frozen/hash-valid input used positively:

- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`;
- `outputs/G828/RESULT.md`, SHA-256 `b0d6fe8a3d7028510e50b5d7b4147b1ea2d889d74777ba45e14bcc0328d6dba9` and read-only at the G870 gate;
- frozen G790/G794/G795 for the exact pre-Poisson reciprocal packet and restoration chronology;
- frozen G824 was explicitly rechecked at the G870 dependency gate and had valid SHA-256 `728d4ac9eed486b5eaafb108ea69fe9577a28405186248b08361e3f6df35e045`. It is used only as a scale/interface cross-check, notably `P^2=QH` and `r=de`;
- G830 had no `RESULT.sha256` at the G870 dependency gate and is **not used positively**.

No unfinished sibling theorem is imported.

---

## 2. Exact finite Kloosterman completion: PASS

For a unit `u mod d`, define

\[
S(m,n;d)=\sum_{x\bmod d}^{*}e_d(m\bar x+nx).
\tag{870.21}
\]

Then finite additive orthogonality gives

\[
\frac1d\sum_{a\bmod d}S(m,a;d)e_d(-au)
=e_d(m\bar u).
\tag{870.22}
\]

The proof is immediate after expanding the Kloosterman sum: the `a`-sum forces `x=u`. This is valid for arbitrary integer `d`, not only prime `d`.

For unit `C`, substitution `x=Cy` gives

\[
\boxed{S(Ch,a;d)=S(h,Ca;d).}
\tag{870.23}
\]

Hence for

\[
B_d(a)=\sum_{p_1,p_2}b_1(p_1)b_2(p_2)e_d(-ap_1p_2),
\tag{870.24}
\]

one gets exactly

\[
\boxed{
\mathcal T_d(C)
=\frac1d\sum_{b\bmod d}B_d(C^{-1}b)
\sum_h a_h^{\rm phys}S(h,b;d).
}
\tag{870.25}
\]

The fixed target is not averaged: it enters through the unit `C` and outer support, and multiplication by `C` merely permutes additive residue classes.

**Classification:** `proved_lemma / PASS`.

---

## 3. Fixed-target and unit-mask audit

The inherited G790/G795 reciprocal state is

\[
u=s p_1p_2\overline{Nh}\pmod r,
\qquad r=vd.
\tag{870.26}
\]

This formula is only present on the unit support. Equivalently, the original primitive-character coefficient vanishes unless

\[
(Nhsp_1p_2,r)=1.
\tag{870.27}
\]

Consequently

\[
(h,d)=1,
\quad (p_1p_2,d)=1,
\quad (Nsv,d)=1.
\tag{870.28}
\]

The last relation makes

\[
C\equiv N\overline{sv}\pmod d
\tag{870.29}
\]

a unit. The first relation is exactly what is required in the Ramanujan baseline. G828's prose says “inherited unit support” but its displayed `h` packet shows only `(h,s)=1`; G870 requires (870.6) to be explicit in every theorem-facing version.

The prime unit masks may be placed in `b_i`; the material masks may be placed in `a_h`. Frozen G794 records that the Route125 localizer class can be tensor-separated in `(q,h,p_1,p_2)` with only a fixed logarithmic budget, so on one legal tensor term these are legitimate one-variable coefficients. This does not require target averaging.

**Classification:** `REPAIR to displayed support; no analytic loss`.

---

## 4. Ramanujan baseline: exact after the unit repair

Let

\[
F_d(r)=\sum_{p_1p_2\equiv r\,(d)}b_1(p_1)b_2(p_2),
\qquad r\in(\mathbb Z/d\mathbb Z)^\times.
\tag{870.30}
\]

Set

\[
F_d^\circ(r)=F_d(r)-\frac{T_d}{\phi(d)}.
\tag{870.31}
\]

Then

\[
B_d(a)=\frac{T_d}{\phi(d)}c_d(-a)+B_d^\circ(a),
\qquad B_d^\circ(0)=0.
\tag{870.32}
\]

In the reciprocal variable, inversion permutes the unit group, hence

\[
\frac{T_d}{\phi(d)}\sum_{r}^{*}e_d(Ch\bar r)
=\frac{T_d}{\phi(d)}c_d(Ch).
\tag{870.33}
\]

For squarefree `d` and `(Ch,d)=1`,

\[
c_d(Ch)=\mu(d).
\tag{870.34}
\]

This proves (870.15). Without `(h,d)=1`, (870.34) is generally false; G870's checker records many explicit nonunit counterexamples. Thus the missing mask is logically essential even though it is already inherited physically.

The repaired aggregate divisor estimate is (870.17), not a blanket replacement `P^2=dH` for each divisor.

**Classification:** `PASS after mandatory support/scale repair`.

---

## 5. Centered Parseval and character variance: PASS

Extend `F_d^circ` by zero to all residue classes. Additive Parseval gives

\[
\boxed{
\sum_{a\bmod d}|B_d^\circ(a)|^2=dV_d.
}
\tag{870.35}
\]

Because `B_d^circ(0)=0`, the Kuznetsov step has no zero additive index.

For a factorized tensor term, multiplicative Plancherel on `(\mathbb Z/d\mathbb Z)^\times` yields

\[
\boxed{
V_d=\frac1{\phi(d)}
\sum_{\chi\ne\chi_0}|P_1(\chi)P_2(\chi)|^2.
}
\tag{870.36}
\]

This is an exact identity. It is not itself a bound.

**Classification:** `proved_lemma / PASS`.

---

## 6. Level-d infinity-cusp cell isolation: PASS

Primary source: Sary Drappeau, *Sums of Kloosterman sums in arithmetic progressions, and the error term in the dispersion method*, Proc. London Math. Soc. 114 (2017), 684–732, DOI `10.1112/plms.12022`; cached primary TeX SHA-256

`871f1f293d2a72d940e8660804ff000b2a64de87d0098ba2aafcb5eccf69b763`.

The source states for `\Gamma_0(q)` at the infinity cusp

\[
\mathcal C(\infty,\infty)=q\mathbb N
\tag{870.37}
\]

and the corresponding Kloosterman sum is the ordinary/twisted classical Kloosterman sum; at trivial multiplier it is the classical `S(m,n;c)`.

For one cell

\[
A<b\le \rho A,
\qquad H_0<h\le \rho H_0,
\qquad 1<\rho<2,
\tag{870.38}
\]

choose, for example, a fixed `\rho=3/2`. The physical `c=d` Bessel arguments lie in an interval whose endpoint ratio is at most `\rho<2`. The `c=2d` arguments lie in the half-scaled interval, whose upper endpoint is strictly below the physical lower endpoint. Hence there is a smooth compactly supported `\phi_A` equal to `1` on the physical interval and vanishing on every `c=kd`, `k\ge2` interval, with

\[
\|\phi_A^{(j)}\|_\infty\ll X_A^{-j}.
\tag{870.39}
\]

Thus the physical `c=d` cell is exactly one Kuznetsov geometric cell. The number of multiplicative cells is `O(\log d)`.

**Classification:** `primary-source interface + elementary cell geometry / PASS`.

---

## 7. Regular spectral large sieve: PASS

Drappeau's Proposition `grand-crible` bounds the holomorphic, Maaß, and Eisenstein quadratic forms for a coefficient sequence of length `M` by

\[
\ll_\varepsilon
\left(T^2+q_0^{1/2}\mu(\mathfrak a)M^{1+\varepsilon}\right)\|c\|_2^2.
\tag{870.40}
\]

For trivial multiplier `q_0=1` and the infinity cusp at level `d`, use the equivalent representative `1/d`; hence

\[
\mu(\infty)=1/d.
\tag{870.41}
\]

For `A<d` and `H<d`, the second term in (870.40) is harmless. Drappeau's regular Hankel bound for `X_A\ll1` is

\[
\ll (1+|\log X_A|)\min\{1,(1+|t|^3)^{-1}\}
\tag{870.42}
\]

up to absolute constants. Dyadic summation in spectral height is therefore convergent after the `T^2` large-sieve growth. One gets

\[
\text{regular }b\text{-packet}\ll L^{O(1)}\|B_{d,A}^\circ\|_2^2,
\qquad
\text{regular }h\text{-packet}\ll L^{O(1)}\|a_H^{\rm phys}\|_2^2.
\tag{870.43}
\]

No cardinality `H` is restored; only `\|a_H\|_2\ll H^{1/2}L^{O(1)}` appears.

**Classification:** `primary-source positive use / PASS`.

---

## 8. Exceptional spectrum: PASS

Drappeau's small-argument exceptional transform satisfies

\[
|\widetilde\phi(it)|+|\check\phi(it)|
\ll 1+X_A^{-2|t|}.
\tag{870.44}
\]

Because `X_A\asymp\sqrt{AH}/d`, the bad factor splits as in (870.11).

His individual-level exceptional large sieve is

\[
E_{d,\infty}(Y,(c_n))
\ll_\varepsilon
\bigl(1+(M Y/d)^{1/2}\bigr)
\bigl(1+(M/d)^{1/2+\varepsilon}\bigr)
\|c\|_2^2
\tag{870.45}
\]

for trivial multiplier, and the source explicitly notes regular-spectrum quality when `M<d` and `Y\le d/M`.

For the additive packet choose

\[
M=A,\qquad Y=d/A,
\tag{870.46}
\]

and for the material packet choose

\[
M=H,\qquad Y=d/H.
\tag{870.47}
\]

Both are legal at the endpoint. The square roots of the two weighted quadratic forms carry precisely the two factors in (870.11). Therefore exceptional Cauchy has no extra power loss.

**Classification:** `primary-source positive use / PASS`.

---

## 9. Derivation of the certified centered bound

For one `A` cell, Kuznetsov plus spectral Cauchy gives

\[
|\mathcal T_{d,A}^\circ(C)|
\ll L^{O(1)}\|B_{d,A}^\circ\|_2\|a_H^{\rm phys}\|_2.
\tag{870.48}
\]

Cauchy over the `O(\log d)` cells and the permutation invariance of `b\mapsto C^{-1}b` give

\[
|\mathcal T_d^\circ(C)|
\ll L^{O(1)}
\left(\sum_a|B_d^\circ(a)|^2\right)^{1/2}
\|a_H^{\rm phys}\|_2.
\tag{870.49}
\]

Use (870.35) and

\[
\|a_H^{\rm phys}\|_2\ll H^{1/2}L^{O(1)}
\tag{870.50}
\]

to obtain exactly (870.1).

This derivation uses no target average, no second use of a Möbius/root-number sign after positivity, and no unproved spectral conjecture.

**Classification:** `proved theorem interface / CERTIFIED`.

---

## 10. Correct physical scale and the true variance requirement

The global M2 geometry has

\[
P^2=QH.
\tag{870.51}
\]

For one divisor level `d\le QL^{O(1)}`, to force

\[
|\mathcal T_d^\circ|\ll P^2L^{O(1)},
\tag{870.52}
\]

(870.1) only requires

\[
V_d\ll \frac{P^4}{dH}L^{O(1)}
=P^2\frac Qd L^{O(1)}.
\tag{870.53}
\]

Thus G828's simpler target

\[
V_d\ll P^2L^{O(1)}
\tag{870.54}
\]

is uniformly sufficient because `d\le QL^{O(1)}`. It is essentially sharp on the near-primitive `d\asymp Q` collar and unnecessarily strong on smaller levels.

This is the correct formulation of the `V_d` reduction. The equality `P^2=dH` should not be propagated as an exact global identity.

**Classification:** `mandatory scale repair; core reduction preserved`.

---

## 11. What G870 does not certify

G870 does **not** prove any of the following:

- `V_d\ll P^2L^{-B}` or even `V_d\ll P^2L^{O(1)}` uniformly for every physical hard squarefree `d`;
- a signed cross-level theorem replacing that fixed-level variance;
- a global M2 deletion merely from the existence of the Kuznetsov coordinate;
- any averaging in the fixed Goldbach target `N`;
- binary Goldbach.

The positive spectral Cauchy has already converted the centered additive vector into the norm `V_d`. Any later cancellation from outer Möbius/root-number signs must come from a separate cross-level theorem applied **before** those signs are discarded. G828 does not claim otherwise in its final successor packet, and G870 confirms this chronology.

---

## 12. Finite diagnostics

`outputs/G870/CHECKER.py` independently checks:

1. finite Kloosterman inversion (870.22) for prime and composite squarefree levels;
2. scaling `S(Ch,a;d)=S(h,Ca;d)`;
3. `c_d(Ch)=\mu(d)` on unit `h` and explicit failure for many nonunit `h`;
4. centered additive Parseval and `B_d^circ(0)=0`;
5. fixed-ratio cell isolation geometry;
6. the repaired aggregate divisor identity in (870.17).

Recorded output:

```text
G870_CHECK=PASS
finite_identity_checks= 9859
unit_ramanujan_checks= 2784
nonunit_counterexamples_to_mu_baseline= 1184
diagnostic_only=True
```

These computations are diagnostic only; the spectral estimates are primary-source inputs.

---

## 13. Primary-source status

Primary theorem used positively:

Sary Drappeau, *Sums of Kloosterman sums in arithmetic progressions, and the error term in the dispersion method*, Proc. London Math. Soc. 114 (2017), 684–732, DOI `10.1112/plms.12022`, arXiv `1504.05549`.

G870 read the cached primary TeX directly. Relevant source locations are the infinity-cusp modulus description, Kuznetsov formula and Hankel estimates, regular spectral large sieve, and individual-level exceptional large sieve. The cached source hash is

`871f1f293d2a72d940e8660804ff000b2a64de87d0098ba2aafcb5eccf69b763`.

A current web status check on 2026-09-01 found the published PLMS article and the live arXiv record and found no correction or withdrawal affecting the statements used here.

No theorem from G830 is used. G824 is used only as a frozen scale cross-check after its hash became valid before the G870 dependency gate.

---

## 14. Claim ledger

| Claim | G870 verdict |
|---|---|
| G828 finite Kloosterman completion | **PASS** |
| scaling `S(Ch,a;d)=S(h,Ca;d)` | **PASS** |
| centered reduced-residue/Ramanujan split | **PASS** |
| printed `c_d(Ch)=mu(d)` with only displayed `(h,s)=1` | **REPAIR: must explicitly retain inherited `(h,r)=1`** |
| inherited physical support does imply `(h,d)=1` | **PASS / proved from unit support** |
| fixed target averaged or randomized in Kuznetsov | **NO** |
| `c=d` isolation at infinity cusp | **PASS** |
| regular small-`X` spectral ledger | **PASS** |
| exceptional small-`X` ledger with `Y=d/A,d/H` | **PASS** |
| hidden Selberg/Ramanujan power assumption | **NO** |
| centered Parseval `sum |B^circ|^2=dV_d` | **PASS** |
| factorized character-moment identity for `V_d` | **PASS** |
| core bound `|T_d^circ| << L^O sqrt(dHV_d)` | **CERTIFIED** |
| global exact scale `P^2=dH` | **FAIL as stated; repair to `P^2=QH`** |
| `V_d<<P^2 L^O` sufficient for critical per-level bound | **YES** |
| `V_d<<P^2 L^O` proved | **NO / OPEN** |
| Ramanujan baseline aggregate remains power-small after repaired shell ledger | **PASS** |
| complete M2 closure | **NO / OPEN** |
| binary Goldbach | **OPEN** |

---

## Parent-facing conclusion

G828 survives a genuinely hostile source/interface audit better than several earlier M2 candidates. Its decisive step is not an exponent heuristic: the `h` variable really can be made a level-`d` Kloosterman index, the single physical modulus `c=d` can be isolated exactly at the infinity cusp, and Drappeau's exceptional large sieve exactly absorbs the small-Bessel power after splitting it between the `b` and `h` packets. Therefore

\[
|\mathcal T_d^\circ(C)|\ll L^{O(1)}\sqrt{dHV_d}
\]

is a certified reduction.

Two repairs must be carried into parent synthesis. First, write the inherited `(h,r)=1` unit mask explicitly; otherwise the Ramanujan baseline formula is false. Second, never state `P^2=dH` as a global exact M2 identity: the physical identity is `P^2=QH`. The corrected variance requirement is `V_d\ll P^2(Q/d)L^{O(1)}`, with the simpler `V_d\ll P^2L^{O(1)}` a uniform sufficient target and essentially sharp on the near-primitive top collar.

Thus the live M2 problem has genuinely been reduced: the missing theorem is now a fixed-adversarial-modulus centered semiprime variance bound, or a signed cross-level substitute. G870 does not supply that theorem.

\[
\boxed{\textbf{REPAIR-PASS FOR G828. M2 REMAINS OPEN. BINARY GOLDBACH REMAINS OPEN.}}
\]
