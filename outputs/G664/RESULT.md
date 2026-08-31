# G664 RESULT — M2 Möbius-modulus weighted refinement beyond Bettin–Chandee

Date: 2026-08-31  
Durable child: `goldbach-g664-260831`  
Logical session: `s_43943dc38b011923485ed349`

## Verdict

**SHARPENED NEGATIVE / THEOREM-TARGET RESULT. NO NEW POSITIVE M2 ATTACHMENT.**

G664 attacked the Route299 residual exponent directly, preserving the grouped semiprime

\[
x=mp_1p_2,
\]

the physical modulus coefficient \(\mu(d)\), the complete denominator \(d\), and the fixed adversarial target numerator \(N_0\). The baseline Bettin–Chandee attachment remains valid, but none of the audited ways of exploiting the special Möbius coefficient supplies the additional fixed-power saving required on the whole M2 strip

\[
\frac47<\beta<\frac7{12}.
\]

The exact additional exponent required beyond the Route299 Bettin–Chandee gain is

\[
\boxed{\Delta_{\rm req}(\beta)=\frac{8\beta}{5}-\frac{17}{20}}.
\]

It increases monotonically from

\[
\Delta_{\rm req}(4/7)=\frac9{140}
\]

to

\[
\Delta_{\rm req}(7/12)=\frac1{12}.
\]

Thus a hypothetical *constant* extra saving \(Q^{-\delta}\) with \(\delta=1/12\) would beat the deficit at every fixed \(\beta<7/12\), but its margin tends to zero as \(\beta\to7/12^-\). A theorem giving a uniform fixed-power margin on the entire open strip would need either

\[
\delta>\frac1{12}
\]

or, more naturally, a \(\beta\)-dependent saving

\[
\delta(\beta)\ge \Delta_{\rm req}(\beta)+\eta
\]

for some fixed \(\eta>0\).

The strongest exact new conclusions of G664 are:

1. **Norm-level use of \(\mu(d)\) is power-sharp and cannot improve Route299.** For a nontrivial smooth dyadic modulus tensor, \(\|\mu(d)b_d\|_2=Q^{1/2+o(1)}\). Hence any theorem which sees the modulus sequence only through its \(\ell^2\)-norm necessarily loses the Möbius sign and cannot produce an additional power of \(Q\).
2. **Exact Möbius/Vaughan-type opening does not fit a current weighted Bettin–Chandee/Wright theorem.** The identity
   \[
   \mu(d)\log d=-(\mu*\Lambda)(d)
   \]
   transforms the modulus sum into a genuine four-variable denominator packet \(d=uv\), but the current Wright fixed-factor theorem averages no factor family. The known factor-restoration ledger is non-improving; even granting an optimistic external square-root restoration only returns to the unsplit Bettin–Chandee scale rather than beating it by \(Q^{\Delta_{\rm req}}\).
3. **Additive reciprocity exposes the correct missing theorem.** The core becomes a Möbius-twisted incomplete reciprocal trace modulo the semiprime \(x\):
   \[
   \sum_{d\asymp Q}\mu(d)b_d\,e_x(-N_0h\bar d),
   \qquad x\asymp P^2=QH.
   \]
   In modulus-\(x\) units, a direct pointwise theorem would need an extra saving exponent
   \[
   \boxed{\eta_{x,\rm req}(\beta)
   =\frac{\Delta_{\rm req}(\beta)}{2\beta}
   =\frac45-\frac{17}{40\beta}},
   \]
   ranging from \(9/160\) to \(1/14\).
4. **Complete-then-Cauchy is an exact no-go architecture.** Fourier completion of the \(d\)-interval followed only by Parseval/Cauchy gives \((Qx)^{1/2}=QH^{1/2}\), worse than the original trivial \(Q\) modulus sum by \(H^{1/2}\). Thus completion alone cannot manufacture the missing Möbius saving.
5. **The audited recent Möbius/Kloosterman inputs do not attach.** Banks–Shparlinski's 2025/2026 Möbius multiple-sum theorem explicitly remains ternary/additive in nature and does not represent the fixed-target reciprocal packet; Shao–Shparlinski–Wijaya treats complete Kloosterman traces for a prime modulus and its squarefree weight is \(|\mu(n)|\), not the physical Möbius sign. Wright II is a subdyadic/Siegel–Walfisz convolution result rather than a signed Möbius-modulus reciprocal theorem. The Dong–Robles–Zeindler advertised post-Bettin–Chandee improvement is unavailable: the current arXiv record states that a missing \(L^2\) factor destroys the claimed improved bound.

Therefore the current M2 bottleneck is not “find a slightly sharper \(\ell^2\) estimate.” It is a genuinely new theorem interface which must exploit \(\mu(d)\) **before positivity/Cauchy erases it**, while retaining the full denominator and the fixed target numerator.

M2 remains **OPEN**. Goldbach remains **OPEN**.

---

## 1. Exact Route299 packet and scale

On the hostile-certified primitive/small-proper M2 packet, after legal smooth tensor separation, the fixed-small-quotient contribution has the shape

\[
\mathcal C_m
 =\frac{\mu(m)}{\phi(m)}
 \sum_{d\asymp Q/m}\mu(d)
 \sum_{h\asymp H}
 \sum_{p_1\asymp P}\sum_{p_2\asymp P}
   A_{m,d,h,p_1,p_2}
   e_d\!\left(N_0h\,\overline{m p_1p_2}\right),
\]

with the inherited squarefree/unit/gcd restrictions and descendant signs retained. The small quotient \(m\) is subpower/polylogarithmic for fixed-power bookkeeping.

Write

\[
P=Q^\beta,
\qquad
H=Q^{2\beta-1},
\qquad
P^2=QH,
\]

with fixed adversarial even target \(N_0\asymp Q^2\). Group

\[
x=mp_1p_2\asymp P^2.
\]

The fixed-power trivial size is

\[
QHP^2=Q^2H^2=Q^{4\beta}.
\]

The maintained M2 target is smaller by a full factor \(H\):

\[
Q^2H=Q^{2\beta+1}.
\]

All claims below keep this fixed-target normalization. No target average is introduced.

---

## 2. Baseline Bettin–Chandee gain and the exact missing exponent

For one separated tensor, Route299 maps literally to the Bettin–Chandee trilinear fraction with

\[
A=H,
\qquad
M\asymp mP^2,
\qquad
N\asymp Q/m,
\qquad
\vartheta=N_0.
\]

The physical modulus sequence is

\[
\beta_d=\mu(d)b_d,
\]

and is kept inside the trilinear theorem before any absolute value. The stronger asymmetric proof-level Bettin–Chandee bound gives, on the M2 strip, dominant total exponent

\[
E_3=\frac{18\beta}{5}+\frac3{20}.
\]

Hence the saving relative to the trivial exponent \(4\beta\) is

\[
\boxed{g_{BC}(\beta)=\frac{2\beta}{5}-\frac3{20}}.
\]

The full target requires saving

\[
2\beta-1.
\]

Therefore the *additional* saving required beyond Bettin–Chandee is exactly

\[
\boxed{
\Delta_{\rm req}(\beta)
=(2\beta-1)-g_{BC}(\beta)
=\frac{8\beta}{5}-\frac{17}{20}.
}
\]

Since \(d\Delta_{\rm req}/d\beta=8/5>0\), the maximum occurs at the upper endpoint. Exact endpoint arithmetic is

\[
\Delta_{\rm req}(4/7)=\frac9{140},
\qquad
\Delta_{\rm req}(7/12)=\frac1{12}.
\]

This is the numerical theorem target for every refinement tested below.

**Classification:** Bettin–Chandee bound = literature input; scale substitution and deficit = proved algebra.

---

## 3. Why the special Möbius coefficient gives no gain at the norm level

Suppose \(b\) is one of the nonzero smooth dyadic tensors in the legal separation, supported on a fixed compact subinterval of \((0,\infty)\). Then the squarefree density gives, at fixed-power level,

\[
\sum_d \mu(d)^2\left|b\!\left(\frac dQ\right)\right|^2
=Q^{1+o(1)}.
\]

In particular,

\[
\boxed{\|\mu(d)b_d\|_2=Q^{1/2+o(1)}}.
\]

Thus Route299's generic estimate

\[
\|\beta\|_2\ll Q^{1/2}L^C
\]

is already power-sharp for the actual physical Möbius sequence. Replacing an arbitrary \(\ell^2\) coefficient by \(\mu(d)\) without altering the proof *before* Cauchy/positivity cannot produce any \(Q^{-\delta}\).

This observation sharply localizes what a “Möbius-weighted Bettin–Chandee refinement” must mean: it must use arithmetic cancellation of \(\mu(d)\) before the step at which only \(|\beta_d|^2\) remains.

**Classification:** proved structural no-go for norm-only refinements.

---

## 4. Exact Möbius decomposition in the modulus variable

For \(d>1\), the Dirichlet-convolution identity

\[
\boxed{\mu(d)\log d=-(\mu*\Lambda)(d)}
\]

is exact. On \(d\asymp Q\), the factor \(1/\log d\) is a smooth logarithmic weight and does not affect fixed powers. Therefore opening the physical sign gives

\[
\sum_{uv\asymp Q}
\mu(u)\Lambda(v)
\sum_{h\asymp H}
\sum_{x\asymp P^2}
\alpha_x\nu_h\,
 e_{uv}\!\left(N_0h\bar x\right),
\]

up to harmless smooth/logarithmic factors and the inherited coprimality conditions.

This is important: the exact operation does **not** yield a better three-variable coefficient norm. It creates a four-variable reciprocal denominator with \(uv=d\). Any positive theorem must control this joint factor family while retaining the complete denominator \(uv\).

### 4.1 Fixed-factor Wright does not supply the needed joint average

If \(v\asymp Q^\sigma\) is fixed and one applies Wright I with fixed denominator factor \(R=v\), the theorem is legal for that one fixed \(R\), but it does not average the \(v\)-family with its arithmetic weight. The already exact fixed-factor exponent ledger has, for the Bettin–Chandee-dominant branch, restored exponent

\[
E_3(\sigma)
=\frac{18\beta}{5}+\frac3{20}+\frac12\sigma.
\]

So direct family restoration worsens the exponent. Even under the *optimistic hypothetical grant* that a separate square-root average over the \(v\)-family could recover exactly \(Q^{-\sigma/2}\), this would merely return to the unsplit Bettin–Chandee exponent \(E_3(0)\). It would still leave the full \(Q^{\Delta_{\rm req}(\beta)}\) gap.

Therefore a successful Möbius decomposition requires more than “open \(d=uv\), fix one factor, apply present Wright, then restore.” It needs a theorem which averages the factor family jointly with the reciprocal phase before positivity.

This is not a universal impossibility theorem for all Vaughan/Heath–Brown decompositions. It is an exact interface no-go for the current fixed-factor architecture and a quantitative statement of how much a new vector-valued/four-linear theorem must add.

**Classification:** exact decomposition + proved/optimistic architecture comparison; no positive theorem attachment.

---

## 5. Additive reciprocity identifies the natural Möbius-trace target

For \((d,x)=1\), additive reciprocity gives

\[
 e_d(N_0h\bar x)
 =e_x(-N_0h\bar d)
   e\!\left(\frac{N_0h}{dx}\right).
\]

Since

\[
N_0\asymp Q^2,
\quad h\asymp H,
\quad d\asymp Q,
\quad x\asymp QH,
\]

the final real phase has size \(N_0h/(dx)\asymp1\) and can be retained as a smooth coupled weight. The hard arithmetic core is therefore

\[
\boxed{
\mathcal M_x(A)
=\sum_{d\asymp Q}\mu(d)b_d\,e_x(A\bar d),
\qquad A=-N_0h,
\qquad x\asymp P^2.
}
\]

Here

\[
Q=x^{1/(2\beta)+o(1)},
\qquad
\frac1{2\beta}\in\left(\frac67,\frac78\right).
\]

A pointwise reciprocal-trace estimate which improves the \(d\)-sum by \(x^{-\eta}\) would improve the \(Q\)-exponent by \(2\beta\eta\). Hence the exact modulus-\(x\) saving required beyond Route299 is

\[
\boxed{
\eta_{x,\rm req}(\beta)
=\frac{\Delta_{\rm req}(\beta)}{2\beta}
=\frac45-\frac{17}{40\beta}.
}
\]

Its endpoint values are

\[
\eta_{x,\rm req}(4/7)=\frac9{160},
\qquad
\eta_{x,\rm req}(7/12)=\frac1{14}.
\]

This is substantially larger than the power available from the already-audited prime-modulus Möbius/trace theorem even under an optimistic transplant, and the physical modulus here is the composite semiprime \(x=mp_1p_2\).

**Classification:** exact reciprocity + proved target exponent; existence of the needed theorem = open.

---

## 6. Exact completion/Parseval barrier

The most direct attempt after reciprocity is to complete the incomplete \(d\)-sum modulo \(x\). On the primitive layer \((A,x)=1\), let

\[
a_d=\mu(d)b_d1_{(d,x)=1}
\]

and define the additive Fourier transform modulo \(x\),

\[
\widehat a(k)=\sum_{d\bmod x}a_d e_x(-kd).
\]

Finite Fourier inversion gives

\[
\sum_d a_d e_x(A\bar d)
=\frac1x\sum_{k\bmod x}\widehat a(k)S(k,A;x),
\]

where \(S(k,A;x)\) is the complete Kloosterman sum. Parseval is exact:

\[
\sum_{k\bmod x}|\widehat a(k)|^2
=x\sum_d|a_d|^2
=xQ^{1+o(1)}.
\]

Also, by orthogonality in the first Kloosterman argument,

\[
\sum_{k\bmod x}|S(k,A;x)|^2=x\phi(x)
\]

when \((A,x)=1\). Therefore Cauchy gives

\[
\left|\sum_d a_d e_x(A\bar d)\right|
\le
\frac1x(xQ)^{1/2}(x\phi(x))^{1/2}
\ll (Qx)^{1/2+o(1)}.
\]

Since \(x=QH\), this is

\[
\boxed{QH^{1/2+o(1)}},
\]

whereas the original trivial \(d\)-sum is only \(Q^{1+o(1)}\). Thus the architecture

> complete the Möbius interval fully modulo \(x\), then use only Fourier/Kloosterman \(L^2\) information

loses a factor \(H^{1/2}\) rather than gaining one.

A successful spectral/completion approach must therefore exploit non-generic information about the Fourier transform of the Möbius interval *jointly* with the Kloosterman family. Parseval alone certifies no gain.

**Classification:** proved exact no-go for complete-then-Cauchy/Parseval.

---

## 7. Current primary-source theorem audit

No theorem in this section is promoted beyond its literal printed hypotheses.

### 7.1 Bettin–Chandee

Sandro Bettin and Vorrapan Chandee, *Trilinear forms with Kloosterman fractions*, arXiv:1502.00769.

The primary TeX was inspected directly. The theorem accepts arbitrary coefficient sequences and therefore legally accepts \(\mu(d)b_d\), but precisely for that reason it sees no special Möbius cancellation. Its proof-level asymmetric estimate yields the Route299 exponent in Section 2.

Local primary TeX SHA-256:

`6df1439b3e777a73d62134b432490b55bb6210cdfecc280fd6c07d09803c039e`

### 7.2 Thomas Wright I

Thomas Wright, *Trilinear Kloosterman fractions I: partially fixed moduli and unbalanced convolutions*, arXiv:2604.25177.

The primary source was inspected directly. It handles a fixed denominator factor, not a signed average over the factor family generated by opening \(\mu(d)\). Hence it is not the missing Möbius-modulus weighted theorem.

Local primary TeX SHA-256:

`c6a06c2815985f94bb9eafdac9cd02242aced193cf3dd6fa7073bd679db28d7f`

### 7.3 Thomas Wright II

Thomas Wright, *Trilinear Kloosterman fractions II: subdyadic intervals and nearly balanced convolutions*, arXiv:2608.27732.

The primary source was inspected directly. Its new trilinear theorem gains from genuinely subdyadic interval/congruence-class supports, while its convolution theorem requires a Siegel–Walfisz sequence in a specific bilinear congruence architecture. The M2 packet has an arbitrary material \(h\)-weight, grouped semiprime support, and a physical Möbius coefficient on the modulus itself. No literal identification was found which preserves all of those features and the fixed numerator. Partitioning into short boxes and restoring them is not a Möbius-weighted modulus average.

Local primary TeX SHA-256:

`9ff5963ea621d44d980bd8d07a2994e93e9e0f66ef2a3e69c5a33efc28b24769`

### 7.4 Banks–Shparlinski

William D. Banks and Igor E. Shparlinski, *Multiple sums with the Möbius function*, arXiv:2506.08787.

The current primary source was downloaded and inspected directly. Its main long-interval theorem controls sums of \(\mu(n_1n_2n_3)\) over additive/bracket-polynomial equations

\[
f(n_1)+g(n_2)+\wp(n_3)=M.
\]

The paper itself explicitly states that binary analogues remain out of reach. The exact M2 relation after frequency localization contains the multiplicative coupling \(jp_1p_2+dk=N_0\), and the reciprocal form contains \(e_d(N_0h\overline{mp_1p_2})\); neither is the printed theorem interface. No positive attachment is claimed.

Downloaded archive SHA-256:

`23e99ae3aab01eb0f136ba38b3b010be2308cb7817099cfe18881e4d3e87a16b`

Primary TeX SHA-256:

`4079a3adb195e9e610056813b6e893151bbab53ee55f3addff7da8c084433fdb`

### 7.5 Shao–Shparlinski–Wijaya

Xuancheng Shao, Igor E. Shparlinski and Laurence P. Wijaya, *Sums of Kloosterman sums over square-free and smooth integers*, arXiv:2411.12113.

The primary source was downloaded and inspected directly. Its squarefree theorem concerns normalized complete Kloosterman trace functions \(\mathcal K_{s,p}(n)\) for a **prime modulus** \(p\), and the squarefree parameter is weighted by

\[
|\mu(n)|,
\]

not the physical signed \(\mu(n)\). It therefore neither preserves the M2 sign nor the semiprime modulus/fixed incomplete reciprocal interface.

Downloaded archive SHA-256:

`da2f6739299c8388c44c1514e650619056f14fdc308f3d7f2689b8c7ca5d6203`

Primary TeX SHA-256:

`cfdd6ad457189dbddd9bce7fb80ce814c5ca486e96465cf365995912cddd51f3`

### 7.6 Dong–Robles–Zeindler guardrail

The current arXiv metadata for Anji Dong, Nicolas Robles and Dirk Zeindler, arXiv:2601.00292v2, states that equation (2.53) missed a factor \(L^2\), changing \(L^5\) to \(L^7\), and that the remaining argument **does not lead to the claimed improved bound**. Consequently the originally advertised post-Bettin–Chandee exponent is inadmissible and is not used.

Current metadata cache SHA-256:

`4b071722f9b91749406619232c6835bcec249aef75b7d87eaa80c5ea5e072dd6`

---

## 8. What a successful theorem must now say

A useful future theorem can be formulated in either of two equivalent-looking architectures.

### 8.1 Weighted trilinear/four-linear denominator theorem

For the fixed-target packet

\[
\sum_{uv\asymp Q}
\mu(u)\Lambda(v)
\sum_{h\asymp H}
\sum_{x\asymp P^2}
\alpha_x\nu_h
 e_{uv}(N_0h\bar x),
\]

prove a bound which, after all factor-family and tensor restoration, beats the Route299 Bettin–Chandee bound by

\[
Q^{\Delta_{\rm req}(\beta)+\eta}
\]

for some fixed \(\eta>0\) uniformly on the desired M2 strip.

The crucial novelty must be a *joint average in the factorized modulus* retaining \(\mu(u)\), not a fixed-factor theorem followed by positivity.

### 8.2 Incomplete semiprime-modulus Möbius reciprocal theorem

For

\[
\sum_{d\asymp Q}\mu(d)b_d e_x(A\bar d),
\qquad x\asymp Q^{2\beta},
\qquad Q=x^{1/(2\beta)},
\]

with \(x\) of the physical semiprime form \(mp_1p_2\), fixed \(A=-N_0h\), and the inherited gcd restrictions, prove a pointwise/joint estimate saving at least

\[
x^{\eta_{x,\rm req}(\beta)+\eta}
\]

with

\[
\eta_{x,\rm req}(\beta)=\frac45-\frac{17}{40\beta}.
\]

Such a theorem must work without first expanding to a full Fourier family and discarding the Möbius structure by Cauchy.

These are theorem targets, not conjectures claimed proved by G664.

---

## 9. Blindness / dependency note

G664 was assigned to attack Route299 directly without depending on active G648. G664 did **not** read `outputs/G648/RESULT.md` or `outputs/G648/TRACE.md`, and none of the calculations or theorem-interface decisions above depend on G648. After the independent audit had already reached its baseline/no-go classification, a broad parent-synthesis filename/content scan surfaced the later Route311 statement that G648 had independently certified the baseline Bettin–Chandee attachment. No G648-specific proof step, source replay, or exponent is imported here.

---

## 10. Claim classification

- Exact M2 packet/scale from the hostile-certified project route: **project input**.
- Bettin–Chandee mapping and baseline exponent: **literature-dependent + proved substitution**.
- Exact residual \(\Delta_{\rm req}(\beta)\) and endpoint values: **proved algebra**.
- Norm-only Möbius no-gain statement: **proved structural lemma**.
- Identity \(\mu\log=-(\mu*\Lambda)\) and resulting four-variable denominator form: **proved exact reduction**.
- Present fixed-factor Wright restoration does not beat unsplit BC: **proved for the audited architecture / optimistic comparison**, not a universal impossibility theorem.
- Reciprocity reduction and \(\eta_{x,\rm req}\): **proved exact reduction/algebra**.
- Complete-then-Cauchy Parseval barrier: **proved exact architecture no-go**.
- Banks–Shparlinski, Wright II, Shao–Shparlinski–Wijaya non-attachments: **primary-source interface audit**.
- Dong–Robles–Zeindler advertised improvement: **withdrawn/corrected; inadmissible**.
- A Möbius-weighted Bettin–Chandee/Wright theorem supplying the missing fixed power: **OPEN**.
- Full M2 closure: **OPEN**.
- Goldbach conjecture: **OPEN**.
