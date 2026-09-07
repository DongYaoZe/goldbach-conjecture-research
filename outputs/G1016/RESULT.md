# G1016 RESULT — hostile audit of the G842/G955 high-shell theorem

Date: 2026-09-01  
Logical session: `s_edd2bb7f94085e5cc2586462`

## Verdict

\[
\boxed{\textbf{PROMOTE THE LOCAL RELATIVE-TRACE ALGEBRA; REJECT PROMOTION OF THE CLAIMED M1 HIGH-SHELL COMPONENT DELETION.}}
\]

More precisely:

1. On the frozen G736 favorable-coprime circle sector, the following are mathematically correct and may be promoted as exact/local lemmas:
   - `C=c_1c_2` with `(c_1,c_2)=1`;
   - the common dual integer `nu` is primitive modulo `C`;
   - `(h_1,h_2,m)` is in exact bijection with integers `nu` satisfying `(nu,C)=1`;
   - the two reciprocal phases collapse by CRT to one character `e_C(nu rho)`;
   - opening `(nu,C)=1` by Möbius inversion and applying one-dimensional Poisson gives the signed divisor-shell identity;
   - for one fixed unfolded outer state and one fixed circle pair, the tail `d>K^eta` is pointwise `K^{-eta+o(1)}` smaller than the natural local trace scale `C`.

2. The step asserted in G842 (7.5)/(0.9) and implicitly in G955 — that this pointwise trace ratio can then be multiplied by an “inherited positive envelope” `ARK^2 N^{o(1)}` to obtain

\[
\mathfrak F^{d>K^\eta}\ll ARK^{2-\eta+o(1)}
\]

— is **not proved and is not supplied by G736**. G736 calls `ARK^2` the maintained **physical** trivial scale after the two exact physical constraints are restored. It explicitly says that in the independently unfolded `(b_1,b_2)` box one needs total relative density/gain

\[
B_0^{-1}K^{-1}R^{-1}=B_0^{-2},\qquad B_0=RK\,K^{o(1)},
\]

merely to recover that physical scale. There is no G736 theorem giving an `L^1`/positive envelope of size `ARK^2` for the shellwise unfolded delta/circle packet after the exact delta cancellations have been separated.

3. Consequently, taking absolute values of the outer four-structure coefficient after the **local** high-shell bound does not automatically preserve the two-delta density or the exact common-one-count selector. The exact equality between the unfolded packet and the physical one-count is a cancellation/recombination statement for the complete delta expansion, not an absolute-value inequality valid for each divisor shell.

Thus the strongest promotion-safe statement is

\[
\boxed{\textbf{LOCAL HIGH-SHELL TRACE LEMMA, NOT A PROVED PHYSICAL M1 COMPONENT DELETION.}}
\]

The low-shell “physical rho-measure discrepancy” successor proposed by G842/G955 is also too compressed unless it retains the full unfolded delta weights/off-shell variables: the shell decomposition lives before `E_1=E_2=0` is restored.

M1 remains **OPEN**. Binary Goldbach remains **OPEN**.

---

## 1. Frozen starting packet and exact one-count chronology

Fix one adversarial sufficiently large even `N`. No target averaging is used.

The hostile-certified pre-determinant geometry used by G710/G736 has

\[
q_j=q_0+a_0j,\qquad B_j=B_0+c_0j,\qquad b_{j,k}=B_j+q_jk,
\]

with

\[
a_0B_0-q_0c_0=N_0.
\]

For a common physical `k`, put

\[
r_0=c_0+a_0k.
\]

Then for the two live rows

\[
E_i:=a_0b_i-q_i r_0-N_0=0,\qquad i=1,2.
\tag{1.1}
\]

The original one-count has only one common `k`/`r_0` line. G710/G678 make clear that this common line is an exact arithmetic selector, not a free independent product.

G736 legitimately **unfolds** the physical pair before imposing (1.1): `b_1,b_2,r_0` are allowed to range independently in their legal smooth boxes, and the product `delta(E_1)delta(E_2)` restores the physical common-one-count exactly. This means the mere use of Poisson over all integer `r_0` in G736 is not, by itself, a fatal error: the two delta conditions force the physical affine relation after recombination.

The important guardrail is the converse:

> Once the delta expansion is decomposed into pieces and an absolute value is taken before the complete delta cancellation is recombined, one may no longer quote the original physical one-count cardinality as an automatic positive envelope.

That is the point at which G842/G955 overreach.

---

## 2. Primary-source audit of the positive external input

The only positive external theorem needed upstream is D. R. Heath-Brown, *A New Form of the Circle Method, and its Application to Quadratic Forms*, J. reine angew. Math. 481 (1996), 149–206, Theorem 1.

The cached primary source was read directly. In the source, for every integer `n` and `Q>1`, the Kronecker delta is represented by a sum over moduli and primitive numerators with a smooth kernel `h(q/Q,n/Q^2)` and normalization `c_Q=1+O_N(Q^{-N})`. G736 uses two independent copies. That use is source-legal.

Cached primary hashes:

```text
1183e4e349e80e8e3c7e0a99dc13d4c234ab609c9fcf1b85a00f4da8519d6814  outputs/G736/sources/heath_brown_circle.pdf
9b919e2d452bd3a4cd22de57f5e630cf4a9bf139856dd57ab096a795a732df38  outputs/G736/sources/heath_brown_circle.txt
```

A current-status check on 2026-09-01 found the paper still listed by the journal publisher and Oxford University Research Archive under DOI `10.1515/crll.1996.481.149`; a targeted search did not locate an erratum, correction, or withdrawal affecting Theorem 1. This audit does not claim that absence-of-search-result is a theorem; it records that no current correction/withdrawal was found.

No further external analytic theorem is used positively in the new G842/G955 shell algebra. CRT, Möbius inversion, divisor counting, and one-dimensional Poisson are elementary and are rechecked below.

---

## 3. Primitive `nu mod C`: PASS on the favorable sector

G736 gives, on

\[
(q_1c_2,c_1)=(q_2c_1,c_2)=1,
\tag{3.1}
\]

the dual integer

\[
\nu=h_1q_1c_2-h_2q_2c_1+m c_1c_2.
\tag{3.2}
\]

Condition (3.1) implies `(c_1,c_2)=1`. Reducing (3.2) modulo `c_1`,

\[
\nu\equiv h_1q_1c_2\pmod{c_1}.
\]

Every factor on the right is a unit modulo `c_1`, because `h_1` is a primitive circle numerator. Hence `(nu,c_1)=1`. Similarly `(nu,c_2)=1`, so

\[
\boxed{(\nu,C)=1,\qquad C=c_1c_2.}
\tag{3.3}
\]

Therefore the favorable-sector `nu=0` mode asserted as possible in G787 is indeed absent for `C>1`.

**Audit classification:** `proved_lemma / promote`.

Boundary: this says nothing about non-favorable gcd sectors.

---

## 4. Bijection `(h_1,h_2,m) <-> primitive nu`: PASS

For fixed `c_i,q_i` satisfying (3.1), every primitive integer `nu` determines

\[
h_1\equiv \nu\overline{q_1c_2}\pmod{c_1},\qquad
h_2\equiv-\nu\overline{q_2c_1}\pmod{c_2}.
\tag{4.1}
\]

These are primitive residues. Then

\[
\nu-h_1q_1c_2+h_2q_2c_1
\]

is divisible by both coprime `c_1` and `c_2`, hence by `C`, and determines a unique integer `m` once residue representatives are fixed. Conversely (3.2) maps every primitive numerator pair and integer `m` to a primitive integer `nu`.

Thus the complete, untruncated numerator/Poisson packet can be indexed by all primitive integers `nu`.

**Audit classification:** `proved_lemma / promote`.

---

## 5. CRT phase collapse: PASS

Set

\[
X_i=a_0b_i-N_0.
\]

Define `rho mod C` by

\[
\rho\equiv X_1\overline{q_1}\pmod{c_1},\qquad
\rho\equiv X_2\overline{q_2}\pmod{c_2}.
\tag{5.1}
\]

Since `(c_1,c_2)=1`, the standard CRT character identity gives

\[
e_C(\nu\rho)
=
 e_{c_1}\!\left(\nu X_1\overline{q_1c_2}\right)
 e_{c_2}\!\left(\nu X_2\overline{q_2c_1}\right).
\tag{5.2}
\]

This exactly matches G736's favorable reciprocal kernel.

No physical Möbius sign, centered-semiprime coefficient, kappa/root-number sign, or one-count mask is consumed by this algebraic recoding.

**Audit classification:** `proved_lemma / promote`.

---

## 6. First Poisson normalization and the primitive trace: PASS locally

For fixed unfolded outer variables and fixed `c_1,c_2`, G736 absorbs the legal smooth `r_0` localizer and the two Heath-Brown kernels into a smooth `W(r_0/R)`. The dependence of the delta kernels on

\[
E_i=X_i-q_i r_0
\]

is part of this `W`; the circle numerators do not enter `W`.

With

\[
\widehat W(y)=\int_{\mathbb R}W(x)e(-xy)\,dx,
\]

Poisson in the unfolded integer `r_0` gives the factor

\[
R\widehat W(R\nu/C).
\]

Using Sections 4–5, the complete favorable numerator packet at this fixed outer state is

\[
\boxed{
\mathcal T_C(\rho)
=R\sum_{\substack{\nu\in\mathbb Z\\(\nu,C)=1}}
\widehat W\!\left(\frac{R\nu}{C}\right)e_C(\nu\rho).
}
\tag{6.1}
\]

This is an exact local transform if the rapidly decaying full `nu` sum is retained; the usual “material range” truncation is only an asymptotic convenience.

**Audit classification:** `proved exact local transform / promote`.

Important scope: (6.1) is a transform of the **unfolded delta packet for fixed outer variables**, not yet a positive physical one-count estimate.

---

## 7. Möbius coprimality opening and second Poisson: PASS

Use

\[
1_{(\nu,C)=1}=\sum_{d\mid C,\ d\mid\nu}\mu(d).
\tag{7.1}
\]

Writing `nu=d ell`,

\[
\mathcal T_C(\rho)
=R\sum_{d\mid C}\mu(d)
\sum_{\ell\in\mathbb Z}
\widehat W\!\left(\frac{Rd\ell}{C}\right)e_{C/d}(\ell\rho).
\tag{7.2}
\]

Let `M=C/d`. Under the stated Fourier convention,

\[
R\sum_{\ell\in\mathbb Z}
\widehat W(R\ell/M)e_M(\ell\rho)
=
M\sum_{r\equiv\rho\pmod M}W(r/R).
\tag{7.3}
\]

Therefore

\[
\boxed{
\mathcal T_C(\rho)
=
\sum_{d\mid C}\mu(d)\frac{C}{d}
\sum_{r\equiv\rho\; (\mathrm{mod}\; C/d)}W(r/R).
}
\tag{7.4}
\]

Equivalently, choosing an integer representative of `rho`,

\[
\mathcal T_C(\rho)
=C\sum_{d\mid C}\frac{\mu(d)}d
\sum_{k\in\mathbb Z}W\!\left(\frac{\rho-kC/d}{R}\right).
\tag{7.5}
\]

The shell Möbius factor `mu(d)` is new and is not either physical `mu(q_i)`.

**Audit classification:** `proved_lemma / promote`.

---

## 8. Pointwise high-divisor-shell estimate: PASS as a local trace lemma

Let

\[
\mathcal T_{>D}(\rho)
:=
\sum_{\substack{d\mid C\\d>D}}
\mu(d)\frac{C}{d}
\sum_{r\equiv\rho\; (\mathrm{mod}\; C/d)}W(r/R).
\]

For one shell, with `M=C/d`, a fixed-complexity compact `R`-scale weight meets one residue class modulo `M` in

\[
O(1+R/M)
\]

integers. Hence

\[
\left|
M\sum_{r\equiv\rho\pmod M}W(r/R)
\right|
\ll N^{o(1)}(M+R).
\]

Summing over divisors gives

\[
\boxed{
|\mathcal T_{>D}(\rho)|
\ll N^{o(1)}\left(\frac CD+R\right).
}
\tag{8.1}
\]

On `c_1,c_2\asymp Q`, `C\asymp Q^2`, `R\asymp QK^{-o(1)}`, and `D=K^eta`,

\[
\boxed{
|\mathcal T_{>K^\eta}(\rho)|
\ll C K^{-\eta+o(1)}.
}
\tag{8.2}
\]

This is a genuine pointwise fixed-power saving **relative to the local trace scale `C`**.

**Audit classification:** `proved local component lemma / promote with scope restriction`.

What (8.2) does **not** by itself say is how much the aggregate shell contributes after summing the independently unfolded `b_1,b_2,q_1,q_2,...` variables.

---

## 9. Fatal promotion gap: local trace saving is not the physical `ARK^2` component bound

This is the decisive hostile finding.

### 9.1 What G736 actually proves about `ARK^2`

G736's Section 6 says the physical strict-M1 semiprime-value length is

\[
B_0=QK=RK\,K^{o(1)}.
\]

The two-delta transform unfolds the two semiprime variables into an independent `(b_1,b_2)` box. G736 explicitly states that even granting:

- combined relative `B_0^{-1}` from separate square-root cancellation in the two `b` slots,
- combined relative `K^{-1}` from separate square-root cancellation in the two row/Möbius slots,
- relative `R^{-1}` from common-`r_0` Poisson,

one obtains

\[
B_0^{-1}K^{-1}R^{-1}=B_0^{-2},
\tag{9.1}
\]

which is **exactly the density of the two physical delta constraints in the unfolded `(b_1,b_2)` box** and merely recovers

\[
ARK^2N^{o(1)}.
\tag{9.2}
\]

Thus (9.2) is not an inherited `L^1` norm for arbitrary pieces of the transformed packet. It is the physical scale recovered only after enough analytic density/cancellation has been supplied.

### 9.2 The general transfer lemma that G842/G955 need but do not prove

Abstract the unfolded exact identity as

\[
S_{\rm phys}
=\sum_{X\in\mathcal U} a_X\,\mathcal K_X,
\tag{9.3}
\]

where `mathcal U` is the independently unfolded outer box and the complete delta/circle kernel `mathcal K_X` recombines to the two physical selectors.

Suppose a shell decomposition gives

\[
\mathcal K_X=\mathcal K_X^{\rm hi}+\mathcal K_X^{\rm lo}
\]

and the local theorem proves

\[
|\mathcal K_X^{\rm hi}|\le K^{-\eta+o(1)}M_X.
\tag{9.4}
\]

Then triangle inequality gives only

\[
|S_{\rm hi}|
\le K^{-\eta+o(1)}
\sum_{X\in\mathcal U}|a_X|M_X.
\tag{9.5}
\]

To infer the G842/G955 physical claim one must separately prove

\[
\boxed{
\sum_{X\in\mathcal U}|a_X|M_X
\ll ARK^2N^{o(1)}.
}
\tag{9.6}
\]

No such theorem appears in G736. On the contrary, G736's critical ledger explains why the independently unfolded box requires the two-delta density `B_0^{-2}` to get back to (9.2).

Exact equality of the **complete signed** delta expansion with the physical one-count does not imply (9.6), because absolute values destroy the cancellation that makes `delta(E_1)delta(E_2)` vanish off shell.

### 9.3 Where G842 makes the unsupported substitution

G842 first states the physical trivial scale `ARK^2` and relabels it a “maintained positive envelope.” Later, after (8.2), it says:

> “Now bound the outer four-structure coefficients by the same positive envelope used for the G736 trivial packet.”

But G736 never proves that shellwise transformed `L^1` envelope. Its own wording is “maintained trivial physical scale” and its criticality calculation is precisely a warning that the unfolded packet must earn the physical delta density.

G955 avoids writing an explicit final `ARK^{2-eta}` formula as prominently as G842, but it makes the same logical move when it says that after the pointwise trace gain “the outer state may be bounded absolutely.” Without (9.6), that statement is insufficient to promote a physical M1 component deletion.

**Audit classification:** `refuted as a proved inference / promotion rejected`.

---

## 10. One-count and sign chronology audit

### 10.1 Four displayed physical arithmetic structures

Through Sections 3–8, G842/G955 do preserve linearly

\[
\mu(q_1)\mu(q_2)
\beta_K^\circ(b_1)\overline{\beta_K^\circ(b_2)}.
\]

The shell Möbius factor `mu(d)` is distinct from the physical Möbius signs. No displayed physical sign is used for cancellation and then reused.

**Status:** PASS locally.

### 10.2 Kappa/root-number and inherited signs

G955 places these in an inherited coefficient `Xi_X` and does not use them. G842 similarly suppresses them in the legal outer coefficient. There is no explicit sign-reuse violation in the local shell derivation.

**Status:** PASS as bookkeeping, conditional on the inherited packet.

### 10.3 Exact common one-count

The common one-count is preserved by the **complete** two-delta identity. But the shellwise absolute-value step does not automatically inherit the physical one-count cardinality. The physical selector is recovered by cancellation across the full delta/circle expansion; individual divisor shells contain off-shell unfolded states.

Thus the chronology failure is subtler than “a sign was reused.” The failure is:

\[
\boxed{\text{physical one-count scale is quoted after positivity without a shellwise transfer theorem.}}
\]

This is enough to block promotion of the physical high-shell deletion.

---

## 11. The `d=1` identity-orbit interpretation: only an on-shell identity

G842 correctly observes that if the physical equations (1.1) hold, then

\[
X_i=q_i r_0
\]

and therefore (5.1) gives

\[
\rho\equiv r_0\pmod C.
\tag{11.1}
\]

So on the exact physical locus, the `d=1` geometric shell is centered on the physical common quotient.

However the divisor-shell decomposition (7.4) is performed on the **unfolded off-shell delta packet**. An individual `d=1` term is not itself supported on `E_1=E_2=0`; off-shell states contribute to it and are cancelled only after recombination with other parts of the exact delta expansion.

Therefore the statement

> “the `d=1` shell is exactly the original common-quotient identity orbit”

is safe only as the restricted identity (11.1) on physical support. It is not an exact identification of the entire shellwise outer sum with the physical one-count.

This also means the proposed low-shell theorem should not be phrased solely as discrepancy of a pre-existing sparse “physical rho measure” unless the proof first supplies a legitimate push-forward from the full unfolded delta weights.

**Audit classification:** `on-shell identity proved; global shell identification overstated`.

---

## 12. Sharp successor theorem

The immediate missing theorem is not merely “small-shell discrepancy.” The first missing bridge already occurs for the high shell.

A sufficient high-shell successor is: for some fixed `eta,delta>0`, with `mathcal U` the exact unfolded favorable-coprime G736 state space and with **all normalized Heath-Brown weights, one-count data, gcd masks, kappa/root-number factors, and all four physical arithmetic structures retained**, prove

\[
\boxed{
\left|
\sum_{X\in\mathcal U}
 a_X\,
\mathcal T^{d>K^\eta}_{C_X}(\rho_X)
\right|
\ll ARK^{2-\delta}N^{o(1)}.
}
\tag{12.1}
\]

The local estimate (8.2) may be used inside such a proof, but one still has to recover the missing physical delta density without an illegal shellwise positive envelope.

A stronger but probably unrealistic sufficient condition is the positive transfer bound (9.6). A more plausible theorem could exploit the high-shell congruence support jointly with the two centered-semiprime structures and/or the two row variables before positivity.

Only **after** (12.1) is established does it make sense to compress the survivor to `d<=K^eta` and ask for a low-shell four-structure relative-trace theorem. That low-shell theorem must likewise be written on the full unfolded state space, or accompanied by a proved push-forward to a physical `rho` measure.

---

## 13. Promotion table

| Claim | G1016 audit |
|---|---|
| fixed adversarial `N`; no target averaging | **PASS** |
| favorable conditions imply `(c_1,c_2)=1` | **PROVED / PROMOTE** |
| favorable dual `nu` satisfies `(nu,C)=1` | **PROVED / PROMOTE** |
| favorable `nu=0` exists | **NO; correctly excluded by G842/G955** |
| `(h_1,h_2,m) <-> primitive nu` | **PROVED / PROMOTE** |
| two reciprocal phases collapse to `e_C(nu rho)` | **PROVED / PROMOTE** |
| primitive relative trace (6.1) for fixed unfolded state | **PROVED / PROMOTE** |
| Möbius divisor-shell formula (7.4) | **PROVED / PROMOTE** |
| local tail `d>K^eta` is `K^{-eta+o(1)}` vs local trace scale | **PROVED / PROMOTE WITH SCOPE** |
| G736 supplies shellwise positive envelope `ARK^2` | **NO / REFUTED AS AN INPUT CLAIM** |
| local tail bound implies `ARK^{2-eta}` physical component deletion by outer absolute values | **NOT PROVED / REJECT PROMOTION** |
| exact common one-count survives shellwise positivity automatically | **NO / TRANSFER GAP** |
| all four displayed physical structures stay linear through local trace | **YES** |
| physical sign reuse | **NONE FOUND in local derivation** |
| `d=1` whole shell equals physical common-quotient orbit | **OVERSTATED; true only on `E_i=0` support** |
| high-shell favorable-coprime M1 component deleted | **OPEN** |
| low-shell physical-rho discrepancy theorem alone is the only remaining gate | **NO; high-shell aggregate transfer already open** |
| non-favorable circle sectors | **OPEN / not audited closed by G842/G955** |
| M1 | **OPEN** |
| binary Goldbach | **OPEN** |

---

## 14. Provenance

Direct project hashes used in this audit:

```text
67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3  00_RESEARCH_PROTOCOL.md
9b6abe2ba0cb7003fd20eba0630c80d9cc0e3f4a368d430021872a35e93d5567  tasks/G1016.md
fa868bdb36b3769ddbd3300591e8c91c4627daaf1f4bdb48e89905618d81f380  tasks/G842.md
2e538aa487898feb49eefba1e24e9aebf524dd363f9b25a8feb144e5cd0c4cc6  tasks/G955.md
549c5af666f99c70e2b2fba846031627a8e630924509f164c4a6bbd667da4bd8  outputs/G842/RESULT.md
bce5882c0baeb32a4ed3afd880d70efa52006bcf544c1e9bd48aad5fb0a32edd  outputs/G955/RESULT.md
c2f245649a32b28e94f8e1ff2ea04996bd4be29c37df6d23548396901512fbd8  outputs/G736/RESULT.md
96b7be3f8517327346416b2bf64b454f383365e78da99cd7e8782abcee6a932b  outputs/G787/RESULT.md
9fda57dd2033d4921c86d3923e12d2255ce8932a94191eb2b17de00aaa895a4b  outputs/G710/RESULT.md
54976b7e58c124baf65da0c4bb326d084aebfbeec4d75a7fb3c2040ea1157022  outputs/G678/RESULT.md
7ed2d2b303ad3ae6b9f38795e457ec5f4198e1a9fa49f6dcb96b19c8c39f7457  outputs/G694/RESULT.md
```

The G842/G955/G736/G787/G710 RESULT hashes match their recorded `RESULT.sha256` files at audit time.

No Lean/lake command was run. No push was performed. No target averaging was used. Task-owned writes are confined to `outputs/G1016`.

\[
\boxed{\textbf{Goldbach remains OPEN.}}
\]
