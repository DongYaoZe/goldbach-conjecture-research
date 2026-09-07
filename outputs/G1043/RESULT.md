# G1043 RESULT — Unified pre-Cauchy theorem for A0 and post-4/7

## Executive verdict

**Status: NEW EXACT PRETRACE REDUCTION + FULL HALF-MATERIAL RECOVERY + SHARP FULL-VECTOR OBSTRUCTION; THE MISSING COVARIANCE THEOREM ITSELF IS NOT PROVED.**

For one fixed adversarial sufficiently large even target `N`, the common physical packet that later produces both prime-residual `A0` and the post-`4/7` Irving wall can be reorganized *before* destructive Cauchy as follows.

Let

`P=N^beta`, `Q=N^{1/2}`, `H=P/Q=N^{beta-1/2}`,

on a compact cell `K subset (9/16,7/12)`.

1. Apply Vaughan to the hard prime variable with cutoff `U0=H`. This is source-legal because `H<=P^{1/3}` throughout the strip.
2. The resulting Type-I contribution is

   `<< P + Q^{3/2}H = N^beta + N^{beta+1/4}`,

   whose top exponent is `5/6`. Hence the old post-`4/7` Type-I wall disappears completely in this reorientation.
3. Every Type-II atom can be oriented as `uv~P` with

   `H<=U<=P^{1/2}`, `V=P/U<=Q~q`.

   Complete only `v`, not the entire hard-prime vector. The exact fixed-`q` packet becomes

   `T_q = (1/(Hq)) sum_{z,k mod q} Gamma_q(z) Bhat_q(k) S(z,k;q)`,      (1)

   where

   `Gamma_q(z)=sum_{h,u: Nh \bar u == z (mod q)} A_q(h,u)`

   is a **physical ratio-residue vector** and `Bhat_q` is the finite Fourier transform of the complementary Vaughan factor.
4. After discarding only a power-harmless set of moduli with `(N,q)>N^{1/8}`, congruence collisions in `Gamma_q` lift on every compact strict cell to the exact integer equation

   `h1 u2 = h2 u1`.

   Consequently

   `||Gamma_q||_2^2 << H U N^{o(1)}`,

   while Parseval gives

   `||Bhat_q||_2^2 << q V N^{o(1)}`.
5. The complete Kloosterman matrix

   `K_q(z,k)=S(z,k;q)`

   has exact operator norm

   `||K_q||_{2->2}=q`.      (2)

   This is not just an upper bound: an additive-character vector on a fixed unit saturates it. Therefore **no coefficient-uniform `q^{1-delta}` improvement for arbitrary complete vectors can exist**.
6. Since `UV=P=Hq`, the physical energy product is

   `||Gamma_q||_2 ||Bhat_q||_2 << Hq N^{o(1)}`.

   Combining with (1) and (2) gives the neutral estimate

   `|T_q| << q N^{o(1)}`,

   which restores globally to the exact neutral line `N^{1+o(1)}` under the frozen physical normalization.

This independently recovers the entire `H^{-1/2}` material factor whose absence was isolated in frozen G980. But the recovery is completely spent returning from `N H^{1/2}` to `N`; it does not yet delete the packet.

The **weakest sufficient successor theorem** is therefore not another generic Kloosterman norm estimate. It is a coefficient-specific **physical pre-Cauchy covariance theorem** for the actual pair `(Gamma_q,Bhat_q)`, preferably aggregated over the still-signed physical moduli before positivity:

`|(1/H) sum_{q in Q_phys} (b_q/q) sum_{z,k} Gamma_q(z) Bhat_q(k) S(z,k;q)|`

`<<_K N H^{-theta} N^{o(1)}`      (UPC)

for any fixed **incremental** `theta>0`.

On a compact cell, `H^{-theta}=N^{-theta(beta-1/2)}` supplies a fixed power saving. Thus **any new incremental `theta>0` suffices** after the exact G1043 reduction.

This must not be confused with the frozen legacy total-material ledger, where

`Theta_req(beta)=(7beta-4)/(2beta-1)`

and `Theta=1/2` is needed to reach strict `beta<7/12`. G1043 has already recovered that half-material resource and spent it reaching neutral; the remaining theorem needs only a positive *additional* theta.

Because UPC acts before the destructive split, it would delete the common physical ancestor and hence:

- the post-`4/7` wall is already absent at Type I;
- prime-residual `A0` is never created as a later positive descendant.

No post hoc `A0` cancellation is claimed.

**Goldbach remains OPEN.**

---

## 1. Provenance and status gate

### Frozen proved project input

Positive project inputs were taken only from read-only, hash-matching accepted results:

- G857 — `04ee918ddbda38afd7feb2c9d839015ecc2a904e842aac05827f06abca885889`;
- G858 — `62572c7698d43f8f00a927d3c7c8678613ac815e6e888b05e32e0d714b25667f`;
- G912 — `e9d589cd84454a9891bffae1348ddd5c8d7639d7e570fd9deaf48836293d3d31`;
- G917 — `4e52a483670fe19f71d3daf0fd205dff35663a9dae828f9ff742f834ecd2c6d5`;
- G919 — `2fa0624219a34d52103900431b7a78c30800d42eb1822131bf06410bf377b7da`;
- G923 — `d5b5ff1449fe52bb05923e7fad16c39d256efef2b47e15a462b9afdb758b6d69`;
- G924 — `acb3adfe2179229c8f45fcd5327e8ae8a42aff401cd8d57a6c6a49208561f3e8`;
- G980 — `e601acafdb44158e260c5610a0f593462c029705011e8893e0625f14c8d6e616`.

The frozen facts used are:

- exact physical one-count and coefficient separation before destructive Cauchy;
- the pre-split reciprocal packet

  `(1/H) sum_h c_h sum_{q~Q} b_q sum_{n~P} Lambda(n)e_q(Nh\bar n)`;
- no hidden nonexceptional hard-variable selector after exact decomposition;
- exact prime-residual chronology and the fact that `A0` is a post-split descendant with no reusable sign after positivity;
- identification of `A0` and the post-`4/7` wall as descendants of the same ancestor;
- the legacy total-theta frontier;
- G980's neutral-line calibration for direct complete hard-prime restoration.

### Unfinished siblings

G981 and G1033 were inspected only as unfinished comparisons. Neither had the accepted read-only+sidecar state at the time of inspection. No statement below depends positively on them.

### Primary literature used

Irving, *Average Bounds for Kloosterman Sums Over Primes*, arXiv:1301.6372, was read from the cached primary TeX `outputs/G584/sources/irving_1301.6372.tex`, SHA-256

`23B836B587BC53733BAA04A97F37615CF9C96AD5095E58E7E00642F9CA2F4C8E`.

The positively used source facts are:

- Vaughan may be arranged with cutoff `U<=x^{1/3}`;
- Type I has short factor `L<=U`;
- Type II occupies `U<=L<=x/U`;
- the product restriction can be removed by Fourier analysis;
- the relevant Type-I bound is

  `sum_{q~Q} max |W_{a,q}| << (LM+Q^{3/2}L)Q^eps`.

The live arXiv record was rechecked on 2026-09-03; no withdrawal/correction notice was observed.

Blomer–Pascadi, *Bilinear forms with Kloosterman sums via quadratic characters*, arXiv:2607.24311, was read from the primary local source `literature/blomer_pascadi_2607.24311/main.tex`, SHA-256

`77E8455FE4CC18F7D58AA0DA9950023F093A8A300EF5538DA92682473E840400`.

It is used only to audit the current theorem boundary, not as G1043's positive engine. Its checked complete/long-vector coefficient-uniform regime does not supply the physical covariance (UPC) below. The live arXiv record was rechecked on 2026-09-03; no withdrawal/correction notice was observed.

---

## 2. The two theta scales

This task has two different theta parameters.

### Legacy total theta

Frozen G924 gives

`Theta_req(beta)=(7beta-4)/(2beta-1)`.

Thus

- `Theta_req(4/7)=0`;
- `Theta_req(7/12)=1/2`.

So a total legacy material gain `H^{-1/2}` reaches the full strict strip.

### New incremental theta

G1043's exact one-factor/ratio reduction recovers that whole `H^{-1/2}` resource but uses it to return to the neutral line. Therefore the new missing theorem is measured *after* this recovery. Its parameter `theta` is incremental, and any fixed `theta>0` suffices on a compact strict cell.

These statements are consistent, not contradictory.

---

## 3. Legal Vaughan cutoff removes the post-4/7 Type-I wall

Set

`U0=H=N^{beta-1/2}`.

Irving's cutoff condition `U0<=P^{1/3}` becomes

`beta-1/2 <= beta/3`,

or `beta<=3/4`, valid throughout the target strip.

Moreover

`P/H=Q`.

Hence every Type-II term can be oriented with

`H<=U<=P^{1/2}`, `V=P/U<=Q~q`.

For Type I, Irving's bound gives

`P+Q^{3/2}H`.

The second exponent is

`3/4 + beta-1/2 = beta+1/4`.

At `beta=7/12` this is `5/6`. Therefore Type I has a uniform power margin on every compact `K subset (9/16,7/12)`.

This is the first decisive simplification: the historical `4/7` wall is no longer a Type-I obstruction in the reoriented pre-Cauchy route.

---

## 4. Exact pre-Cauchy Type-II normal form

For a fixed physical modulus `q~Q`, a Type-II atom has the shape

`T_q(U,V)=(1/H) sum_h sum_{u~U} sum_{v~V} A_q(h,u)B_q(v)e_q(Nh\overline{uv})`.

Because `V<=q`, complete only `v`. Define

`Bhat_q(k)=sum_{v~V,(v,q)=1} B_q(v)e_q(-kv)`.

Finite Fourier inversion gives

`T_q=(1/(Hq)) sum_{h,u} sum_{k mod q} A_q(h,u)Bhat_q(k)S(k,Nh\bar u;q)`.

Using `S(a,b;q)=S(b,a;q)`, define

`Gamma_q(z)=sum_{h,u:Nh\bar u==z (mod q)} A_q(h,u)`.

Then exactly

`T_q=(1/(Hq)) sum_{z,k mod q} Gamma_q(z)Bhat_q(k)S(z,k;q)`.      (4.1)

This identity is before destructive Cauchy and before positivity. The physical modulus sign `b_q` is still available at aggregate level exactly once.

---

## 5. Physical ratio energy

Parseval gives

`||Bhat_q||_2^2 << qV N^{o(1)}`.      (5.1)

For `Gamma_q`, split according to `d=(N,q)`.

If `d>N^{1/8}`, the number of relevant fixed-target moduli is divisor-sparse. A trivial bound contributes at most

`N^{beta+3/8+o(1)}`,

whose top endpoint is `N^{23/24+o(1)}`. Hence these moduli are power harmless.

For `d<=N^{1/8}`, a collision in `Gamma_q` implies

`q/d | h1u2-h2u1`.      (5.2)

After the standard rapidly decaying Poisson truncation `|h|<=H(log N)^B`, one has

`|h1u2-h2u1| << H P^{1/2}(log N)^B = N^{3beta/2-1/2}(log N)^B`.

For every compact strict `beta<7/12`,

`3beta/2-1/2 < 3/8`,

while `q/d >= N^{3/8}` up to dyadic constants. Thus (5.2) lifts to the exact integer equality

`h1u2=h2u1`.      (5.3)

The multiplicative energy of this ratio relation is

`<< HU N^{o(1)}`,

by parameterizing primitive ratios and summing the squared multiplicities. Consequently

`||Gamma_q||_2^2 << HU N^{o(1)}`.      (5.4)

---

## 6. Sharp generic obstruction: the complete Kloosterman norm is exactly q

Let

`K_q(z,k)=S(z,k;q)`

on all residues modulo `q`. Since

`S(z,k;q)=sum_{x in (Z/qZ)^x} e_q(zx)e_q(kx^{-1})`,

`K_q` factors through two unnormalized complete Fourier transforms and a unit-coordinate restriction/permutation, so

`||K_q||_{2->2}<=q`.

This is sharp. For a unit `x0`, take

`beta_k=q^{-1/2}e_q(-kx0^{-1})`.

Then `||beta||_2=1`, and complete orthogonality selects `x=x0`, yielding

`(K_q beta)_z=sqrt(q)e_q(zx0)`,

whose norm is `q`. Therefore

`||K_q||_{2->2}=q`.      (6.1)

**Consequences.** Any theorem asserting

`|<alpha,K_q beta>| << q^{1-delta}||alpha||_2||beta||_2`

for all complete vectors and fixed `delta>0` is false. The missing saving must exploit the actual arithmetic geometry of `(Gamma_q,Bhat_q)`, the still-signed cross-modulus aggregate, or another structure that excludes the saturating vectors.

This is the sharpest exact obstruction found in G1043.

---

## 7. Exact recovery of the full half-material factor

From (5.1), (5.4), `UV=P`, and `P=Hq`,

`||Gamma_q||_2||Bhat_q||_2`

`<< sqrt(HU) sqrt(qV) N^{o(1)}`

`=sqrt(HqP)N^{o(1)}`

`=Hq N^{o(1)}`.      (7.1)

Combining (4.1), (6.1), and (7.1):

`|T_q| << (1/(Hq)) * q * Hq * N^{o(1)}`

`<< qN^{o(1)}`.      (7.2)

Under the same physical restoration already frozen in G923/G980, this is exactly the neutral global line

`N^{1+o(1)}`.

Frozen G980 had isolated the direct-completion loss `NH^{1/2}` and the need for `H^{-1/2}` merely to return to `N`. Equation (7.2) shows that the legal one-factor completion plus physical ratio-energy compression recovers that entire half-material factor without any unproved theorem.

But it reaches only neutral. A further saving is still required.

---

## 8. Weakest sufficient successor theorem

The natural pointwise version would be:

### UPC-point(theta)

For the actual physical vectors arising above,

`|sum_{z,k} Gamma_q(z)Bhat_q(k)S(z,k;q)|`

`<< qH^{-theta}||Gamma_q||_2||Bhat_q||_2N^{o(1)}`,

with fixed `theta>0`.

However the **weaker and preferable** statement is aggregate, because it retains the physical `q`-sign before positivity and avoids contradicting the exact full-vector norm:

### UPC-agg(theta)

For every compact `K subset (9/16,7/12)`, after exact one-count, Abel separation, Vaughan cutoff `U0=H`, and finite atom decomposition,

`|(1/H) sum_{q in Q_phys} (b_q/q) sum_{z,k} Gamma_q(z)Bhat_q(k)S(z,k;q)|`

`<<_K N H^{-theta}N^{o(1)}`      (8.1)

for some fixed `theta>0`.

This is the sharp successor target.

### Why any theta>0 suffices

Let

`eta_K=min_{beta in K}(beta-1/2)>0`.

Then

`H^{-theta}=N^{-theta(beta-1/2)}<=N^{-theta eta_K}`.

Thus (8.1) gives a fixed power margin `N^{1-c_K}` with

`c_K=theta eta_K>0`.

Equivalently, since `q=N^{1/2}`,

`H^{-theta}=q^{-delta}`, `delta=theta(2beta-1)>0`.

Therefore the required **incremental** covariance exponent is simply

`theta>0`.

No `theta=1/2` is needed at this stage; that half-material resource has already been recovered exactly in Section 7.

---

## 9. Simultaneous effect on A0 and the post-4/7 wall

The unification is architectural and exact.

### Post-4/7

The cutoff `U0=H` makes the Type-I contribution power harmless through strict `beta<7/12`. Thus the old Irving Type-I exponent no longer creates a `4/7` wall in this normal form.

### Prime-residual A0

Frozen G917/G924 identify prime-residual `A0` as a nonzero-shift descendant that appears only after the physical packet has been destructively split and positivity has spent its sign structure.

UPC is applied at (4.1), before that event. If UPC deletes the pre-split packet, `A0` is never generated. This is a bypass, not a claimed post hoc cancellation.

### Chronology/sign audit

- one fixed target `N` only;
- exact `q=rp` physical one-count preserved;
- Mobius/kappa/root-number factors stay in their frozen chronology;
- the physical coefficient `b_q` may be used once by UPC before positivity;
- no sign is resurrected after a positive bound;
- no target averaging;
- no Lean/lake;
- no push.

---

## 10. Current theorem boundary

The checked Irving source supplies exactly the legal Vaughan and Type-I tools needed for the reorientation.

The checked Blomer–Pascadi 2026 source gives powerful bilinear Kloosterman bounds in structured interval regimes, including square-root-scale improvements, but it does not automatically yield a power improvement for arbitrary complete `q`-vectors. Section 6 proves that no such arbitrary-vector improvement can exist in the first place.

Thus a successful next theorem must be explicitly **physical**: it must see the ratio vector `Gamma_q`, the prime/Vaughan Fourier vector `Bhat_q`, cross-`q` arithmetic, or another invariant excluding the exact saturating additive-character directions.

No checked primary theorem in this task proves UPC-point or UPC-agg.

---

## 11. Diagnostics

`CHECKER.py` verifies the exponent algebra and finite norm saturation. The expected diagnostic output is:

`G1043_DIAGNOSTICS=PASS`

`theta_total_legacy: 0 at 4/7, 1/2 at 7/12`

`typeI_reoriented_top_exponent=5/6`

`bad_target_gcd_top_exponent=23/24`

`ratio_lift_top_exponent=3/8 (strictly below on compact cells)`

`full_kloosterman_operator_norm_saturation=PASS`

`remaining_incremental_theta: any fixed theta>0 on compact cells`

The finite matrix tests are diagnostics; the norm identity itself is proved exactly in Section 6.

---

## 12. Claim ledger

### Proved exactly in G1043

- cutoff `U0=H` is Vaughan-admissible in the entire target strip;
- Type-I top exponent becomes `5/6`;
- one-factor completion gives the exact pre-Cauchy ratio/Fourier Kloosterman form;
- large fixed-target gcd moduli contribute at most exponent `23/24` at the top;
- good-gcd residue collisions lift to integer ratio equality on compact strict cells;
- physical ratio energy is `HU N^{o(1)}`;
- complete Kloosterman operator norm is exactly `q`;
- the exact ratio reduction recovers the entire `H^{-1/2}` material loss and reaches the neutral line;
- after that recovery, any fixed incremental `theta>0` in UPC is sufficient.

### Frozen input

- physical pre-split packet, one-count, chronology and sign rules;
- common-ancestor relation of `A0` and post-`4/7`;
- legacy total-theta frontier;
- direct-completion neutral calibration.

### Literature

- Irving Vaughan/Type-I facts stated above.

### Still candidate / missing theorem

- UPC-point(theta);
- UPC-agg(theta).

Neither is claimed proved.

---

## 13. Parent-facing conclusion

G1043 sharpens the program in three ways.

First, the old `4/7` wall is not intrinsic to the common ancestor: a legal Vaughan cutoff at the material scale `H` makes Type I harmless all the way to strict `7/12`.

Second, the exact one-factor completion and ratio-energy argument recovers the whole half-material loss previously thought to require a new theorem. The route now lands exactly on the neutral line.

Third, the remaining obstruction is sharply localized. A generic full-vector Kloosterman power saving is mathematically impossible because the complete operator norm equals `q`. The next theorem must exploit the **specific physical covariance** of the ratio vector and complementary Fourier vector, ideally in the signed aggregate before positivity.

After this reduction, the sufficient new strength is minimal in exponent terms: **any fixed incremental `theta>0` on compact beta-cells**.

If such a theorem is proved, it would delete the common pre-Cauchy ancestor, simultaneously bypassing prime-residual `A0` and the post-`4/7` route obstruction.

It is not proved here.

**Goldbach remains OPEN.**
