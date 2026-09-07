# G1019 RESULT — low-shell four-structure theorem without fixed-power Mertens

Date: 2026-09-01
Durable logical session: `s_f0afe4738bac66001023e642`

## Verdict

\[
\boxed{\textbf{EXACT NO-GO FOR GENERIC ``CENTERED-COEFFICIENT'' REDUCTIONS}}
\]

and

\[
\boxed{\textbf{SHARP PRIME-PRODUCT-SENSITIVE SUCCESSOR THEOREM, BUT NO NEW }K^{-\delta}\textbf{ BOUND}}
\]

G1019 does **not** prove the remaining M1 low-shell estimate. It does isolate more sharply what a theorem must do in order to avoid merely hiding the fixed-power Mertens problem inside the word “centered.”

The frozen G956 reduction leaves, on the favorable small-shell core, the exact physical coefficient

\[
\frac{\varphi(C)}{C}\,
\mu(q_1)\mu(q_2)
\beta_K^\circ(b_1)\overline{\beta_K^\circ(b_2)},
\tag{0.1}
\]

with all inherited one-count/localizer and still-live physical signs attached, and with the affine relations

\[
q_2=q_1+a\Delta,
\qquad
b_2=b_1+r\Delta,
\qquad
ab_1-q_1r=N_0.
\tag{0.2}
\]

G956 already proves that the difference between the truncated primitive-divisor coefficient and `phi(C)/C` is pointwise `K^{-eta+o(1)}`. Hence (0.1), not another divisor-shell tail, is the real low-shell core.

G1019 proves three source-free facts about that core.

### 1. The positive local density cannot secretly supply a fixed power

For every integer `C>=2`,

\[
\boxed{
\frac{\varphi(C)}{C}\ge \frac{1}{2\log_2 C}.
}
\tag{0.3}
\]

Thus on the polynomial-size M1 circle moduli it is only logarithmic/subpower size. It cannot be the missing `K^{-delta}`.

### 2. Ambient centering is invisible on a sparse physical affine row

Let `Omega` be any finite ambient coefficient window with positive weights `w_x`. Let `S subset Omega` be the set of all physical `b`-values which a fixed row/shift packet queries, and assume its weighted mass `m` is at most half the ambient mass `M`. Define

\[
\gamma_S(x)=
\begin{cases}
1,&x\in S,\\[1mm]
-\dfrac{m}{M-m},&x\notin S.
\end{cases}
\tag{0.4}
\]

Then exactly

\[
\boxed{\sum_{x\in\Omega}w_x\gamma_S(x)=0,}
\tag{0.5}
\]

\[
\boxed{\|\gamma_S\|_\infty\le1,}
\tag{0.6}
\]

and

\[
\boxed{
\sum_{x\in\Omega}w_x|\gamma_S(x)|^2
=\frac{mM}{M-m}\le2m.
}
\tag{0.7}
\]

Nevertheless, for every physical pair with `b_1,b_2 in S`,

\[
\boxed{\gamma_S(b_1)\overline{\gamma_S(b_2)}=1.}
\tag{0.8}
\]

Therefore a theorem whose semiprime hypotheses remember only ambient mean zero, an `L^infty` bound, an `L^2` bound, dyadic support and smoothness **still contains the scalar physical-row model**. The centered label alone does not remove the untwisted Möbius channel.

In the M1 geometry the ambient `b` scale is `B\asymp QK`, whereas a fixed affine row has only `O(K)` queried values, so the row is extremely sparse in the ambient window. The exact lemma above is deliberately stated abstractly: it is a theorem-design obstruction, not a claim that the artificial `gamma_S` is the true prime-product coefficient.

### 3. Scalar centering must remain coherent; termwise triangle inequality recreates Mertens

For any one-point profiles `lambda_i`,

\[
\boxed{
(\beta_1-\lambda_1)(\overline{\beta_2}-\overline{\lambda_2})
=
\beta_1\overline{\beta_2}
-\lambda_1\overline{\beta_2}
-\beta_1\overline{\lambda_2}
+\lambda_1\overline{\lambda_2}.
}
\tag{0.9}
\]

If this four-term identity is split by triangle inequality before a gain is obtained, the last term has lost both semiprime fluctuations. In the scalar-centering model explicitly isolated in frozen G563, it is literally a scalar multiple of the raw affine Möbius pair. Frozen G841 proves that a generic fixed-`K`-power theorem for that raw scalar channel, with the natural dyadic uniformity, yields fixed-power smoothed Mertens cancellation and hence a fixed zero-free strip for zeta.

Thus a non-Mertens low-shell proof must obtain its gain on the **coherent centered product itself**, or prove a genuinely profile-specific annihilation of the scalar projection before positivity. It cannot estimate the four terms of (0.9) independently at fixed-power strength and then recombine them.

These facts give a sharper interpretation of the G841 barrier. They do **not** prove that the true four-structure packet is as hard as Mertens. They prove that any reduction which forgets the actual prime-product anatomy of `beta_K^circ` has failed to leave the Mertens-hard coefficient class.

The minimal honest successor is therefore a **prime-product-sensitive low-shell relative-covariance theorem**. It must require the actual coefficient

\[
\beta_K(n)
=
\sum_{pt=n}
\omega_P(p)\omega_T(t),
\qquad
\beta_K^\circ=\beta_K-\lambda_K,
\tag{0.10}
\]

and prove, for some fixed `delta>0`, on each compact strict M1 cell and one fixed adversarial even `N`,

\[
\boxed{
\left|
\sum_{X\in\mathscr X}
\Omega_X\frac{\varphi(C_X)}{C_X}
\mu(q_{1,X})\mu(q_{2,X})
\beta_K^\circ(b_{1,X})
\overline{\beta_K^\circ(b_{2,X})}
\right|
\ll
A R K^{2-\delta}N^{o(1)}.
}
\tag{0.11}
\]

Here `mathscr X` is the exact G956 favorable small-shell state set, `Omega_X` retains the common one-count, all legal localizers and every still-live physical sign, and (0.2) holds state-by-state. Crucially, the theorem is **not** asserted uniformly over arbitrary centered arrays.

Equivalently, after opening the two true prime products, the theorem must exploit the coupled system

\[
q_2p_1t_1-q_1p_2t_2=N_0\Delta,
\qquad
q_2-q_1=a\Delta,
\qquad
p_2t_2-p_1t_1=r\Delta,
\tag{0.12}
\]

inside the coherent bracket

\[
\left(\sum_{p_1t_1=b_1}\omega_P(p_1)\omega_T(t_1)-\lambda_1\right)
\left(\sum_{p_2t_2=b_2}\omega_P(p_2)\omega_T(t_2)-\lambda_2\right),
\tag{0.13}
\]

before any positive norm or termwise absolute value separates the four arithmetic structures.

A theorem of the restricted form (0.11)--(0.13) **avoids the specific G841 reduction mechanism**: the artificial witness (0.4) and the constant/scalar coefficient are not admissible substitutes for the literal prime-window convolution (0.10). This is only a theorem-interface statement; G1019 does not claim that such a theorem has no other deep consequences.

No existing project input or source theorem read here proves (0.11). No external theorem is used positively by G1019. The new results are exact finite algebra and an elementary totient bound.

\[
\boxed{\textbf{M1 remains OPEN. Binary Goldbach remains OPEN.}}
\]

---

## 1. Frozen dependency gate

G1019 used only frozen/read-only/hash-valid project outputs as positive inputs. At the dependency gate:

```text
278f3864671521caef12f26ee8d0939ac1eacbc1206745c054518d70098b695e  outputs/G956/RESULT.md
2474605b822623300e4341b6fe3b8171071609eebda950b36e024c49780f690b  outputs/G841/RESULT.md
584a9b3e454e69f7d3defa759b10c93ee956bcba56c5f4dc1d016ca558a6bd36  outputs/G563/RESULT.md
6357629e4b98a917a4347f5a6a2c8042f08e64e23b5b107e5f199cc6c9b7d3af  outputs/G892/RESULT.md
549c5af666f99c70e2b2fba846031627a8e630924509f164c4a6bbd667da4bd8  outputs/G842/RESULT.md
7a8a09179d8dc6272e8e522c18a0bcfd94f138a3cd06dcbe02067426c147fdd9  outputs/G757/RESULT.md
c529de082a7e59211c2e23a0102b2b4a67e414a1cd088d950083eb0f2e30faf3  outputs/G786/RESULT.md
```

Protocol SHA-256:

`67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.

Task SHA-256:

`ad740db7fd45006046564175a00020d27d2c93b2ca20766cfdcec5b7fda6c61f`.

No unfinished sibling RESULT is used positively.

---

## 2. Exact G956 starting core

Frozen G892 shows that on the exact physical row, the favorable low primitive shell loses its remaining geometric translate oscillation and becomes

\[
C W(r/R)D_\eta(C),
\qquad
D_\eta(C)=\sum_{d\mid C,\ d<K^\eta}\frac{\mu(d)}d.
\tag{2.1}
\]

Frozen G956 then proves the exact Euler completion

\[
D_\eta(C)=\frac{\varphi(C)}C+E_\eta(C),
\qquad
|E_\eta(C)|\le K^{-\eta+o(1)}.
\tag{2.2}
\]

The `E_eta` packet is legally deleted before positivity. The surviving theorem-facing coefficient is therefore (0.1), with the exact one-count and live signs inherited from the physical state.

No sign in (0.1) is spent by G1019 before the new no-go lemmas are stated.

---

## 3. Elementary local-density lower bound

Let the distinct prime divisors of `C` be

\[
p_1<p_2<\cdots<p_t.
\]

Then `p_i>=i+1`. Hence

\[
\begin{aligned}
\log\frac C{\varphi(C)}
&=\sum_{i=1}^t\log\left(1+\frac1{p_i-1}\right)\\
&\le \log2+\sum_{i=2}^t\frac1{p_i-1}\\
&\le \log2+\sum_{i=2}^t\frac1i\\
&\le \log(2t).
\end{aligned}
\tag{3.1}
\]

Thus

\[
\frac C{\varphi(C)}\le2t.
\tag{3.2}
\]

Also `2^t<=C`, so `t<=log_2 C`. This proves (0.3).

On the M1 circle scale `C=N^{O(1)}`, (0.3) is `N^{-o(1)}=K^{-o(1)}` on a compact fixed-power cell. Therefore the positive local density neither creates nor conceals a fixed positive power of `K`.

**Classification:** `proved_lemma`, elementary/source-free.

---

## 4. Sparse-row centering witness

Let `Omega` be finite, with `w_x>0`, and define

\[
M=\sum_{x\in\Omega}w_x,
\qquad
m=\sum_{x\in S}w_x,
\qquad
0<m\le M/2.
\]

Define `gamma_S` by (0.4). Then

\[
\sum_xw_x\gamma_S(x)
=m-(M-m)\frac{m}{M-m}=0,
\]

which proves (0.5). Since `m/(M-m)<=1`, (0.6) follows. Finally

\[
\begin{aligned}
\sum_xw_x|\gamma_S(x)|^2
&=m+(M-m)\frac{m^2}{(M-m)^2}\\
&=\frac{mM}{M-m}\\
&\le2m,
\end{aligned}
\]

which proves (0.7). Equation (0.8) is immediate from `gamma_S=1` on `S`.

### Application as a theorem-interface no-go

Take `S` to contain every `b_j` and `b_{j+Delta}` queried by one physical affine row/shift packet. A generic coefficient theorem which accepts all mean-zero bounded coefficients of natural energy accepts `gamma_S`; on the physical packet it then sees no semiprime fluctuation at all.

This does **not** identify `gamma_S` with the true `beta_K^circ`. It proves the opposite design lesson: the theorem must use information which distinguishes the true prime-product coefficient from `gamma_S`.

In particular, the following information is insufficient by itself:

- ambient scalar mean zero;
- an ambient smooth weighted mean zero of the same type;
- `L^infty`/divisor bounds;
- a natural `L^2` energy bound;
- dyadic support.

A positive norm which reduces the true centered semiprime coefficient to only such data has crossed back into a coefficient class containing the scalar witness.

**Classification:** `proved_lemma / exact no-go for the stated theorem class`.

---

## 5. Coherent-centering obstruction

Equation (0.9) is exact algebra. Its role is chronological.

The physical coefficient before positivity is

\[
\mu(q_1)\mu(q_2)
(\beta_1-\lambda_1)
(\overline{\beta_2}-\overline{\lambda_2}).
\tag{5.1}
\]

If a proof estimates the four terms on the right side of (0.9) separately by positive bounds, any cancellation between the prime-product covariance and the scalar projection has been destroyed.

For scalar `lambda_i`, the final term becomes

\[
\lambda_1\overline{\lambda_2}\,
\mu(q_1)\mu(q_2),
\tag{5.2}
\]

up to the inherited positive/local state weight. Frozen G841 gives a precise reduction showing why a generic fixed-power theorem for the raw affine Möbius channel is Mertens/zeta-hard.

For nonconstant one-point profiles, G841 explicitly leaves open a profile-specific annihilation mechanism. Therefore G1019 does not claim that every profile-weighted term forces a zeta strip. The exact conclusion is narrower:

\[
\boxed{
\text{the coherent centered product cannot be replaced by four separately controlled generic terms if the goal is to avoid the raw Mertens gate.}
}
\tag{5.3}
\]

**Classification:** `proved exact algebra + theorem-design obstruction from frozen G841`.

---

## 6. Why the old relative-trace geometry cannot provide another small-shell gain by itself

Frozen G842 gives a true nonseparable primitive relative trace before the small-shell flattening, and legally deletes its high divisor shells with a fixed power. Frozen G892/G956 then show that on the surviving physical small shell the geometric trace has collapsed to the scalar positive density in (0.1), up to the already-deleted tail.

Therefore the remaining fixed-power gain cannot come from applying another absolute shell estimate to the same trace coordinate. The only unsquared arithmetic structures still capable of producing the gain are the coupled physical coefficients in (0.1), most importantly the two Möbius factors and the actual centered prime-product pair.

This is why G1019 formulates the successor as a **relative-covariance** theorem rather than another geometric shell theorem.

---

## 7. Minimal Mertens-safe successor theorem

Define `mathscr X` to be the exact legal favorable small-shell G956 state set after deleting `E_eta(C)`. Each state retains

- one fixed adversarial target `N`;
- the exact common one-count;
- `q_2=q_1+aDelta`;
- `b_2=b_1+rDelta`;
- `ab_1-q_1r=N_0`;
- the positive density `phi(C)/C`;
- every inherited gcd/unit/excess/localization condition;
- every still-live physical kappa/root-number/sign factor;
- the literal prime-window coefficient (0.10).

### PP-RT theorem target

For some fixed `delta>0`, prove (0.11) uniformly on every compact strict M1 exponent cell.

The word “prime-product-sensitive” is a mathematical restriction on the theorem interface: the proof may open (0.10), use the four-variable determinant (0.12), relative trace, dispersion, reciprocity, a profile-specific covariance identity, or another mechanism, but it may not first replace the two `beta_K^circ` factors by arbitrary centered Hilbert coefficients.

### Why this avoids the G841 substitution

The sparse-row witness `gamma_S` from Section 4 is not of the form (0.10), and a constant profile is not an admissible replacement for the literal centered prime-window convolution. Hence the direct substitution which turns a generic centered-coefficient theorem into G841's raw Möbius theorem is unavailable.

This is the precise sense in which (0.11) is “Mertens-safe”: it avoids the **known formal reduction mechanism**. G1019 does not prove an absolute logical non-implication from (0.11) to any statement about zeta.

### Weakest strength needed

Frozen G560/G892 show that the maintained physical second-moment envelope is `ARK^2N^{o(1)}` and that any fixed `delta>0` in (0.11) is enough for this favorable M1 component after the inherited outer Cauchy transfer. No particular numerical `delta` is required.

**Classification:** `open theorem target`; no fixed-power bound is proved by G1019.

---

## 8. What was not proved

G1019 does not prove:

1. any fixed `K^{-delta}` gain for (0.1);
2. any logarithmic gain for the true physical four-structure packet;
3. an asymptotic formula for the centered semiprime covariance;
4. that the candidate singular-series main from G738 is the true physical main;
5. that every conceivable four-structure theorem would imply or would not imply a zeta zero-free strip;
6. restoration of non-favorable circle sectors;
7. full M1 or binary Goldbach.

The new result is a theorem-interface separation: **generic centering is still Mertens-hard; literal prime-product-sensitive coherent centering is the minimal remaining escape.**

---

## 9. Diagnostics

`outputs/G1019/CHECKER.py` is stdlib-only. It checks 5,000 randomized exact instances of the weighted sparse-row centering witness and 5,000 exact rational instances of the coherent-centering identity.

Recorded output:

```text
weighted_center_witness_checks 5000
supnorm_checks 5000
energy_formula_checks 5000
coherent_centering_algebra_checks 5000
G1019_DIAGNOSTICS_PASS
```

These finite checks are diagnostic only. The lemmas are proved algebraically above.

---

## 10. Claim ledger

| Claim | G1019 status |
|---|---|
| G956 local-density four-structure survivor | **frozen/hash-valid input** |
| `phi(C)/C >= 1/(2 log_2 C)` | **PROVED LEMMA** |
| positive local density supplies a fixed `K` power | **NO** |
| sparse-row centered witness (0.4)--(0.8) | **PROVED LEMMA** |
| ambient mean-zero + `L∞/L2` alone excludes scalar physical rows | **NO / REFUTED AS A GENERIC THEOREM PRINCIPLE** |
| termwise expansion of scalar centering avoids raw Möbius | **NO** |
| generic raw affine fixed-power Möbius theorem is Mertens/zeta-hard | **frozen G841 input** |
| true prime-product four-structure theorem is thereby impossible | **NO / NOT PROVED** |
| PP-RT theorem (0.11)--(0.13) | **OPEN / minimal successor** |
| direct G841 scalar substitution applies to PP-RT coefficient class | **NO; coefficient-class mismatch** |
| non-favorable circle sectors | **OPEN upstream** |
| M1 | **OPEN** |
| binary Goldbach | **OPEN** |

---

## 11. Source discipline

No external theorem is used positively in G1019. All new positive statements are elementary finite algebra, the elementary totient estimate in Section 3, and deductions from frozen/hash-valid project inputs.

Consequently no new primary-source theorem or correction/withdrawal claim is promoted here.

No target averaging. No Lean/lake. No push. All G1019 writes are under `outputs/G1019`.

## Parent-facing conclusion

G1019 does not find the missing low-shell power, but it closes an important loophole in how the next theorem may be formulated.

Calling the semiprime coefficient “centered” is not enough. A globally exact mean-zero, bounded, low-energy coefficient can be engineered to equal `1` on the entire sparse physical affine row, so any theorem uniform over arbitrary centered arrays still contains the scalar Möbius/Mertens subproblem. Likewise, expanding `beta^circ=beta-lambda` and bounding the four product terms separately recreates the raw Möbius term before any semiprime covariance can cancel it.

The remaining escape is therefore genuinely structural: keep the **literal prime-product representation of both centered semiprime factors**, both Möbius signs, the common one-count and fixed-target affine determinant coherent until a saving is extracted. Any fixed `K` power for that restricted PP-RT packet would suffice, and the known G841 scalar substitution no longer applies because the artificial centered witness is outside the theorem's coefficient class.

\[
\boxed{\textbf{M1 remains OPEN. Binary Goldbach remains OPEN.}}
\]
