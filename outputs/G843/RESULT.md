# G843 RESULT — M1 coherent-line scalarization theorem and character-only cross-modulus no-go

Date: 2026-09-01
Durable session: `s_37a6488cc755d46f2ada64d3`

## Verdict

**PROVED AN EXACT SIGNED COHERENT-LINE REDUCTION AND A SHARP NO-GO FOR FRESH-CHARACTER-ONLY CROSS-MODULUS CANCELLATION. NO FIXED `K^{-delta}` ESTIMATE FOR THE ACTUAL M1 COHERENT SCALAR COEFFICIENTS IS PROVED. M1 remains OPEN. Goldbach remains OPEN.**

G843 takes the high-product-conductor coherent line isolated in frozen G788 and, as requested, does **not** put that line into a positive fiberwise norm. Instead it projects the complete signed character fiber onto that line first and keeps the resulting scalar coefficient signed across the moving physical moduli.

The main conclusions are:

1. For every physical outer state `s`, let `H_s` be the fresh high-product-conductor character pairs and let `M_s` be their normalized mass. If `z_s` is the unit detector phase and
   \[
   u_s=\frac{1_{H_s}\overline{z_s}}{\sqrt{M_s}},
   \]
   then for **every** pre-`L^2` character-fiber coefficient vector `F_s`,
   \[
   \boxed{T_s(F_s)=\sqrt{M_s}\,c_s,\qquad c_s:=\langle F_s,u_s\rangle.}
   \]
   Thus the high detector evaluates only the one-dimensional coherent scalar `c_s`; the orthogonal character directions vanish exactly.
2. Therefore the complete signed high packet is exactly
   \[
   \boxed{\mathcal C_{\rm hi}=\sum_s \sqrt{M_s}\,c_s.}
   \]
   There is no residual cross-modulus character kernel on the coherent line. Any cancellation after this exact projection must occur in the **scalar sequence** `(c_s)`.
3. On the exact restored physical locus, every fresh detector character is `1`. If `a_s` denotes the complete physical signed coefficient, retaining the two Möbius factors, every still-live kappa/root-number factor, both centered semiprime coefficients, the common one-count selector, and all legal masks, then
   \[
   c_s=a_s\sqrt{M_s},\qquad
   \mathcal C_{\rm hi}=\sum_s a_sM_s.
   \]
   Define also the signed coherent scalar sum
   \[
   \mathcal C_{\rm coh}:=\sum_s c_s=\sum_s a_s\sqrt{M_s}
   \]
   and the original hard packet
   \[
   \mathcal C_{\rm hard}:=\sum_s a_s.
   \]
4. Frozen G737/G758 give
   \[
   1-M_s\ll K^{-\rho}N^{o(1)}
   \]
   for every fixed `rho>0`, while the coefficient-blind physical envelope is
   \[
   \sum_s|a_s|\ll ARK^2N^{o(1)}.
   \]
   Hence
   \[
   \boxed{
   |\mathcal C_{\rm hard}-\mathcal C_{\rm coh}|
   +|\mathcal C_{\rm hard}-\mathcal C_{\rm hi}|
   \ll ARK^{2-\rho}N^{o(1)}.
   }
   \]
   So the signed coherent-line problem is, up to the independently deleted low-conductor collar, **equivalent to the original hard M1 covariance**, not an easier character subproblem.
5. This yields a rigorous character-only no-go. If a proposed cross-modulus estimate uses only the fresh fiber geometry and is uniform for arbitrary coherent coefficients `c_s`, choose `F_s=d_su_s` with nonnegative `d_s`. Then
   \[
   T_s(F_s)=d_s\sqrt{M_s},
   \]
   so all states add with the same sign and the high packet has its full coherent scale. Therefore no theorem uniform in arbitrary physical coefficient slots can gain a fixed `K`-power **from the fresh characters alone** on this line. A successful theorem must use special arithmetic restrictions on the actual `c_s` generated jointly by Möbius, centered semiprimes and the one-count geometry before positivity.
6. The weakest sufficient M1 exponent is exact and has no positive numerical threshold. Frozen G560 proves that for **any fixed `delta>0`**
   \[
   \boxed{\mathcal M_R\ll ARK^{2-\delta}N^{o(1)}}
   \]
   implies the needed outer estimate with gain `K^{-delta/2}`. Combining this with the collar comparison above, a coherent-line theorem with any fixed `delta>0` yields effective exponent
   \[
   \boxed{\delta_{\rm eff}=\min(\delta,\rho)>0.}
   \]
   Thus the threshold is `delta=0+`: every fixed positive power is enough; `delta=0` is not.
7. Current primary interfaces checked here do not provide the missing theorem. Blomer--Pascadi's 2026 bilinear Kloosterman theorem has one fixed modulus and two arbitrary coefficient arrays. Wright's 2026 partially-fixed-modulus theorem averages moduli only after an outer absolute value and delivers logarithmic distribution under a Siegel--Walfisz hypothesis. Neither estimates the signed moving-modulus scalar `sum_s c_s` while retaining the four physical arithmetic structures.

The sharp successor theorem is therefore not “a better Burgess bound in each fiber” and not “a larger character large sieve.” It is a **restricted-coefficient signed cross-modulus covariance theorem** for the actual coherent scalar coefficients:
\[
\boxed{
\left|\sum_{s\in\mathscr S_{\rm M1}} c_s\right|
\ll ARK^{2-\delta}N^{o(1)}
\quad\text{for some fixed }\delta>0,
}
\]
for fixed adversarial even `N`, before any positive norm that erases the Möbius/centered-semiprime structure.

G843 does not prove this final estimate.

\[
\boxed{\textbf{M1 remains OPEN. Goldbach remains OPEN.}}
\]

---

## 1. Certified starting packet and provenance

G843 uses only frozen/hash-valid M1 ancestry for positive mathematical input:

- G560 RESULT: SHA-256 `0328c4ce3030c1b6d6717d94553ca39a7745d7c96142e6fef66da15bb93194e9`, filesystem read-only;
- G719 RESULT: SHA-256 `e1c154fffc1db0e092a47ade0c7decbc313bbe8db1cf61c8d2cf3b47518d8d6d`, read-only;
- G737 RESULT: SHA-256 `9a7fa05cca7ea971cafcff53fc16ec3649e30641cc56d4b29b031c582694777c`, read-only;
- G758 RESULT: SHA-256 `5303d81753b34268f73a388bad559a7061607f28646d075448e4242239e27c27`, read-only;
- G788 RESULT: SHA-256 `618be1e499555859c1fa008c9742a888d9d47da533f8ed868ea31b6b23088da3`, read-only.

Current protocol SHA-256 is

`67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.

The current `tasks/G843.md` file SHA-256 is

`07b3b877f15cc5089dfa1b8e5ff0e6e14d8b469d6870162936aca53c086f1dca`.

The batch manifest separately records the logical prompt SHA-256 `f6a733e672a9635089cc63afa0135f6714720a5671113591def8a969a77273a4`; G843 makes no inference from the distinction between that manifest prompt hash and the current task-file hash.

On a compact fixed-power strict-M1 cell,

\[
Q=N^{1/2},\qquad K=N^{\kappa+o(1)},\qquad
A=Q/K,
\]
with fixed `kappa>0` in the strict M1 range, and on the fixed-power-critical top collar

\[
R=QK^{-o(1)}.
\]

The maintained coefficient-blind/trivial centered scale is

\[
\boxed{E_{\rm triv}=ARK^2N^{o(1)}.}
\tag{1.1}
\]

The physical state retains the hostile-certified large-separation/low-gcd/unit/excess masks, the common one-count quotient, both true centered semiprime coefficients and the physical exterior Möbius signs. G843 does not target-average `N`.

---

## 2. Fresh detector fiber and the G788 coherent direction

Fix one legal physical outer state `s`. It contains all non-fresh-character variables, including the physical moduli `q_1,q_2`. Put

\[
g_s=(q_1,q_2),\qquad L_s=[q_1,q_2].
\]

Let

\[
X_s=\{(\chi_1,\chi_2):\chi_i\pmod{q_i}\}
\]

with normalized counting measure

\[
\mu_s=\frac1{\varphi(q_1)\varphi(q_2)}.
\]

Fix `rho>0`. Let `H_s` be the character pairs for which the product character has true conductor

\[
\operatorname{cond}(\chi_1\chi_2)>L_sK^{-\rho}.
\]

Write

\[
M_s:=\mu_s(H_s).
\tag{2.1}
\]

Frozen G737/G758 prove, uniformly on the intended compact fixed-power strict-M1 cells,

\[
\boxed{1-M_s\ll K^{-\rho}N^{o(1)}.}
\tag{2.2}
\]

Let `z_s(chi_1,chi_2)` denote the unit-modulus detector phase present at the chosen pre-`L^2` chronology. G788 allows arbitrary unit phases here; on the final physical support it will be `1`.

Equip the fiber with

\[
\langle F,G\rangle_s
:=\mathbb E_{\mu_s}F\overline G.
\]

The high evaluation functional is

\[
T_s(F)
:=\mathbb E_{\mu_s}\left[1_{H_s}Fz_s\right].
\tag{2.3}
\]

Define

\[
\boxed{
u_s:=\frac{1_{H_s}\overline{z_s}}{\sqrt{M_s}}.}
\tag{2.4}
\]

For sufficiently large `N`, (2.2) gives `M_s>0`, and

\[
\|u_s\|_s=1.
\]

This is exactly the coherent direction isolated in G788.

---

## 3. Exact signed coherent-line scalarization theorem

### Theorem 3.1

For every fiber vector `F_s`, before any Cauchy--Schwarz or positive norm in the fresh character variables,

\[
\boxed{
T_s(F_s)=\sqrt{M_s}\,\langle F_s,u_s\rangle_s.
}
\tag{3.1}
\]

Equivalently, if

\[
c_s:=\langle F_s,u_s\rangle_s,
\tag{3.2}
\]

then the complete high-character contribution of the state is exactly `sqrt(M_s)c_s`.

### Proof

By (2.4),

\[
\overline{u_s}=\frac{1_{H_s}z_s}{\sqrt{M_s}}.
\]

Therefore

\[
\begin{aligned}
\sqrt{M_s}\langle F_s,u_s\rangle_s
&=\sqrt{M_s}\,
\mathbb E_{\mu_s}
\left[F_s\frac{1_{H_s}z_s}{\sqrt{M_s}}\right]\\
&=\mathbb E_{\mu_s}[1_{H_s}F_sz_s]\\
&=T_s(F_s).
\end{aligned}
\]

No estimate is used.
`proved_lemma / exact`.

### Consequence 3.2: the orthogonal fiber is invisible

Write

\[
F_s=c_su_s+F_s^\perp,
\qquad \langle F_s^\perp,u_s\rangle_s=0.
\]

Then

\[
T_s(F_s^\perp)=0.
\tag{3.3}
\]

Thus the high detector does not merely have a large coherent component: **its complete action is the coherent scalar coefficient**. Character modes orthogonal to `u_s` cannot help or hurt the final high-projector evaluation.

This is the exact reason that the coherent line, rather than the ambient fiber norm, is the correct G843 object.

---

## 4. Global signed line before fiberwise positivity

Let $\mathscr S$ be the complete legal outer M1 state family after the positive support partitions already certified upstream, but before taking any new positive norm in the fresh character fibers. Absorb every still-live physical coefficient into `F_s`, including schematically

\[
\mu(q_1)\mu(q_2),\quad
\kappa_s,\quad
\varepsilon_s,\quad
\beta_K^\circ(b_1)\overline{\beta_K^\circ(b_2)},
\tag{4.1}
\]

where `kappa_s, epsilon_s` stand for whatever kappa/root-number factors remain live at this chronology, together with smooth weights, local masks and the exact common one-count selector.

G843 does **not** assume these signs are independent and does not book any cancellation from them yet.

Summing (3.1) over the physical states gives the exact global identity

\[
\boxed{
\mathcal C_{\rm hi}
=\sum_{s\in\mathscr S}\sqrt{M_s}\,c_s.
}
\tag{4.2}
\]

This is the desired “use the coherent line as the object to cancel” formulation. It is still signed across `s`; no `sum_s |c_s|`, `sum_s|c_s|^2` or fiberwise `L^2` has been introduced.

### What disappeared?

The fresh character phase itself disappeared from (4.2). It is already built into `u_s`, and the exact Riesz projection extracts the scalar `c_s`. Hence a cross-modulus theorem at this point must estimate the arithmetic sequence `c_s`; there is no independent oscillatory character kernel left to which one can apply a black-box reciprocity theorem while treating `c_s` as arbitrary coefficients.

This does not say that reciprocity can never be part of a proof. It says that a successful reciprocity transform must exploit the **special arithmetic construction of `c_s` itself**, before those arithmetic structures are replaced by arbitrary Hilbert coefficients.

---

## 5. Physical on-shell specialization and exact equivalence to hard M1

On the exact physical support the two fresh detector arguments satisfy

\[
a_0b_i\overline{N_0}\equiv1\pmod{q_i}.
\tag{5.1}
\]

Therefore every fresh detector character evaluates to `1`, so

\[
z_s\equiv1.
\tag{5.2}
\]

The fresh characters are auxiliary detector variables only. Let `a_s` denote the complete signed physical coefficient after restoring the exact physical congruence/common-quotient condition but before any new positive norm. Then the fiber vector is character-independent:

\[
F_s(\chi_1,\chi_2)=a_s.
\tag{5.3}
\]

By (2.4), (3.2),

\[
\boxed{c_s=a_s\sqrt{M_s}.}
\tag{5.4}
\]

Consequently

\[
\boxed{
\mathcal C_{\rm hi}
=\sum_sa_sM_s.
}
\tag{5.5}
\]

This recovers the frozen G737 high-projector identity but now factors it through the actual G788 coherent scalar coefficient.

Define

\[
\mathcal C_{\rm coh}:=\sum_sc_s
=\sum_sa_s\sqrt{M_s},
\tag{5.6}
\]

and

\[
\mathcal C_{\rm hard}:=\sum_sa_s.
\tag{5.7}
\]

The coefficient-blind physical envelope is

\[
\boxed{\sum_s|a_s|\ll ARK^2N^{o(1)}.}
\tag{5.8}
\]

Put `m_s=1-M_s`. Since

\[
1-\sqrt{M_s}
=\frac{m_s}{1+\sqrt{M_s}}
\le m_s,
\tag{5.9}
\]

(2.2) and (5.8) imply

\[
\begin{aligned}
|\mathcal C_{\rm hard}-\mathcal C_{\rm coh}|
&\le\sum_s|a_s|(1-\sqrt{M_s})\\
&\ll ARK^{2-\rho}N^{o(1)}.
\end{aligned}
\tag{5.10}
\]

Likewise,

\[
\boxed{
|\mathcal C_{\rm hard}-\mathcal C_{\rm hi}|
\ll ARK^{2-\rho}N^{o(1)}.
}
\tag{5.11}
\]

Finally `sqrt(M)-M=sqrt(M)(1-sqrt(M))<=m`, hence

\[
\boxed{
|\mathcal C_{\rm coh}-\mathcal C_{\rm hi}|
\ll ARK^{2-\rho}N^{o(1)}.
}
\tag{5.12}
\]

### Theorem 5.1 — coherent-line/hard-packet equivalence

For every fixed `rho>0`, on a compact fixed-power strict-M1 cell,

\[
\boxed{
\mathcal C_{\rm hard}
=\mathcal C_{\rm coh}
+O(ARK^{2-\rho}N^{o(1)})
=\mathcal C_{\rm hi}
+O(ARK^{2-\rho}N^{o(1)}).
}
\tag{5.13}
\]

So proving a fixed `K`-power bound for the signed coherent line is equivalent, up to the already cheap collar, to proving a fixed `K`-power bound for the original hard M1 packet.

`proved_lemma / exact reduction plus frozen collar bound`.

---

## 6. Character-only cross-modulus no-go theorem

The task asks whether the moving character fibers can themselves be coupled across moduli to create a gain before fiberwise `L^2`. The coherent line gives a sharp answer for every theorem that treats the physical coefficient slots as arbitrary.

### Theorem 6.1 — arbitrary-coefficient saturation

Fix any finite legal state family $S_0\subset\mathscr S$. For arbitrary nonnegative numbers `d_s`, define

\[
F_s:=d_su_s.
\tag{6.1}
\]

Then

\[
c_s=d_s
\]

and by (3.1)

\[
\boxed{
\sum_{s\in S_0}T_s(F_s)
=\sum_{s\in S_0}d_s\sqrt{M_s}.
}
\tag{6.2}
\]

By (2.2), for sufficiently large `N`, `sqrt(M_s)=1-o(1)` uniformly. Hence the right side has the full coherent `l^1` scale.

### Consequence

There cannot exist a uniform theorem of the form

\[
\left|\sum_sT_s(F_s)\right|
\le K^{-\delta}\times
\text{natural coefficient envelope}
\tag{6.3}
\]

for any fixed `delta>0` if its hypotheses permit arbitrary independent coherent coefficients and its only cancellation mechanism is the fresh character/fiber geometry. The coherent sections (6.1) are explicit saturating vectors.

This is **not** a no-go for the actual M1 coefficient sequence. The actual coefficients are highly special. Rather, it proves the necessary design principle:

> A G843-successor theorem must impose and exploit the joint arithmetic restrictions that create the actual `c_s`; it cannot first replace the Möbius, root-number/kappa and centered-semiprime slots by arbitrary coefficients and then hope that cross-modulus fresh-character orthogonality supplies the missing power.

`proved structural no-go for the arbitrary-coefficient architecture class`.

---

## 7. One-count and sign chronology ledger

The exact reduction above respects the protocol's non-reuse rule.

1. The physical equations/common quotient are kept at the stage where the fresh detector is introduced. A multiplicative character detector sees only divisibility; it does not replace the common quotient condition.
2. The low/high fresh product-conductor split is a normalized character-mode partition. Its low collar is bounded coefficient-blindly and does not spend the physical Möbius or centered-semiprime signs.
3. On the high fiber, G843 takes the exact coherent projection (3.2) **before** any new fiberwise positive norm.
4. The scalar `c_s` therefore still contains every physical sign and centered coefficient that was live before the projection. No sign has been turned into an absolute value merely to define `c_s`.
5. Any future cancellation theorem must act on the signed aggregate (4.2) or (5.6). Only after a fixed-power gain has been extracted may a positive norm erase those structures.
6. G843 never multiplies the fresh low-collar saving by an inherited primitive-character/gcd saving unless separately justified. They remain component reductions, not independent random factors.

In particular, the formula

\[
\mathcal C_{\rm coh}=\sum_s a_s\sqrt{M_s}
\]

is not a second use of the signs in `a_s`; it is simply the exact signed object that still has to be estimated.

---

## 8. Weakest `K`-power sufficient for M1

Frozen G560 gives the critical mean-square ledger. The trivial full moment is

\[
\mathcal M_R\ll ARK^2N^{o(1)}.
\tag{8.1}
\]

One outer Cauchy yields

\[
|\mathfrak D_R^{(1)}|
\ll H(AR)^{1/2}\mathcal M_R^{1/2}N^{o(1)}.
\tag{8.2}
\]

Therefore, for every **fixed** `delta>0`,

\[
\mathcal M_R\ll ARK^{2-\delta}N^{o(1)}
\tag{8.3}
\]

implies

\[
|\mathfrak D_R^{(1)}|
\ll HQRK^{-\delta/2}N^{o(1)}.
\tag{8.4}
\]

Thus random-scale or square-root cancellation is unnecessary. The weakest sufficient power statement is simply:

\[
\boxed{\text{some fixed }\delta>0.}
\tag{8.5}
\]

There is no smallest positive numerical exponent; the infimum is zero. A theorem with `delta=10^{-6}` is, at the exponent-bookkeeping level, just as structurally sufficient as one with `delta=1/2`.

Combining (5.13) with a coherent theorem

\[
|\mathcal C_{\rm coh}|
\ll ARK^{2-\delta}N^{o(1)}
\tag{8.6}
\]

gives

\[
\boxed{
|\mathcal C_{\rm hard}|
\ll ARK^{2-\min(\delta,\rho)}N^{o(1)}.
}
\tag{8.7}
\]

Since `rho>0` is a freely chosen fixed collar exponent, it may be chosen larger than the desired small `delta` if one wants the collar not to be the bottleneck.

### Scope

This is a fixed-`K`-power statement modulo `N^{o(1)}`. Interpreting it as a genuine fixed `N`-power deletion uses the intended compact fixed-power strict-M1 condition

\[
K=N^{\kappa+o(1)},\qquad \kappa\ge\kappa_0>0.
\]

As hostile G758 emphasizes, the same wording must not be exported unchanged to a subpower-`K` collar, where an `N^{o(1)}` factor can swallow a fixed power of `K`.

---

## 9. Exceptional and resonant modes

G843 creates no new resonant family.

### 9.1 Fresh low product-conductor collar

The product-principal fresh detector mode and every fixed-power low product-conductor collar are already contained in

\[
1-M_s\ll K^{-\rho}N^{o(1)}.
\]

Their complete coefficient-blind contribution is

\[
\ll ARK^{2-\rho}N^{o(1)}.
\]

They do not obstruct the coherent theorem.

### 9.2 High product-conductor line

This is the hard sector. Its mass is `1-o(1)` and its coherent direction evaluates with norm `sqrt(M_s)=1-o(1)`. The high condition does not itself make the physical packet sparse.

### 9.3 Inherited primitive-character resonance

Frozen G719/G737/G758 separately show that an inherited low product-conductor deficit forces high shared conductor and is Route277-deletable on compact fixed-power cells. That inherited partition is distinct from the fresh detector characters. G843 does not multiply the two savings and does not reopen a sign already spent by an upstream positive conductor partition.

### 9.4 Fixed-order character ideas

Restricting to a thin character subfamily may remove a negligible component, but Theorem 6.1 concerns the generic high coherent line and is unaffected: the surviving high line has mass `1-o(1)` and still admits arbitrary scalar saturation unless the physical arithmetic coefficients are used.

---

## 10. Primary-source interface audit

No external theorem is used **positively** to prove any G843 lemma. The following current primary sources were checked only as candidate interfaces.

### 10.1 Blomer--Pascadi, 2026

Valentin Blomer and Alexandru Pascadi, *Bilinear forms with Kloosterman sums via quadratic characters*, arXiv:2607.24311.

Cached primary `main.tex` SHA-256:

`77e8455fe4cc18f7d58aa0da9950023f093a8a300ef5538da92682473e840400`.

Its balanced theorem fixes one modulus `c` and bounds

\[
\sum_{m,n}\alpha_m\beta_nS(am,n;c)
\]

for two arbitrary coefficient arrays. In the square-root range it saves `c^{-1/32+o(1)}` over the critical trivial bound.

This is a powerful fixed-modulus theorem, but it does not attach to the G843 coherent line:

- the physical modulus varies with the affine state;
- freezing the physical modulus returns the G719/G758 divisor-sparse `a_0` occupancy rather than an `A`-long family;
- the G843 target is a signed aggregate across those moving moduli with four indispensable physical arithmetic structures;
- replacing the remaining structures by arbitrary two-array Hilbert coefficients before the cross-modulus gain is exactly the architecture excluded by Theorem 6.1.

The source itself is not claimed to be false or insufficient in other reorganizations. It is simply not the required theorem interface.

### 10.2 Wright, 2026

Thomas Wright, *Trilinear Kloosterman fractions I: partially fixed moduli and unbalanced convolutions*, arXiv:2604.25177.

Cached primary TeX SHA-256:

`c6a06c2815985f94bb9eafdac9cd02242aced193cf3dd6fa7073bd679db28d7f`.

The distribution theorem has the structural form

\[
\sum_{q\sim Q}|E(\alpha,\beta,M,N,q,a)|
\ll X(\log X)^{-A}
\]

in its admissible ranges, under a Siegel--Walfisz condition on one sequence. The improved trilinear Kloosterman-fraction estimate is reached inside a dispersion/Cauchy architecture.

For G843 this misses in two independent ways:

1. the absolute value is already outside each modulus, so the signed cross-modulus coherent coefficients cannot cancel;
2. the delivered distribution strength is arbitrary logarithmic saving, not the fixed `K^{-delta}` required on a fixed-power M1 cell.

Therefore it is a useful comparison/no-match, not a positive G843 input.

### 10.3 Literature conclusion

The current source check found no theorem whose literal hypotheses simultaneously provide:

- moving physical moduli linked by the affine M1 geometry;
- the coherent all-order high-character section rather than a fixed-order thin family;
- both physical Möbius slots and both centered-semiprime slots before positivity;
- the exact one-count/common-quotient chronology;
- a fixed `K^{-delta}` gain for fixed adversarial `N`.

No claim of impossibility beyond the architecture proved in Theorem 6.1 is made.

---

## 11. Sharp successor theorem after G843

The exact target can now be stated without reference to an ambient character norm.

### G843-Coherent theorem target

Fix a compact strict-M1 cell, fixed adversarial even `N`, and a fixed fresh collar exponent `rho>0`. For each complete legal outer state `s`, form the full pre-positive-norm character vector `F_s` retaining

- the physical `mu(q_1)mu(q_2)` signs;
- every still-live kappa/root-number sign;
- both true centered semiprime coefficients;
- the exact common one-count/common-quotient selector;
- all hostile-certified unit/gcd/separation/excess masks.

Let

\[
c_s=\langle F_s,u_s\rangle_s
\]

be its exact G788 coherent coefficient.

Prove for some fixed `delta>0`

\[
\boxed{
\left|\sum_{s\in\mathscr S_{\rm M1}}c_s\right|
\ll ARK^{2-\delta}N^{o(1)}.
}
\tag{11.1}
\]

Equivalently, one may target the exact evaluated line

\[
\boxed{
\left|\sum_s\sqrt{M_s}\,c_s\right|
\ll ARK^{2-\delta}N^{o(1)},
}
\tag{11.2}
\]

because (5.10)--(5.12) transfer between the two at cost `K^{-rho}`.

The theorem must be proved **before** replacing the arithmetic construction of `(c_s)` by arbitrary coefficients. A relative trace, reciprocity formula, dispersion identity, or higher-order character transform would be acceptable only if its gain comes from that restricted coefficient subspace and survives complete physical restoration.

By Section 8, any fixed `delta>0` is enough.

**Status:** `open successor theorem`.

---

## 12. Claim table

| Claim | G843 status |
|---|---|
| high-fiber evaluation equals `sqrt(M_s)` times coherent coefficient | **PROVED / exact** |
| high evaluator annihilates orthogonal character directions | **PROVED / exact** |
| complete signed high packet is `sum_s sqrt(M_s)c_s` before fiberwise positivity | **PROVED / exact** |
| on physical support `c_s=a_s sqrt(M_s)` | **PROVED / exact from detector flatness** |
| coherent scalar sum differs from hard M1 by `<<ARK^{2-rho}N^{o(1)}` | **PROVED using frozen collar bound** |
| high packet differs from hard M1 by same collar scale | **PASS / frozen G737/G758, rederived** |
| arbitrary coherent coefficients can saturate the cross-modulus sum | **PROVED / exact** |
| fresh-character-only arbitrary-coefficient theorem gives fixed `K` power | **REFUTED for this architecture** |
| actual Möbius/centered-semiprime coherent coefficients have fixed-power cancellation | **OPEN** |
| Blomer--Pascadi 2607.24311 directly attaches | **NO / fixed-modulus interface** |
| Wright 2604.25177 directly attaches | **NO / outer absolute value + logarithmic strength** |
| weakest sufficient exponent | **any fixed `delta>0`; infimum `0`** |
| effective exponent after low collar | **`min(delta,rho)>0`** |
| target averaging used | **NO** |
| physical signs reused after positivity | **NO** |
| M1 closed | **NO / OPEN** |
| Goldbach proved | **NO / OPEN** |

---

## 13. Bottom line

G788's coherent high-projector line cannot be converted into a fresh-character saving merely by refusing to take fiberwise `L^2`: after the exact signed projection, the character fiber collapses to one scalar coefficient per physical state. The high-projector coherent scalar sum is, within a `K^{-rho}` collar error, the original hard M1 signed covariance itself.

That is useful because it identifies the real theorem with no remaining ambiguity. The next breakthrough must be a signed cross-modulus theorem for the **restricted arithmetic coherent coefficients**, not a stronger modewise Burgess estimate or a positive large sieve for arbitrary character-fiber vectors.

The required strength is extremely modest at the exponent level: **any fixed `K^{-delta}`, however small, is enough** on compact fixed-power strict-M1 cells.

No such estimate is proved in G843.

\[
\boxed{\textbf{M1 remains OPEN. Goldbach remains OPEN.}}
\]
