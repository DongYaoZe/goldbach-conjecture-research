# G702 RESULT — hostile source audit of the I30 two-moving PSD Rankin–Selberg product-Gram interface

Date: 2026-08-31
Durable child: `goldbach-g702-260831`

## Verdict

\[
\boxed{\textbf{REPAIR}}
\]

The core literature claim of G697 is **PASS**: Pascadi--Thorner's primary source really does contain a genuinely two-moving positive-semidefinite Rankin--Selberg inequality. Their Proposition `prop:inequality-RS-covers(ii)` allows two finite moving families and bounds the square of a weighted pair Rankin--Selberg coefficient sum by a **product of two positive self-Gram kernels**. Thus the statement

\[
|\mathrm{pair}(\mathfrak n)|^2\le G_+(\mathfrak n)G_-(\mathfrak n)
\]

is a literal source theorem once the physical I30 pair coefficient has first been converted to a legal Rankin--Selberg coefficient at one common ideal `n`.

However, starting from the **repaired Route344** rather than the older scalar-free Route339 schematic, G697/Route351 requires a quantitative repair in two places.

1. The actual overlap-sector common-`k` packet contains coherent Gauss-character families, character-wise primitive levels, moving cusp vectors, Fourier-index dilations `w_chi k`, and the exact source-normalization factor `sqrt(w_chi)`. Pascadi--Thorner does **not** itself convert this packet to a standard Rankin--Selberg coefficient. In particular the two sides generally carry different moving indices `w_+ k` and `w_- k`, rather than a single standard coefficient index.
2. Route344/G684 explicitly withdrew certification of the old global power ledger until those local normalization factors are restored and the physical compensation is checked. Consequently the inherited
   \[
   P^{6+o(1)}\longrightarrow P^{11/2-2\delta+o(1)}
   \]
   and the corresponding missing gain
   \[
   P^{1/2+2\delta}
   \]
   remain the hostile Route319 target, but are **not yet globally re-certified on every repaired overlap cell**. They are valid as a conditional/no-extra-power-loss target after a successful Route344 restoration audit, and literally on normalization-safe cells where that restoration is already power-neutral.

Therefore G697 is not failed: it correctly discovered a real two-moving PSD theorem and correctly left the product-Gram covariance open. The repair is to separate three theorem interfaces that were partially conflated in the parent candidate:

- repaired generalized-cusp local vectors -> controlled Rankin--Selberg/product coefficients;
- recomputation of the global I30 power ledger with every Route344 normalization factor present;
- only then, a power-saving large sieve/relative trace theorem for the product of the two moving PSD Gram kernels.

No current audited source proves the last object. **I30 remains OPEN. Goldbach remains OPEN.**

The task's older `Route351` duplicate is the same G697 candidate later maintained under `Route355`; this audit applies to that I30 candidate, not to the unrelated live M1 route that also acquired the number 351 during parallel synthesis.

---

## 1. Hostile-certified and repaired starting data

Route319 gives the two balanced I30 spectral sides with common physical variables

\[
\boxed{q,r,d,k}
\]

and two independent balanced coefficient arrays. Before the later p-adic source repair, its hostile-certified energy coordinate was

\[
\mathcal E_{\rm raw}=P^{6+o(1)},
\qquad
\mathcal E_{\rm target}=P^{11/2-2\delta+o(1)},
\tag{1.1}
\]

while the literal same-`b` diagonal was `P^(5+o(1))`. Algebraically,

\[
6-\left(\frac{11}{2}-2\delta\right)
=\frac12+2\delta.
\tag{1.2}
\]

Route344/G684 repairs the overlapping-prime-power local realization. On either sign `epsilon in {+,-}`, put on a fixed local cell

\[
v_\epsilon=\frac{q}{(q,s_\epsilon c_\epsilon)},
\qquad
c_\epsilon=h_\epsilon c_{0,\epsilon},
\qquad
S_\epsilon=s_\epsilon h_\epsilon,
\qquad
(c_{0,\epsilon},v_\epsilon)=1.
\tag{1.3}
\]

The residual additive phase is not one unspecified multiplier. It has the exact multiplicative Fourier expansion

\[
e_{v_\epsilon}(\alpha_\epsilon c_{0,\epsilon})
=
\sum_{\chi_\epsilon\bmod v_\epsilon}
A_{v_\epsilon}(\chi_\epsilon;\alpha_\epsilon)
\overline{\chi_\epsilon}(c_{0,\epsilon}),
\tag{1.4}
\]

where

\[
A_v(\chi;\alpha)
=\frac{\overline\chi(\alpha)\tau_v(\chi)}{\phi(v)},
\qquad
\sum_{\chi\bmod v}|A_v(\chi;\alpha)|^2=1.
\tag{1.5}
\]

For the primitive parent `chi*` with conductor

\[
d_\chi=\operatorname{cond}(\chi)\mid v,
\]

the sharper source-legal level and width data are

\[
L_\chi=S d_\chi,
\qquad
g_\chi=(S,d_\chi),
\qquad
w_\chi=\frac{d_\chi}{g_\chi}.
\tag{1.6}
\]

The exact normalized geometric identity carries the factor `sqrt(w_chi)` when the ordinary Kloosterman modulus is replaced by the generalized cusp modulus and `k` is replaced by `w_chi k`. The source Kuznetsov spectral side also uses normalized Fourier coefficients with `sqrt(mn)`, so the substitution `n=k -> w_chi k` is part of the normalization ledger and cannot be suppressed.

**Classification:** (1.3)--(1.6) are repaired/source-audited inputs from Route344/G684.

---

## 2. Reconstructed repaired common-k spectral object

After applying the repaired one-side realization independently on the two balanced sides, the source-facing packet has the following structure. Suppress only already-frozen smooth transforms and write

\[
\begin{aligned}
\mathscr B(d,k)
={}&
\sum_{q,r}\sum_{\mathrm{local\ cells}}
\sum_{\chi_+\bmod v_+}
\sum_{\chi_-\bmod v_-}
A_{v_+}(\chi_+;\alpha_+)
\overline{A_{v_-}(\chi_-;\alpha_-)}
\sqrt{w_{\chi_+}w_{\chi_-}}
\\
&\times
\sum_{u_+\bmod g_{\chi_+}}^*
\sum_{u_-\bmod g_{\chi_-}}^*
\sum_{f_+\in\mathcal B(L_{\chi_+},\chi_+^*)}
\sum_{f_-\in\mathcal B(L_{\chi_-},\chi_-^*)}
\Omega_{q,r,d,\mathrm{cell}}
(f_+,u_+,\chi_+;f_-,u_-,\chi_-)
\\
&\times
\mathcal R_{f_+,u_+/S_+}(w_{\chi_+}k)
\overline{\mathcal R_{f_-,u_-/S_-}(w_{\chi_-}k)}.
\end{aligned}
\tag{2.1}
\]

Here `R` denotes the **source-normalized** Kuznetsov Fourier factor, including the relevant `sqrt(m w_chi k) rho(...)` normalization and transform. Maaß, holomorphic and Eisenstein spectra are all part of (2.1). The coefficient `Omega` is the transform of the original balanced arrays and inherited one-count/gcd/localizer data; it is not an arbitrary independent coefficient array.

Equation (2.1) displays the decisive facts:

- the base physical index `k` is common to both sides;
- the two actual spectral indices are generally **different dilations** `w_{chi+} k` and `w_{chi-} k`;
- the character packets are coherent and have `L2` mass one, but a premature `L1`/triangle step can cost a polynomial family size;
- `sqrt(w_chi)` can itself be polynomially large on deep overlap cells and therefore needs an explicit physical compensation before being declared harmless.

This is the source-facing object that must be connected to Pascadi--Thorner. The older schematic

\[
\rho_{f_+}(w_+k)\overline{\rho_{f_-}(w_-k)}
\]

is useful shorthand but omits normalization data required for a global power claim.

**Classification:** reconstructed theorem interface from repaired Route344; no new analytic saving claimed.

---

## 3. Pascadi--Thorner source audit — core G697 claim PASS

Primary source inspected directly:

Alexandru Pascadi and Jesse Thorner, *Large sieves for GL_n and applications*, source file `V4_PascadiThorner_LargeSieve.tex`.

The exact statement is Proposition `prop:inequality-RS-covers`. Part (ii) begins with two finite sets

\[
\mathcal S_1,\mathcal S_2
\subseteq\bigcup_{n\ge1}\mathfrak F_n
\]

and functions `v:S1->C`, `w:S2->C`. If `lambda+` is a positive-semidefinite cover of `lambda^circ`, then for every ideal `n`,

\[
\begin{aligned}
&\left|
\sum_{\pi_1\in\mathcal S_1}
\sum_{\pi_2\in\mathcal S_2}
 v(\pi_1)w(\pi_2)
 \lambda^\circ_{\pi_1\times\pi_2}(\mathfrak n)
\right|^2
\\
&\quad\le
\left(
\sum_{\pi_1,\pi_1'\in\mathcal S_1}
 v(\pi_1)\overline{v(\pi_1')}
 \lambda^+_{\pi_1\times\widetilde\pi_1'}(\mathfrak n)
\right)
\\
&\qquad\times
\left(
\sum_{\pi_2,\pi_2'\in\mathcal S_2}
 w(\pi_2)\overline{w(\pi_2')}
 \lambda^+_{\widetilde\pi_2'\times\pi_2}(\mathfrak n)
\right).
\end{aligned}
\tag{3.1}
\]

Taking `L^circ=L^+=L` makes the Rankin--Selberg coefficients themselves the cover. Neither family is frozen. Hence the G697 headline

\[
\boxed{\text{genuinely two-moving PSD Rankin--Selberg domination exists}}
\]

is literally source-correct.

But the source's power-saving Theorem `thm:large_sieve2` and Corollary `cor:large_sieve2` are quadratic norms over **one moving family** `S`, with an optional fixed partner `pi0`. Proposition (3.1) does not itself estimate

\[
\sum_k G_+(k)G_-(k).
\tag{3.2}
\]

Therefore G697 also correctly refuses to promote (3.1) to a product-Gram large sieve.

**Verdict on the PT literature step:** **PASS / literature, primary-source verified.**

---

## 4. Why the PT theorem is not yet a theorem for the repaired I30 packet

The left side of (3.1) is a Dirichlet coefficient

\[
\lambda^\circ_{\pi_1\times\pi_2}(\mathfrak n)
\]

at one common ideal `n`. The physical packet (2.1) instead contains moving generalized-cusp local vectors and generally unequal indices

\[
w_{\chi_+}k,\qquad w_{\chi_-}k.
\tag{4.1}
\]

No theorem found in Pascadi--Thorner turns the full family

\[
\mathcal R_{f_+,u_+/S_+}(w_{\chi_+}k)
\overline{\mathcal R_{f_-,u_-/S_-}(w_{\chi_-}k)}
\tag{4.2}
\]

with moving ramified cusps, moving character conductors and linked DFI data into a single standard Rankin--Selberg Dirichlet coefficient with uniform conductor/norm control.

Thus the correct logical implication is

\[
\boxed{
\text{legal local-vector/RS conversion}
\Longrightarrow
|\mathrm{pair}(k)|^2\le G_+(k)G_-(k),
}
\tag{4.3}
\]

not an unconditional direct application of PT to (2.1).

This conditionality is already acknowledged qualitatively by G697/Route355, but it must remain explicit in the theorem statement.

**Classification:** local-vector-to-RS conversion for the full repaired packet is **OPEN**.

---

## 5. Hecke product versus GL4 tensor coefficient

On a clean unramified prime `p`, with standard newvectors,

\[
\lambda_{\pi_+\times\widetilde\pi_-}(p)
=
\lambda_{\pi_+}(p)
\overline{\lambda_{\pi_-}(p)}.
\tag{5.1}
\]

This makes the Rankin--Selberg interpretation exact at the first unramified prime coefficient and, by multiplicativity, on the corresponding clean squarefree standard-vector indices.

A blanket identity fails already at `p^2`. For trivial central characters put

\[
a=\lambda_{\pi_+}(p),\qquad
b=\lambda_{\pi_-}(p).
\]

Then

\[
\lambda_{\pi_+}(p^2)\lambda_{\pi_-}(p^2)
=(a^2-1)(b^2-1),
\tag{5.2}
\]

whereas the second coefficient of the standard GL4 tensor Euler factor is

\[
a^2b^2-a^2-b^2+2.
\tag{5.3}
\]

The difference between (5.3) and (5.2) is exactly `1`.

Therefore one cannot replace arbitrary products of GL2 Fourier/Hecke coefficients by a GL4 tensor coefficient coefficientwise, even before the generalized-cusp ramification is considered.

`CHECKER.py` verifies (5.2)--(5.3) algebraically on a finite grid; the proof is the elementary Euler-factor calculation.

**Classification:** `proved_lemma` guardrail.

---

## 6. Ramakrishnan tensor-product packaging — real, but weaker than the needed local-vector statement

Primary source inspected visually from the original PDF:

Dinakar Ramakrishnan, *Modularity of the Rankin--Selberg L-series, and multiplicity one for SL(2)*, Annals of Mathematics 152 (2000), 45--111.

Theorem M, on printed page 8, states that for `pi,pi' in A(2,F)` there exists an **isobaric automorphic representation**

\[
\pi\boxtimes\pi'
\quad\text{on }GL(4,\mathbb A_F)
\]

whose finite local `L`- and epsilon-factors equal the Rankin--Selberg local factors of `pi_v x pi'_v`. Printed page 9 gives the cuspidality criterion and explicitly calls this the automorphic tensor product.

This validates G697's use of Ramakrishnan as a **representation-level GL2 x GL2 -> GL4 packaging theorem**.

It does **not** say that an arbitrary product of the specific generalized-cusp vectors appearing in (2.1) equals the standard Dirichlet coefficient of that GL4 representation. Nor does it provide a large sieve for the resulting moving pair family. In particular it does not remove either the local-vector interface (4.3) or the common-`k` product-Gram problem (3.2).

**Verdict on Ramakrishnan use:** **PASS as packaging; no analytic I30 saving follows.**

---

## 7. Quantitative ledger audit — this is where G697/Route351 needs repair

G697 states that the hostile-certified ledger is unchanged:

\[
P^{6+o(1)}\to P^{11/2-2\delta+o(1)},
\qquad
\text{missing gain }P^{1/2+2\delta}.
\tag{7.1}
\]

The algebra in (7.1) is correct relative to Route319. The issue is provenance after Route344.

G684/Route344 explicitly found that the source-normalized local packet carries the coherent character family and exact `sqrt(w_chi)` normalization, and explicitly declined to certify the old **global** `P^6 -> P^(11/2-2delta)` ledger until these factors are restored through the whole transform. This is not a cosmetic concern: on a full-conductor deep-overlap cell, `w_chi` can be a fixed positive power of the local prime power, so `sqrt(w_chi)` is not automatically `P^{o(1)}`.

Hence the hostile-safe statement is:

### Certified inherited target

On cells where the repaired Route344 normalization is already shown to be power-neutral, or conditional on proving a lossless power-scale restoration of all Route344 factors, the Route319 target remains

\[
\boxed{\text{gain }P^{1/2+2\delta}}.
\tag{7.2}
\]

### Global repaired-overlap status

For the full repaired overlap sector, the exact raw exponent and target normalization must be **recomputed before (7.2) is advertised as a certified numerical deficit**.

This is the main reason for the overall verdict `REPAIR` rather than `PASS`.

It does not weaken the qualitative conclusion: a new joint theorem is still required. It only prevents assigning that theorem an unaudited global exponent after a known source-normalization repair.

---

## 8. Pascadi--Thorner GL4 pair-family calibration survives only as a conditional envelope

Suppose favorably that all local-vector issues have already been solved and the whole pair packet is a standard GL4 family with

\[
|\mathcal S_{\rm pair}|=P^{\mu+o(1)},
\qquad
Q_{\rm pair}=P^{\kappa+o(1)},
\qquad
N_k=P^{1+o(1)}.
\tag{8.1}
\]

PT Corollary `cor:large_sieve2` gives for an integer Holder parameter `h>=1`

\[
N_k|\mathcal S|^{(h-1)/h}
+Q_{\rm pair}^{4/h}|\mathcal S|.
\tag{8.2}
\]

Relative to the trivial `N_k|S|`, the two exponent gains are

\[
\frac\mu h,
\qquad
1-\frac{4\kappa}{h}.
\tag{8.3}
\]

The continuous crossing is at

\[
h=4\kappa+\mu,
\]

with envelope

\[
\boxed{
g_{PT}(\mu,\kappa)
=\frac{\mu}{4\kappa+\mu}.
}
\tag{8.4}
\]

Therefore a necessary continuous-envelope condition for this black box alone to beat the inherited Route319 deficit is

\[
\frac{\mu}{4\kappa+\mu}>\frac12+2\delta,
\]

i.e.

\[
\boxed{
\mu>4\kappa\frac{1+4\delta}{1-4\delta}.
}
\tag{8.5}
\]

For `delta=0`, this already requires `mu>4 kappa`. Since the actual PT parameter `h` is integral, (8.4) is an optimistic continuous envelope, not an automatic achieved gain.

G697 correctly labels this as idealized calibration. G702 leaves it in that status.

**Classification:** `proved_lemma` algebra conditional on the idealized pair-family model; not an I30 estimate.

---

## 9. Correct product-Gram successor theorem after repair

After a source-legal local-vector/Rankin--Selberg conversion and a fresh global Route344 power-ledger audit, PT Proposition (3.1) would give for each common physical `k`

\[
|\mathrm{pair}(k)|^2
\le G_+(k)G_-(k).
\tag{9.1}
\]

The genuinely new analytic object is then

\[
\boxed{
\sum_k G_+(k)G_-(k)
}
\tag{9.2}
\]

with all of the following still attached:

1. both independent balanced coefficient arrays;
2. common DFI `q,r` and physical `d,k`;
3. coherent `chi_+`,`chi_-` Gauss packets;
4. character-wise levels `S_+ d_{chi+}`, `S_- d_{chi-}`;
5. cusp numerator packets;
6. dilations `w_{chi+}k`, `w_{chi-}k` and exact source normalization;
7. Maaß, holomorphic and Eisenstein spectra;
8. every hostile-certified gcd/localizer/one-count restriction;
9. one fixed adversarial Goldbach target.

Applying Cauchy/Hölder to separate the two positive factors in (9.2) destroys precisely the common-`k` covariance retained by Route319 and returns to the saturated one-spectrum architecture.

No theorem located in Pascadi--Thorner, Ramakrishnan, Drappeau/Route344, or the audited project sources proves (9.2) at the required repaired scale.

**Classification:** `open`.

---

## 10. Final classification table

| Claim | G702 verdict |
|---|---|
| PT Proposition `prop:inequality-RS-covers(ii)` is genuinely two-moving | **PASS / primary-source literature** |
| it yields pair-sum squared <= product of two self-Grams | **PASS / literal source theorem** |
| PT power-saving large sieve is itself a two-moving product-Gram norm | **NO** |
| full repaired I30 cusp packet is already an RS coefficient | **NO / OPEN local-vector interface** |
| clean first unramified Hecke product matches RS coefficient | **PASS** |
| blanket Hecke-product = standard GL4 coefficient at arbitrary prime powers | **FAIL; p^2 differs by 1** |
| Ramakrishnan GL2 x GL2 -> GL4 automorphic tensor packaging exists | **PASS / primary source** |
| Ramakrishnan packages the specific moving cusp vectors losslessly | **NO theorem located** |
| old global `P^6 -> P^(11/2-2delta)` remains source-certified after Route344 | **NO; REQUIRES RE-AUDIT** |
| inherited conditional deficit `P^(1/2+2delta)` algebra | **PASS** |
| product `sum_k G_+(k)G_-(k)` controlled at I30 target | **OPEN** |
| G697 core literature discovery | **PASS** |
| G697/late Route351/current Route355 as a complete source-facing candidate | **REPAIR** |
| I30 | **OPEN** |
| Goldbach | **OPEN** |

---

## 11. Reproducibility / sources

```text
67FAC6D6AC80DD8BA8158A0B240474D182701BCBE4B7FBC4E40EE5D4687E7AD3  00_RESEARCH_PROTOCOL.md
2932B1F712ECA74DDFE86E5145699710F08E057F2093D9B8474126F5A78F79A6  tasks/G702.md
1D292D84EFE357DDAA6F7C65AFA79B6887C26B9E17F2E7256FF02B160436629F  synthesis/PARENT_ROUTE_319_hostile_certified_I30_moving_level_Hadamard_interface.md
21FCD83F9A03B0F0BCED2EE8BB893504014FEB43A276EDA10521C2AC6E997941  synthesis/PARENT_ROUTE_344_repaired_candidate_I30_padic_spectral_interface.md
C4A669E680C4F5C2A0C391A7ADFE65B69A70259A4F7D2805D2925D3F85A3050A  outputs/G684/RESULT.md
BC970DF2F38144A7632F39A87ACDCA837DCFC96C39D0E6A447759FF8FC276166  outputs/G697/RESULT.md
37633C3DD47A9505864B0040BE436EB217FF20A8F73EBC4DAA4316F3AF609571  synthesis/PARENT_ROUTE_355_candidate_I30_two_moving_PSD_RS_Gram_interface.md
FBC583B37E4D138AE4043FEC793A801EBEE2B0F251B83D119E21CD765FA1CC99  audit/.../late_parent_PARENT_ROUTE_351_candidate_I30_two_moving_RS_product_gram.md
4998504F027DF388CB17E132CAEAEE0B86D6F5B534306EDD7B2F23FA1F35BAEB  outputs/G702/sources/V4_PascadiThorner_LargeSieve.tex
5EB24DC4F43248652D3C04A2829B931F9DD58630BFA2D6FD80942CB50E722368  outputs/G702/sources/ramakrishnan_2000.pdf
```

Pascadi--Thorner statements directly checked: Proposition `prop:inequality-RS-covers`, Theorem `thm:large_sieve2`, and Corollary `cor:large_sieve2`.

Ramakrishnan primary PDF was inspected visually because its old embedded text encoding is unusable. Theorem M on printed page 8 and its cuspidality criterion on printed page 9 were checked directly from rendered pages. No OCR was used.

`CHECKER.py` verifies the PT source-label/two-family guardrail, Route319 deficit algebra, the prime-square GL4 mismatch, the idealized PT envelope algebra, and that Route344 width factors can be polynomial.

No withdrawn/corrected theorem is used positively. No Lean/lake. No push.

## Bottom line

Pascadi--Thorner gives exactly the algebraic two-moving PSD mechanism G697 claimed. The discovery is real. What it does **not** give is a theorem for the repaired physical I30 Fourier packet, nor a power-saving norm for the product of the resulting two Gram kernels.

The decisive G702 repair is quantitative/provenance-related: after Route344, the old global `P^(1/2+2delta)` deficit must be re-derived with every character/cusp/width normalization present before it is treated as a certified all-cell numerical target.

\[
\boxed{\textbf{G697 / I30 product-Gram candidate: REPAIR, not FAIL.}}
\]

\[
\boxed{\textbf{I30 OPEN. Goldbach OPEN.}}
\]
