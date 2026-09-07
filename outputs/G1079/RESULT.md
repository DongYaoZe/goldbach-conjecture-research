# G1079 RESULT — strict-blind all-sector Ramanujan M1 reconstruction

Date: 2026-09-02
Durable child: `goldbach-g1079-260901`
Logical session: `s_9da2473541296f76eeb94720`

## Verdict

**STRICT-BLIND RECONSTRUCTION SUCCESS + HOSTILE TRANSFER GAP CONFIRMED + NEW PHYSICAL-FIRST REPAIR.**

G1079 independently reconstructs an exact arbitrary-sector two-circle/Ramanujan transform before reading G1018/G1020 or Route432/433. After the blind provisional was frozen in `TRACE.md`, post-blind comparison found that completed hostile G1078 correctly rejects the literal G1018 promotion from a local unfolded `Q^{-1}` ratio to a physical `ARK^2 Q^{-1}` component bound: G1018 specializes an independently unfolded state to the physical locus and then invokes the physical one-count after positivity, exactly the transfer move forbidden by hostile G1016.

G1079 nevertheless proves a different, legal statement which is strong enough for the restoration task. **First fix an already physical M1 state, then insert a redundant two-delta circle resolution only in a dummy common-quotient variable, and only afterward split the geometric trace into `x=r_0` and `x\ne r_0`.** On this ordering the physical state is never unfolded and the genuine physical one-count is available before any absolute value.

For each fixed physical state `omega`, the complete geometric off-identity remainder obeys

\[
\boxed{
|\mathcal R_{\rm off}(\omega)|
\ll R\mathcal Q^{-2}N^{o(1)}
=Q^{-1+o(1)},
}
\tag{0.1}
\]

where `\mathcal Q\asymp Q=N^{1/2}` is the Heath-Brown circle parameter and strict M1 has `R=QK^{-o(1)}`. Restoring the genuine physical M1 envelope only **after** (0.1) gives

\[
\boxed{
\mathcal M_{\rm off}
\ll ARK^2Q^{-1+o(1)}.
}
\tag{0.2}
\]

On a compact strict-M1 cell `K=N^{\kappa+o(1)}`, `\kappa<1/12`, so `Q^{-1}` is stronger than a fixed negative `K` power; at the endpoint it is `K^{-6+o(1)}` and is stronger for smaller `\kappa`.

Thus the requested answer is:

\[
\boxed{
\begin{array}{c}
\text{the exact all-sector Ramanujan transform exists;}\\
\text{G1018's literal unfolded-to-physical promotion is not valid;}\\
\text{but after legal physical restoration, every geometric }x\ne r_0\text{ descendant is fixed-power small}\\
\text{by the physical-first redundant-delta reconstruction proved here.}
\end{array}}
\tag{0.3}
\]

The non-favorable circle sectors themselves are **not** negligible: their `x=r_0` identity/local-density contribution survives. G1079 does not prove the remaining all-sector two-Möbius/two-centered-semiprime covariance. M1 remains **OPEN**. Binary Goldbach remains **OPEN**.

---

## 1. Strict-blind chronology

The G1079 task imposed a literal STRICT BLIND fence before PROVISIONAL. Before writing the provisional conclusion in `outputs/G1079/TRACE.md`, G1079 read only:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G1079.md`;
- frozen `outputs/G736/RESULT.md`;
- frozen `outputs/G710/RESULT.md`;
- frozen `outputs/G678/RESULT.md`;
- the cached primary Heath-Brown circle-method source already attached to G736.

Before PROVISIONAL, G1079 did **not** read G1018, G1020, Route432, Route433, G1016, G1078, sibling results, or perform broad repository content search.

The strict-blind provisional reconstructed the all-sector trace but initially used the phrase “identity divisor descendant” for the pair `(d_1,d_2)=(1,1)` in the elementary divisor expansion of Ramanujan sums. Post-blind comparison revealed that G1018 uses “identity descendant/orbit” for a different object, the **geometric trace point `x=r_0`**. The distinction is retained explicitly below. The blind algebra concerning divisor pieces remains correct, but it is not a refutation of geometric `x\ne r_0` smallness.

Only after the provisional was durably written did G1079 read G1018/G1020, Route432/433, hostile G1016, and completed hostile G1078.

**Status:** strict-blind discipline PASS.

---

## 2. Frozen physical M1 input and sign chronology

Fix one sufficiently large adversarial even target `N`; no average over `N` occurs.

The G710/G736 pre-determinant coordinates use

\[
E_i(r)=X_i-q_i r,
\qquad
X_i=a_0b_i-N_0,
\qquad i=1,2.
\tag{2.1}
\]

On the actual physical common-quotient line there is a unique `r_0` with

\[
\boxed{X_i=q_i r_0,\qquad i=1,2.}
\tag{2.2}
\]

The inherited M1 arithmetic coefficient before positivity retains

\[
\mu(q_1)\mu(q_2)
\beta_K^\circ(b_1)
\overline{\beta_K^\circ(b_2)},
\tag{2.3}
\]

together with the exact physical one-count, all smooth/gcd/separation masks, and every still-live kappa/root-number/Buchstab sign. G1079 does not spend any of these signs in the circle algebra.

Frozen G678 supplies the maintained physical scale

\[
\boxed{ARK^2N^{o(1)}}
\tag{2.4}
\]

for the low-excess M1 mean-square packet, after already-certified sparse component deletions. Importantly, hostile G1016 proves that (2.4) is **not** an `L^1` envelope for arbitrary pieces of the independently unfolded two-delta transform. G1079 respects that restriction.

---

## 3. Exact arbitrary-sector lcm resonance

For arbitrary circle moduli `c_1,c_2`, primitive numerators

\[
h_i\pmod{c_i},\qquad (h_i,c_i)=1,
\]

and common quotient `r`, define

\[
\theta
:=\frac{h_1q_1}{c_1}-\frac{h_2q_2}{c_2}.
\tag{3.1}
\]

Let

\[
d=(c_1,c_2),
\qquad
L=[c_1,c_2]=\frac{c_1c_2}{d}.
\tag{3.2}
\]

For the Poisson integer `m`, set

\[
\boxed{
\nu_d
:=h_1q_1\frac{c_2}{d}
-h_2q_2\frac{c_1}{d}
+mL.
}
\tag{3.3}
\]

Then exactly

\[
\boxed{m+\theta=\frac{\nu_d}{L}.}
\tag{3.4}
\]

Hence common-quotient Poisson with a fixed-complexity `R`-scale localizer confines material modes to

\[
\boxed{
|\nu_d|
\ll \frac{L}{R}(\log N)^B
}
\tag{3.5}
\]

for any fixed derivative budget. No favorable conditions such as `(q_1c_2,c_1)=(q_2c_1,c_2)=1` are used. Shared circle gcd simply replaces the raw product denominator `c_1c_2` by the exact lcm `L`.

This is the all-sector resonance coordinate. It does not assert primitive support for `\nu_d`, and it does not invert `q_i` modulo the circle moduli.

**Status:** `proved_lemma`, elementary algebra plus ordinary Poisson decay.

---

## 4. Exact all-sector Ramanujan trace

For a fixed complete local two-circle packet, Poisson in the common quotient gives

\[
\sum_r W(r/R)e(-r\theta)
=R\sum_m\widehat W(R(m+\theta)).
\tag{4.1}
\]

Summing the primitive numerators without imposing favorable coprimality uses only

\[
\sum_{h\bmod c}^{*}e_c(hn)=c_c(n),
\tag{4.2}
\]

where `c_c(n)` is the Ramanujan sum. Finite Fourier inversion followed by the inverse one-dimensional Poisson transform gives the exact identity

\[
\boxed{
\mathcal T_{c_1,c_2}(X_1,X_2)
=
\sum_{x\in\mathbf Z}
W(x/R)
 c_{c_1}(X_1-q_1x)
 c_{c_2}(X_2-q_2x).
}
\tag{4.3}
\]

No gcd assumption occurs in (4.3), and the common physical one-count variable remains one-dimensional.

The exact divisor identity

\[
c_c(n)=\sum_{d\mid(c,n)}d\,\mu(c/d)
\tag{4.4}
\]

also yields a double divisor/lcm expansion. G1079's blind provisional observed correctly that, when `n=0`, these divisor terms jointly reconstruct

\[
c_c(0)=\varphi(c).
\tag{4.5}
\]

This means the Ramanujan **divisor terms themselves** cannot be classified individually as small errors. It does not prevent the geometric `x\ne r_0` part of (4.3) from being small after a legal physical-first reconstruction.

**Status:** `proved_lemma / exact transform`.

---

## 5. Post-blind hostile comparison: what fails in G1018's literal promotion

After PROVISIONAL, G1079 compared against frozen G1018 and completed hostile G1078.

G1078's central objection is correct. Formula (4.3) is originally derived for a fixed **independently unfolded** G736 state. For such a state, at the distinguished geometric point `x=r_0`, the term is

\[
W(r_0/R)c_{c_1}(E_1)c_{c_2}(E_2),
\tag{5.1}
\]

not automatically

\[
W(r_0/R)\varphi(c_1)\varphi(c_2).
\tag{5.2}
\]

Equation (5.2) follows only on the physical locus `E_1=E_2=0`.

G1018 derives the all-sector transform on the unfolded state space, then specializes to `X_i=q_i r_0`, estimates `x\ne r_0` positively, and afterward restores the physical M1 envelope. That is the same quantifier switch condemned by G1016: the physical two-delta density is recovered only after cancellation across the complete delta expansion and cannot be quoted as a positive shellwise envelope once an unfolded subpiece has been isolated.

Therefore G1079 agrees with G1078 on the narrow historical statement:

\[
\boxed{
\text{G1018's literal proof does not establish an aggregate physical }Q^{-1}
\text{ deletion.}
}
\tag{5.3}
\]

This does **not** imply that no legal physical-first decomposition can prove the same target conclusion.

**Status:** hostile correction ACCEPTED.

---

## 6. G1079 physical-first redundant two-delta reconstruction

This is the new repair.

### 6.1 Fix the physical state first

Fix one already physical outer state `\omega` in the maintained M1 packet. The true common quotient `r_0` is part of this state and satisfies (2.2). Let `V` be its compact common-quotient localizer.

Insert the exact redundant identity

\[
\boxed{
V(r_0/R)
=
\sum_{x\in\mathbf Z}
V(x/R)
\delta(X_1-q_1x)
\delta(X_2-q_2x).
}
\tag{6.1}
\]

Since `q_i\ne0`, both deltas in (6.1) select the unique integer `x=r_0`. No physical `b_i`, `q_i`, row, or one-count state has been independently unfolded. The only new variable is the dummy integer `x`.

This is the key chronology change relative to G1018.

### 6.2 Expand the redundant deltas

Use Heath-Brown's Theorem 1 with circle parameter `\mathcal Q\asymp Q`:

\[
\boxed{
\delta(n)
=c_{\mathcal Q}\mathcal Q^{-2}
\sum_{c\ge1}
 h\!\left(\frac c{\mathcal Q},\frac n{\mathcal Q^2}\right)
 c_c(n),
}
\tag{6.2}
\]

where the Ramanujan sum already contains the primitive numerator sum and

\[
c_{\mathcal Q}=1+O_M(\mathcal Q^{-M})
\tag{6.3}
\]

for every fixed `M`. The primary source also gives

\[
\left|h(u,y)\right|\ll u^{-1}.
\tag{6.4}
\]

No physical sign has been touched.

### 6.3 Off-identity one-circle absolute bound

For `x\ne r_0`, put

\[
t=r_0-x\ne0.
\]

By (2.2),

\[
X_i-q_ix=q_it\ne0.
\tag{6.5}
\]

The elementary Ramanujan bound

\[
|c_c(M)|\le(c,M)
\tag{6.6}
\]

and (6.4) imply

\[
\left|
 h\!\left(\frac c{\mathcal Q},\frac{q_it}{\mathcal Q^2}\right)
 c_c(q_it)
\right|
\ll
\frac{\mathcal Q}{c}(c,q_it).
\tag{6.7}
\]

Use the exact gcd expansion

\[
(c,M)=\sum_{d\mid(c,M)}\varphi(d).
\tag{6.8}
\]

For any circle cutoff `C_{\max}` allowed by the Heath-Brown support,

\[
\begin{aligned}
\sum_{c\le C_{\max}}\frac{(c,M)}c
&=
\sum_{d\mid M}\varphi(d)
\sum_{\substack{c\le C_{\max}\\d\mid c}}\frac1c\\
&\le
\sum_{d\mid M}\frac{\varphi(d)}d
\sum_{m\le C_{\max}/d}\frac1m\\
&\ll
\tau(|M|)(1+\log C_{\max}).
\end{aligned}
\tag{6.9}
\]

On maintained compact M1 cells, `|q_it|\le N^{O(1)}` and the delta kernel has only polynomial/subpower-supported relevant circle range, so

\[
\tau(|q_it|)(1+\log C_{\max})=N^{o(1)}.
\tag{6.10}
\]

Hence the **unnormalized** one-circle absolute sum is

\[
\sum_c
\left|
 h(c/\mathcal Q,q_it/\mathcal Q^2)c_c(q_it)
\right|
\ll \mathcal Q N^{o(1)}.
\tag{6.11}
\]

After the `\mathcal Q^{-2}` normalization from (6.2), one circle contributes

\[
\ll \mathcal Q^{-1}N^{o(1)}.
\tag{6.12}
\]

Two independent copies therefore contribute, for each fixed nonzero `t`,

\[
\boxed{\ll \mathcal Q^{-2}N^{o(1)}.}
\tag{6.13}
\]

### 6.4 Sum the dummy quotient displacement

A fixed-complexity `R`-scale localizer permits `O(RN^{o(1)})` relevant integers `x`, hence nonzero `t`. Summing (6.13),

\[
\boxed{
|\mathcal R_{\rm off}(\omega)|
\ll R\mathcal Q^{-2}N^{o(1)}.
}
\tag{6.14}
\]

With `\mathcal Q\asymp Q` and `R=QK^{-o(1)}`,

\[
\boxed{
|\mathcal R_{\rm off}(\omega)|
\ll Q^{-1+o(1)}.
}
\tag{6.15}
\]

This is an **absolute per-physical-state theorem**. It is not a ratio against an unfolded `Q^4` baseline and needs no shellwise transfer assumption.

### 6.5 Restore the genuine physical envelope only now

Only after (6.15) has been proved do we discard the still-live physical signs for this already-small component. Applying the genuine physical state mass (2.4) gives

\[
\boxed{
\mathcal M_{\rm off}
\ll ARK^2Q^{-1+o(1)}.
}
\tag{6.16}
\]

No sign is reused after positivity. The exact physical one-count was present from the start of Section 6 rather than imported afterward.

**Status:** NEW `proved component deletion`, using the frozen physical M1 envelope and the directly audited Heath-Brown delta theorem.

---

## 7. Why this does not contradict G1016/G1078

G1016/G1078 forbid the inference

> local bound for a subpiece of an **independently unfolded** delta packet + outer absolute values ⇒ physical `ARK^2` bound.

G1079 does not make that inference. Its order is:

1. fix an actual physical state and its true common quotient;
2. insert the exact redundant identity (6.1);
3. expand only that identity into circle/Ramanujan pieces;
4. prove the off-identity absolute bound state-by-state;
5. take the physical outer absolute envelope only after the fixed power has already been obtained.

Thus every state being summed in the final positive envelope was physical before the new circle decomposition existed.

For the **complete unpartitioned** expansion, there is an additional sanity check: when `t\ne0`, the full one-circle sum in (6.2) is exactly `\delta(q_it)=0`, so the complete off-identity contribution cancels identically. The value of (6.14) is that it controls the relevant fixed-complexity/dyadic circle pieces absolutely, without needing cancellation across all circle cells.

G1079 therefore accepts the hostile diagnosis of G1018's original proof while supplying a distinct legal proof of the target geometric-descendant deletion.

---

## 8. What survives on the identity trace

At `x=r_0`, both Ramanujan arguments are zero. For fixed circle moduli,

\[
\boxed{c_{c_i}(0)=\varphi(c_i).}
\tag{8.1}
\]

After the standard circle normalization, this yields the same positive local-density factor identified by G1018:

\[
\boxed{
\rho(c_1,c_2)
=
\frac{\varphi(c_1)}{c_1}
\frac{\varphi(c_2)}{c_2},
}
\tag{8.2}
\]

with all remaining delta/localizer normalization carried in the inherited smooth coefficient. If `(c_1,c_2)=1`, (8.2) reduces to

\[
\frac{\varphi(c_1c_2)}{c_1c_2}.
\tag{8.3}
\]

Shared-circle sectors therefore change local density but do not create a new cancellation sign. They cannot be deleted wholesale: the identity orbit exists in every sector.

The repaired all-sector frontier is consequently the identity/local-density physical covariance with both Möbius signs, both centered-semiprime structures, the exact common one-count, and all live auxiliary signs retained. G1020 later sharpens the internal centered-semiprime insertion structure, but G1079 does not claim that covariance theorem.

**Status:** exact identity coefficient; remaining covariance OPEN.

---

## 9. Fixed-power conversion

Write

\[
K=N^{\kappa+o(1)},
\qquad 0<\kappa<\frac1{12}
\]

on a compact strict-M1 cell and `Q=N^{1/2}`. Then

\[
Q^{-1}=N^{-1/2}=K^{-1/(2\kappa)+o(1)}.
\tag{9.1}
\]

Since `\kappa<1/12`,

\[
\frac1{2\kappa}>6,
\]

so

\[
\boxed{Q^{-1}\le K^{-6+o(1)}}
\tag{9.2}
\]

at fixed-power resolution, with strict improvement away from the endpoint. The exact numerical exponent is not important; any fixed negative `K` power suffices for this component.

---

## 10. Primary-source audit

The only external theorem used positively by G1079 is:

D. R. Heath-Brown, *A New Form of the Circle Method, and its Application to Quadratic Forms*, Journal für die reine und angewandte Mathematik **481** (1996), 149–206, Theorem 1, DOI `10.1515/crll.1996.481.149`.

The cached primary text was read directly. Its Theorem 1 states the exact one-dimensional delta representation with primitive numerator sum, smooth `h`, `c_Q=1+O_N(Q^{-N})`, and the bound `h(x,y)\ll x^{-1}` used in Section 6. G1079 applies two independent copies; it does not claim a native two-dimensional theorem in the source.

A fresh 2026-09-02 current-status search found the article still listed by the Oxford University Research Archive and the current De Gruyter/Brill article page under the same DOI. A targeted search for an erratum, correction, or withdrawal affecting this theorem did not surface one. This records the search result only; it is not a mathematical assertion that no correction could exist anywhere.

No other external theorem is promoted positively in G1079.

---

## 11. Finite diagnostics

`outputs/G1079/CHECKER.py` is standard-library only. It tests finite algebraic identities, not the asymptotic theorem. Current run:

```text
PASS all-sector lcm resonance identities 20000
PASS Ramanujan primitive/divisor identities 2759
PASS physical-first dummy quotient uniqueness 10000
PASS dyadic weighted-gcd bounds 30000 max_ratio 0.281785
PASS physical identity/offidentity algebra 10000
PASS strict-M1 exponent conversion Q^-1 is stronger than K^-6
G1079_CHECKER=PASS
```

The checker verifies:

- the lcm resonance identity (3.4) in arbitrary gcd sectors;
- the primitive Ramanujan sum/divisor identity and `c_c(0)=\varphi(c)`;
- uniqueness of the dummy physical quotient in (6.1);
- a finite dyadic version of the weighted gcd estimate used in (6.9);
- identity/off-identity algebra;
- the strict-M1 exponent conversion.

**Status:** diagnostic only; proofs are Sections 3–9.

---

## 12. Claim ledger

| Claim | G1079 status |
|---|---|
| fixed adversarial even `N`; no target averaging | **PASS** |
| STRICT BLIND fence before PROVISIONAL | **PASS** |
| arbitrary-sector lcm resonance (3.3)–(3.5) | **PROVED** |
| exact all-sector Ramanujan trace (4.3) | **PROVED** |
| Ramanujan divisor terms individually constitute small errors on physical identity | **NO; false framing** |
| G1018 geometric identity means `x=r_0`, not divisor pair `(1,1)` | **TERMINOLOGY REPAIRED** |
| G1018 literal unfolded-to-physical `Q^{-1}` promotion | **NOT PROVED / hostile G1078 accepted** |
| G1078 fixed-physical-state gcd calculation | **PASS** |
| physical-first redundant two-delta identity (6.1) | **PROVED EXACT** |
| one-circle nonzero-displacement absolute amplitude `\ll Q^{-1+o(1)}` | **PROVED** |
| two-circle per-displacement amplitude `\ll Q^{-2+o(1)}` | **PROVED** |
| complete geometric `x\ne r_0` remainder per physical state `\ll Q^{-1+o(1)}` | **PROVED** |
| aggregate physical off-identity component `\ll ARK^2Q^{-1+o(1)}` | **PROVED COMPONENT DELETION** |
| proof uses unfolded shellwise physical envelope after positivity | **NO** |
| physical Möbius/kappa/root-number signs reused after positivity | **NO** |
| non-favorable circle sectors all negligible | **NO; identity orbit survives** |
| normalized identity density is product `phi(c1)/c1 * phi(c2)/c2` | **PROVED EXACT at identity trace** |
| all-sector identity/local-density four-structure covariance has fixed power | **OPEN** |
| whole M1 | **OPEN** |
| binary Goldbach | **OPEN** |

---

## 13. Provenance

### Strict-blind inputs read before PROVISIONAL

- `00_RESEARCH_PROTOCOL.md`
  SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.
- `tasks/G1079.md`
  `fd900876ebf5251f2078d3a828e36aff75dd75b386a753e3406be01777a4b107`.
- `outputs/G736/RESULT.md`
  `c2f245649a32b28e94f8e1ff2ea04996bd4be29c37df6d23548396901512fbd8`.
- `outputs/G710/RESULT.md`
  `9fda57dd2033d4921c86d3923e12d2255ce8932a94191eb2b17de00aaa895a4b`.
- `outputs/G678/RESULT.md`
  `54976b7e58c124baf65da0c4bb326d084aebfbeec4d75a7fb3c2040ea1157022`.
- Heath-Brown primary PDF
  `1183e4e349e80e8e3c7e0a99dc13d4c234ab609c9fcf1b85a00f4da8519d6814`.
- cached primary text extraction
  `9b919e2d452bd3a4cd22de57f5e630cf4a9bf139856dd57ab096a795a732df38`.

### Post-PROVISIONAL comparison only

- frozen `outputs/G1018/RESULT.md`
  `dcf11f16183736e70989dece76f124759060ab5781dda4f9a7fc0335ddd2262f`.
- frozen `outputs/G1020/RESULT.md`
  `810d7d6cf67736884a55579c2806b57688dd610f6ab801085e5694204481da34`.
- frozen hostile `outputs/G1016/RESULT.md`
  `89455220c28f216b87849f4989eb9f89be303fac41f4b4f117ffdd3ace7181fa`.
- frozen hostile `outputs/G1078/RESULT.md`
  `1bbdb38021c22dc22eb5b509f0be5ba466512b0b560d2dd5fefa16738d50874d`.
- `synthesis/PARENT_ROUTE_432_M1_wave37_hostile_downgrade_and_candidate_bypass.md`
  `d77990de79585ef9ec291ecf9710009803c02f4056aa83513cdca7f5cd46147a`.
- `synthesis/PARENT_ROUTE_433_wave37_maintained_frontier.md`
  `1cafbec8ebfed389930d784aa7e5a3082505848018ebfb24d2eb980bb8b0d910`.

No Lean/lake. No push. All G1079 writes are confined to `outputs/G1079`.

---

## Parent-facing bottom line

G1079 changes the status of the Wave37 all-sector Ramanujan bypass in a precise way.

The **local all-sector transform** of G1018 is correct. The **literal physical promotion** in G1018 is not: hostile G1078 correctly detects the same unfolded-shell transfer gap as G1016.

But that does not force the restoration gate to remain open. Reorder the operation: begin on an already physical M1 state, insert a redundant two-delta resolution only in a dummy common quotient, perform the Ramanujan/circle decomposition there, and bound `x\ne r_0` before any physical outer positivity. The off-identity packet is then pointwise `Q^{-1+o(1)}` per physical state and hence

\[
\boxed{\mathcal M_{\rm off}\ll ARK^2Q^{-1+o(1)}.}
\]

So the nonidentity **geometric** descendants are fixed-power deletable after a legal physical restoration. The survivor is the `x=r_0` identity/local-density packet, not an extra bad-sector species.

What remains is still the hard signed covariance: the all-sector identity/local-density two-Möbius/two-centered-semiprime M1 core (with later G1020 centering refinements if integrated by the parent).

\[
\boxed{\textbf{M1 remains OPEN. Binary Goldbach remains OPEN.}}
\]
