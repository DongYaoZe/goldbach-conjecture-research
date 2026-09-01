# G837 RESULT — weighted-q coherent twisted-Ramanujan large sieve for I30

Date: 2026-09-01
Durable logical session: `s_c3c5354056974f1ddb98c246`

## Verdict

\[
\boxed{\textbf{NEW q-COHERENT BESSEL/LARGE-SIEVE LEMMA + POWERFUL-OVERLAP SUPPORT GAIN; FULL I30 ENDPOINT STILL OPEN}}
\]

G837 proves an elementary but useful weighted-`q` theorem at exactly the local interface isolated by Route391/G749: **first keep the common DFI `q` and perform the exact product-character `r` transform; only then take a positive norm over the `q` family.**

For a Dirichlet character `psi (mod q)` define the normalized common-`r` transform

\[
\boxed{
R_q(d;\psi)
:=\frac1q\sum_{r\bmod q}^{*}\overline{\psi(r)}e_q(-rd).
}
\tag{0.1}
\]

The new pointwise arithmetic estimate is

\[
\boxed{
|R_q(d;\psi)|^2\le \frac{(q,d)}q
}
\tag{0.2}
\]

for every nonzero integer `d`, uniformly for primitive or imprimitive `psi`. Consequently, on every dyadic block `q\asymp Q`, for an arbitrary choice of one character `psi_q` at each `q`,

\[
\boxed{
\sup_{d\ne0}\sum_{q\asymp Q}|R_q(d;\psi_q)|^2
\ll \tau(|d|)=P^{o(1)}.
}
\tag{0.3}
\]

Thus the common `q` family is a Bessel family **after the exact product-character `r` transform**, with no factor `Q`.

More generally, let `A_q` be any finite channel set, let `lambda_{q,a}` be scalar packet weights satisfying

\[
\sum_{a\in A_q}|\lambda_{q,a}|^2\le M
\tag{0.4}
\]

uniformly on the dyadic/valuation cell, and let `X_{q,a}(d,k)` be arbitrary vectors in a Hilbert space. No regularity, averaging, or independence in `d` or `k` is assumed. Then

\[
\boxed{
\sum_{d\ne0,k}
\left\|
\sum_{q\asymp Q}\sum_{a\in A_q}
\lambda_{q,a}R_q(d;\psi_{q,a})X_{q,a}(d,k)
\right\|^2
\ll P^{o(1)}M
\sum_{q,a,d,k}\|X_{q,a}(d,k)\|^2.
}
\tag{0.5}
\]

This is the requested **weighted-`q` coherent large-sieve/energy estimate** at the product-character layer. It keeps `q,r,d,k` in one estimate: `r` is not positivity-erased but is summed exactly into (0.1); `q` is still inside the left-hand amplitude; `d` is retained pointwise through `(q,d)`; and `k` is an arbitrary untouched Hilbert coordinate.

A blind positive split of the same dyadic `q` family would normally permit a factor `#\{q\asymp Q\}=Q^{1+o(1)}`. Equation (0.5) removes that `Q` tax at this exact interface.

However this does **not** close I30. At `Q=P^{\alpha+o(1)}` the largest possible recovered q-family factor is `P^\alpha`; since `\alpha\le1/2`, the top DFI block supplies at most `P^{1/2+o(1)}`. The hostile-certified I30 deficit is

\[
P^{1/2+2\delta},
\]

so even the ideal attachment of (0.5) still leaves a required

\[
\boxed{P^{2\delta-o(1)}}
\tag{0.6}
\]

from the genuinely nonseparable pair/common-`k` geometry already exposed by G792. This limitation is sharp: a single principal-character `q_0` channel supported on `q_0\mid d` has `|R_{q_0}(d;1)|\asymp1`, so no uniform extra `P^{-\varepsilon}` can come from the `q,r,d` transform alone.

G837 also proves a **positive-safe overlap reserve**. After discarding the exact Gauss magnitude but preserving its zero support, define the forced support divisor `h(q,psi)` prime by prime. If `p^e||q` and the local conductor of `psi` is `p^t`, set

\[
v_p(h)=
\begin{cases}
e-t,&t>0,\\
e-1,&t=0.
\end{cases}
\tag{0.7}
\]

Then

\[
R_q(d;\psi)\ne0\implies h(q,\psi)\mid d.
\tag{0.8}
\]

For any channel sector with `h(q,psi)\ge H`, the number of simultaneously active `q\asymp Q` at a fixed nonzero `d` is

\[
\boxed{
\ll P^{o(1)}\left(\frac QH+1\right).
}
\tag{0.9}
\]

Hence even after the normalized Gauss magnitude is lost, exact support alone reduces a blind `Q`-Cauchy cost by a factor `H` when `1\ll H\le Q`.

If

\[
g=(q,S_+,S_-),
\]

then the Route391 residual-conductor relation implies universally

\[
\boxed{
h(q,\psi)\ge \frac{g}{\operatorname{rad}(g)}}
\tag{0.10}
\]

and, on channels locally nonprincipal at every prime contributing to `g`, the stronger `h\ge g` holds. Therefore a **powerful common-overlap sector** with

\[
\frac{g}{\operatorname{rad}(g)}\ge P^\eta
\]

has a rigorous positive-safe `P^\eta` q-incidence gain. A squarefree common overlap does not automatically give this support-only power; this is an important guardrail.

The theorem does not apply to a completely arbitrary `r,d`-dependent pair kernel. Indeed, if one allows

\[
\mathcal P_{q,r,d,k}=e_q(rd)Y_{q,d,k},
\]

then the DFI phase cancels exactly and

\[
\frac1q\sum_{r\bmod q}^{*}e_q(-rd)\mathcal P_{q,r,d,k}
=\frac{\varphi(q)}qY_{q,d,k},
\]

so all q channels can align. Thus the product-character isolation certified locally by G743/G748/G749 is an essential hypothesis; G837 is **not** a black-box estimate for the unreduced G744/G792 moving pair operator.

Accordingly:

\[
\boxed{\textbf{I30 remains OPEN. Goldbach remains OPEN.}}
\]

---

## 1. Certified starting interface

G837 uses the hostile-certified Route391 statement:

- the repaired local character/cusp packet is power-neutral only while the common DFI variables remain coherent;
- the theorem-facing object must preserve `q,r,d,k` jointly or prove an equivalent weighted-`q` estimate before positive `q` separation;
- the physical raw/target ledger remains
  \[
  \mathcal E_{\rm raw}=P^{6+o(1)},
  \qquad
  \mathcal E_{\rm target}=P^{11/2-2\delta+o(1)};
  \]
- therefore the worst remaining deficit is `P^{1/2+2delta}`.

Frozen G743/G748/G749 establish the local product-character fact used here. After the two repaired character packets are multiplied, their dependence on the common DFI unit residue is one Dirichlet character `psi` on a divisor of the common `q`. The exact normalized `r` transform is (0.1). G749's global warning is precisely that the `q` family must not first be Cauchy-separated.

Frozen G792/G793 are also respected: G792 preserves the full common DFI channel inside a nonseparable pair pretrace but does not prove a power endpoint; G793 rules out obtaining the missing power by phase-blind PSD/Schur repackaging.

No target averaging is introduced. The physical I30 far core has `d\ne0`; the exceptional `d=0` point is not part of the theorem application and, correctly, (0.3) would fail there because every principal `q` can have `|R_q(0;1)|\asymp1`.

---

## 2. Exact prime-power transform

Let

\[
p^e\Vert q
\]

and let the local component of `psi` have primitive conductor `p^t`, where `0\le t\le e`.

### 2.1 Nonprincipal local character: `t>0`

Lift the primitive parent `psi* (mod p^t)` to modulus `p^e`. Writing a unit modulo `p^e` as a unit class modulo `p^t` plus a lift variable gives

\[
\sum_{r\bmod p^e}^{*}\overline\psi(r)e_{p^e}(-dr)=0
\]

unless

\[
p^{e-t}\mid d.
\]

If `d=p^{e-t}d_0`, the remaining primitive Gauss sum vanishes when `p\mid d_0`; when `(d_0,p)=1`, it has magnitude `p^{t/2}` and the lift multiplicity is `p^{e-t}`. Therefore

\[
\boxed{
R_{p^e}(d;\psi)=0
\quad\text{unless}\quad
v_p(d)=e-t,
}
\tag{2.1}
\]

and on the live layer

\[
\boxed{|R_{p^e}(d;\psi)|^2=p^{-t}.}
\tag{2.2}
\]

This is the same exact selector used in G743/G748/G749, re-derived here because it is the input to the q-large-sieve proof.

### 2.2 Principal local character: `t=0`

The transform is the normalized Ramanujan sum:

\[
R_{p^e}(d;1)=\frac{c_{p^e}(d)}{p^e}
=
\begin{cases}
0,&v_p(d)<e-1,\\
-1/p,&v_p(d)=e-1,\\
1-1/p,&v_p(d)\ge e.
\end{cases}
\tag{2.3}
\]

### 2.3 Pointwise gcd majorant

In the nonprincipal live case, `(p^e,d)=p^{e-t}`, hence

\[
|R_{p^e}|^2=p^{-t}=\frac{(p^e,d)}{p^e}.
\]

In the principal `v_p(d)=e-1` case,

\[
p^{-2}\le p^{-1}=\frac{(p^e,d)}{p^e},
\]

and in the `v_p(d)\ge e` case the right side is `1`. Thus for every local character,

\[
\boxed{
|R_{p^e}(d;\psi)|^2\le \frac{(p^e,d)}{p^e}.
}
\tag{2.4}
\]

CRT factorization of both the unit group and additive character gives multiplicativity of `R_q`; multiplying (2.4) over prime powers proves

\[
\boxed{
|R_q(d;\psi)|^2\le\frac{(q,d)}q.
}
\tag{2.5}
\]

**Classification:** `proved_lemma`.

---

## 3. Dyadic q-divisor bound

For `d\ne0`, use

\[
(q,d)=\sum_{h\mid(q,d)}\varphi(h).
\tag{3.1}
\]

Therefore

\[
\begin{aligned}
\sum_{q\asymp Q}\frac{(q,d)}q
&=
\sum_{h\mid d}\varphi(h)
\sum_{\substack{q\asymp Q\\h\mid q}}\frac1q\\
&=
\sum_{\substack{h\mid d\\h<2Q}}
\frac{\varphi(h)}h
\sum_{m\asymp Q/h}\frac1m.
\end{aligned}
\tag{3.2}
\]

The inner dyadic harmonic sum is `O(1)` uniformly, including the terminal interval with one integer. Since `varphi(h)/h<=1`,

\[
\boxed{
\sum_{q\asymp Q}\frac{(q,d)}q
\ll\tau(|d|).
}
\tag{3.3}
\]

Combining (2.5) and (3.3) gives (0.3).

Because the physical variables are polynomially bounded in `P`, standard divisor counting gives `tau(|d|)=P^{o(1)}`. No target average is used: (3.3) is pointwise in the fixed physical `d`.

**Classification:** `proved_lemma`.

---

## 4. Vector-valued weighted-q large sieve retaining k

Let `H` be any Hilbert space. For every `q\asymp Q` and channel `a\in A_q`, let

\[
X_{q,a}(d,k)\in H
\]

be arbitrary. In particular it may depend adversarially on `d` and `k`; it may contain the moving spectral labels, localizer state, Bessel transforms, and the common-`k` pair feature.

At fixed `(d,k)`, Cauchy in the still-coherent `(q,a)` index gives

\[
\begin{aligned}
\left\|
\sum_{q,a}\lambda_{q,a}R_q(d;\psi_{q,a})X_{q,a}(d,k)
\right\|^2
&\le
\left(\sum_{q,a}|\lambda_{q,a}|^2|R_q(d;\psi_{q,a})|^2\right)
\left(\sum_{q,a}\|X_{q,a}(d,k)\|^2\right).
\end{aligned}
\tag{4.1}
\]

If

\[
\sum_a|\lambda_{q,a}|^2\le M,
\]

then (2.5)--(3.3) imply

\[
\sum_{q,a}|\lambda_{q,a}|^2|R_q(d;\psi_{q,a})|^2
\le
M\sum_{q\asymp Q}\frac{(q,d)}q
\ll M\tau(|d|).
\tag{4.2}
\]

Summing (4.1) over `d,k` proves (0.5).

Three features matter for I30:

1. **No q split occurs before the r transform.** The phase/product character is consumed exactly first.
2. **d dependence of the downstream vector is arbitrary.** This is stronger than an additive large sieve that requires coefficients independent of the variable being Fourier transformed.
3. **k is untouched.** Therefore the theorem can be inserted before the G792 skew/common-`k` pair trace rather than replacing it.

The theorem is elementary; no external large-sieve theorem is imported.

**Classification:** `proved_lemma`.

---

## 5. What this repairs in Route391, and what it does not

### 5.1 It repairs the specific G749 q-Cauchy mechanism at the product-character layer

If one forgets (0.1) and simply Cauchy-separates `q\asymp Q`, the coefficient norm can carry an additional factor `Q`. Equation (0.5) shows that once the common `r` character has been transformed exactly, the same q-family has Bessel norm `P^{o(1)}` rather than `Q^{1+o(1)}` after the natural channel-square mass `M` has been charged.

This is exactly the kind of “equivalent weighted-q orthogonality estimate before positive separation” demanded by G749.

### 5.2 Repaired overlap packet mass remains visible, not double-counted

On a fixed Route391 p-adic cell write

\[
p^e\Vert q,
\qquad
M_\pm=v_p(S_\pm),
\qquad
r_\pm=(e-M_\pm)_+.
\]

Frozen G743/G748 give repaired positive character-cusp square mass

\[
p^{r_++r_-+o(1)}.
\]

Globally on a fixed cell this is

\[
\boxed{
M_q
\le
P^{o(1)}
\frac{q^2}{(q,S_+)(q,S_-)}.
}
\tag{5.1}
\]

Therefore (0.5) keeps the deterministic overlap reduction **inside the same q-coherent estimate**. If

\[
(q,S_+)(q,S_-)=P^{\theta+o(1)},
\]

then the packet constant is smaller by exactly `P^{theta+o(1)}` than the locally coprime packet at the same `q` scale.

This is a genuine fixed-power distinction between overlap and coprime sectors. It does not require target averaging.

### 5.3 Why this is not yet a complete promotion of G743's physical `P^6/D` envelope

G743's full local compensation also uses the **average physical density of the exact d-valuation layer**. Equation (0.5) is deliberately stronger in one direction and weaker in another: it allows the downstream vector `X_{q,a}(d,k)` to concentrate arbitrarily on those live d-layers, so it does not automatically insert an additional average factor `q^{-1}` coming from the number of physical `d` values.

This is necessary. For arbitrary d-dependent vectors such an average factor is false: one can support `X` entirely on the live valuation layer.

Hence G837 safely establishes the missing q-coherent Bessel step, but it does **not** claim that the complete moving pair-spectrum packet already satisfies the valuation-uniformity needed to turn every local d-density count into a spectral norm saving. That remaining issue is part of the I30 covariance theorem, not normalization algebra.

---

## 6. Positive-safe support large sieve on overlap sectors

The exact Gauss magnitudes in (2.1)--(2.3) may be destroyed by a later positive majorization. Some support information survives positivity. G837 records exactly how much.

For `p^e||q` and local conductor exponent `t`, define

\[
h_p=
\begin{cases}
p^{e-t},&t>0,\\
p^{e-1},&t=0.
\end{cases}
\tag{6.1}
\]

and

\[
h(q,\psi)=\prod_{p^e\Vert q}h_p.
\tag{6.2}
\]

Equations (2.1)--(2.3) imply

\[
\boxed{R_q(d;\psi)\ne0\implies h(q,\psi)\mid d.}
\tag{6.3}
\]

Now restrict to a channel family with

\[
h(q,\psi_q)\ge H.
\]

For fixed nonzero `d`, every active `q` has a divisor `h|d`, `h\ge H`, with `h|q`. Hence

\[
\begin{aligned}
\#\{q\asymp Q:R_q(d;\psi_q)\ne0\}
&\le
\sum_{\substack{h\mid d\\h\ge H}}
\#\{q\asymp Q:h\mid q\}\\
&\ll
\sum_{\substack{h\mid d\\h\ge H}}
\left(\frac Qh+1\right)\\
&\ll
\tau(|d|)\left(\frac QH+1\right).
\end{aligned}
\tag{6.4}
\]

Therefore the elementary support-incidence inequality

\[
\left\|\sum_qY_q(d,k)\right\|^2
\le
\#\{q:Y_q(d,k)\ne0\}
\sum_q\|Y_q(d,k)\|^2
\]

gives

\[
\boxed{
\sum_{d,k}\left\|\sum_{q\asymp Q}Y_q(d,k)\right\|^2
\ll
P^{o(1)}\left(\frac QH+1\right)
\sum_{q,d,k}\|Y_q(d,k)\|^2
}
\tag{6.5}
\]

whenever `Y_q` is supported only where `R_q(d;psi_q)` is nonzero.

Compared with blind q-Cauchy, (6.5) gives a factor `H` for `H\le Q`. Unlike (0.5), this corollary survives deletion of the Gauss magnitude and uses only exact support.

### Relation to physical overlap

Let

\[
g=(q,S_+,S_-).
\tag{6.6}
\]

At a prime `p^e||q`, Route391 gives residual exponents

\[
r_\pm=(e-v_p(S_\pm))_+.
\]

The product-character local conductor exponent satisfies

\[
t\le\max(r_+,r_-).
\tag{6.7}
\]

If `t>0`, then

\[
e-t\ge \min(e,v_p(S_+),v_p(S_-))=v_p(g).
\]

If `t=0`, the support exponent is `e-1`, which is at least `v_p(g)-1`. Therefore universally

\[
\boxed{
h(q,\psi)\ge g/\operatorname{rad}(g).}
\tag{6.8}
\]

If the product character is locally nonprincipal at each prime dividing the chosen overlap divisor, the loss of one prime in (6.8) disappears and `h\ge g` on that divisor.

Consequences:

- if `g/rad(g)=P^{eta+o(1)}`, the overlap sector has a rigorous positive-safe `P^eta` q-incidence gain;
- if `g` is squarefree, support alone gives no fixed power universally because principal local Ramanujan layers can live already at valuation `e-1=0`;
- squarefree overlap can still help through the exact normalized transform (0.5), but not after all magnitude information is erased.

**Classification:** `proved_lemma` and `proved_corollary`.

---

## 7. Sharpness and the remaining P^(2 delta)

### 7.1 The q-Bessel constant cannot have a fixed negative P-power

Take one prime `q_0\asymp Q`, the principal character, and choose physical nonzero `d` divisible by `q_0`. Then

\[
R_{q_0}(d;1)=1-1/q_0.
\]

Set all channels except `q_0` to zero. Equation (0.5) is then attained up to a constant. Therefore no uniform refinement of the form

\[
P^{-\varepsilon}M
\]

can follow from `q,r,d` arithmetic alone.

### 7.2 Quantitative I30 consequence

The q range satisfies

\[
Q\le P^{1/2+o(1)}.
\]

Relative to blind q-Cauchy, G837 can recover at most

\[
Q=P^{1/2+o(1)}
\]

on the top block. The certified I30 deficit is

\[
P^{1/2+2\delta}.
\]

Thus even under an ideal attachment in which no other normalization or transform loss is introduced, the residual target is

\[
\boxed{P^{2\delta-o(1)}}.
\tag{7.1}
\]

This is exactly consistent with G792's pair-pretrace ledger: the extra fixed power must come from the transverse/common-`k` nonseparable pair geometry, not from another pass through q/r orthogonality.

### 7.3 Overlap cells

The repaired packet mass (5.1) gives a genuine `P^{-theta}` reduction on cells with

\[
(q,S_+)(q,S_-)=P^{\theta+o(1)}.
\]

Hence polynomial-overlap cells are strictly easier in the q-coherent norm. If a future pair theorem attaches to (0.5) without additional spectral-family loss, the remaining physical deficit on such a cell drops by the same `theta`, in agreement with the intended G743 ledger. In particular cells with `theta>1/2+2delta` would be normalization-subcritical.

This does not solve the project because the worst locally coprime sector has `theta=0` and is nonempty.

---

## 8. Why arbitrary moving r dependence is still fatal

A theorem for

\[
\mathscr B(d,k)=
\sum_q\frac1q\sum_{r\bmod q}^{*}e_q(-rd)\mathcal P_{q,r,d,k}
\tag{8.1}
\]

cannot gain from q/r orthogonality uniformly for arbitrary `mathcal P`.

Take

\[
\mathcal P_{q,r,d,k}=e_q(rd)Y_{q,d,k}.
\tag{8.2}
\]

Then

\[
\boxed{
\frac1q\sum_{r\bmod q}^{*}e_q(-rd)\mathcal P_{q,r,d,k}
=\frac{\varphi(q)}qY_{q,d,k}.
}
\tag{8.3}
\]

No oscillation remains, and all q channels may align.

Therefore G837 applies only after the Route391 local reduction has isolated the common-r dependence into product characters. It does not replace the genuinely nonseparable pair theorem required for the unreduced G744/G792 operator, where the spectral vectors themselves may move with `r,d`.

This countermodel also prevents a circular claim that (0.5) has already solved the whole I30 pair trace.

**Classification:** `proved counterexample/no-go`.

---

## 9. Relation to G792 and G793

G792 constructs a positive pair pretrace retaining common `(q,r,d,k)` and the exact common-base `k` projector. G837 supplies a complementary local theorem:

- if the `r` dependence has been reduced to the product-character packet, the q family can be controlled without a `Q` Cauchy loss by (0.5);
- the theorem does not touch the skew/common-`k` pair trace itself;
- after the top-scale q resource is exhausted, the same `P^{2delta}` transverse gain remains.

G793's phase-erasure warning is also respected. Equation (0.5) must be applied **before** a PSD cover removes the phases/product-character transform. If one first replaces the packet by a phase-blind cover, the hypotheses needed to form `R_q(d;psi)` are gone.

Thus G837 narrows the successor theorem further:

> First perform the exact product-character `r` transform and the weighted-q Bessel step while `q,r,d,k` are coherent. Then the remaining theorem must be pair-nonseparable in the common `k`/spectral variables and gain at least `P^{2delta}` on the worst top-scale coprime cell.

No current certified result supplies that last step.

---

## 10. Finite diagnostics

`outputs/G837/CHECKER.py` is dependency-free and checks:

1. the prime-power transform formulas for `p=3,5`, `e<=3`, including primitive lifted characters and the principal Ramanujan case;
2. the pointwise bound `|R_{p^e}|^2<=(p^e,d)/p^e` in 2,512 local cases;
3. the dyadic divisor sum `sum_{q~Q}(q,d)/q=O(tau(d))` on representative ranges;
4. the overlap incidence count `O((Q/H+1)tau(d))` on representative ranges.

Diagnostic output:

```text
local twisted-Ramanujan cases= 2512
worst dyadic gcd/tau ratio= 0.8455600282415439 at (128, 251, 1.6911200564830877, 2)
worst overlap incidence ratio= 0.9922480620155039 at (128, 1, 1, 128, 129.0)
G837 CHECKER PASS
```

Finite checks are diagnostic only. The statements above are proved exactly.

---

## 11. Provenance and source status

Project inputs read directly:

```text
6d02db053cde84c6ebe4909f28071d517e0875c876b212bb0ddb7759462f8807  tasks/G837.md
67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3  00_RESEARCH_PROTOCOL.md
f32d409eb43e16d9db5fe0f563e71d8cb61d9b23f3d03c512abe8fbb9c510c3d  synthesis/PARENT_ROUTE_391_hostile_certified_I30_local_normalization_frontier.md
01ac68604d66a586a18c5d0d99f553868e6923794412924848a25b0625b22493  outputs/G649/RESULT.md
95f387eb57ff53649b373fd32afa3d68874a08b8063a6dff0c2bae28d9d7a64a  outputs/G743/RESULT.md
10c340c0294a32fd87b646ea4720c50cbed43b5ef0937beea7c0306e9de6c640  outputs/G744/RESULT.md
86d98e99cc8f8620eb24fc1501af0fcd9c21a8b9b408f8788747c6621ea2d35c  outputs/G748/RESULT.md
1a150aabd4804fffdc9ffd9afce9293651c549837efb04d79c263c23da75ba1c  outputs/G749/RESULT.md
de52267e271b607bfa494ee5a1db74f0af953bb571e27ecc9236f8a1ad5cc3f1  outputs/G792/RESULT.md
94ab87472c3fcfbfda5d30eb7b2bdb867d8b0f973a5462681a796bd73136f6ee  outputs/G793/RESULT.md
```

The G743/G748/G749/G792/G793 `RESULT.md` files were hash-valid when inspected.

No external theorem is used positively in the new G837 proofs. The prime-power Gauss/Ramanujan identities and divisor-sum estimates are proved directly above. Consequently no new external source-status audit is required for the new claims.

No target averaging. No Lean/lake. No push. G837 writes only under `outputs/G837`.

---

## 12. Classification table

| Claim | G837 status |
|---|---|
| exact prime-power product-character r selector | **proved exact** |
| `|R_q(d;psi)|^2 <= (q,d)/q` | **proved exact** |
| dyadic `sum_q |R_q|^2 << tau(d)` for `d!=0` | **proved exact** |
| vector/Hilbert-valued weighted-q theorem retaining arbitrary `d,k` dependence | **proved lemma** |
| q family can be kept without the ordinary `Q` Cauchy tax at this product-character interface | **proved** |
| theorem applies to arbitrary unreduced `P_{q,r,d,k}` | **NO / exact counterexample** |
| support-only overlap divisor `h(q,psi)` | **proved exact** |
| active-q multiplicity `<<(Q/H+1)tau(d)` when `h>=H` | **proved** |
| universal overlap support `h >= gcd(q,S+,S-)/rad(gcd(q,S+,S-))` | **proved** |
| squarefree overlap alone gives a support-only fixed power | **NO** |
| powerful overlap gives a fixed-power positive-safe q gain | **YES** |
| worst top-scale q resource exceeds `P^(1/2)` | **NO** |
| full `P^(1/2+2delta)` I30 saving obtained | **NO** |
| residual top-scale common-k gain `P^(2delta)` still needed | **YES** |
| I30 | **OPEN** |
| Goldbach conjecture | **OPEN** |

---

## Bottom line

There is a real weighted-`q` theorem available at the Route391 product-character interface, and it is stronger than a formal restatement of q-cell counting. The normalized common-`r` transform satisfies the pointwise majorant

\[
|R_q(d;\psi)|^2\le(q,d)/q,
\]

and the dyadic gcd sum is only divisor-sized. Therefore a whole `q\asymp Q` family can stay inside one positive Hilbert-space estimate **without paying the usual factor `Q`**, even when the downstream vectors depend arbitrarily on both physical `d` and common frequency `k`.

This gives a clean way to respect G749's common-q qualifier and a rigorous fixed-power reserve on powerful/nonprincipal overlap sectors. But it is not the missing Goldbach theorem. The q resource tops out at `P^(1/2)`, is sharp, and cannot manufacture the extra `P^(2delta)` demanded by the hostile physical ledger. That extra saving must still come from the pair-nonseparable common-`k` trace/reciprocity mechanism.

\[
\boxed{\textbf{I30 remains OPEN. Goldbach remains OPEN.}}
\]
