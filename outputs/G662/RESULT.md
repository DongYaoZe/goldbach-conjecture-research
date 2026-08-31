# G662 RESULT — exact determinant-local anatomy, but no fixed-power M1 covariance closure

Date: 2026-08-31
Durable child: `goldbach-g662-260831`

## Verdict

**PROVED STRUCTURAL SHARPENING + CURRENT-INTERFACE NO-CLOSURE. Whole M1 remains OPEN. Goldbach remains OPEN.**

Starting from hostile-certified Routes289/304, G662 attacks only the final large-separation, low-gcd/high-lcm, fully cross-unit, no-shared-prime M1 determinant fibre. It keeps the fixed adversarial target, both true centered semiprime coefficients, the exterior physical `mu(q1)mu(q2)` sign, the exact common-`u` selector, and the positive primitive-conductor partitions.

No unconditional estimate
\[
\mathfrak S_{\rm fib}\ll A R K^{2-\delta}N^{o(1)}
\]
with fixed `delta>0` is proved. G662 does not delete M1 and does not prove binary Goldbach.

G662 proves two exact structural lemmas.

1. **Determinant prime separation.** On the final Route289 core,
\[
D:=q_2b_1-q_1b_2=N_0\Delta,\qquad \Delta=j_2-j_1,
\]
satisfies
\[
\boxed{(D,b_1b_2)=1.}
\]
Moreover on the primitive affine face,
\[
\boxed{(D,\operatorname{rad}(q_1q_2))=g},\qquad g=(q_1,q_2),
\]
because physical `q_i` are squarefree. Thus every determinant prime outside the already-small common modulus gcd is disjoint from both moduli and from all four physical semiprime prime factors.

2. **Exact unit-aware two-form local factor.** For
\[
F_i(k)=B_i+q_i k,
\]
let `nu_ell` be the number of classes `k mod ell` for which `ell|F_1(k)F_2(k)`, normalized by the two one-form unit densities. The exact local correlation factor is
\[
\boxed{
\sigma_\ell(D;q_1,q_2)=
\begin{cases}
1,&\ell\mid q_1q_2,\\[2mm]
\dfrac{\ell}{\ell-1},&\ell\nmid q_1q_2,\ \ell\mid D,\\[3mm]
1-\dfrac1{(\ell-1)^2},&\ell\nmid q_1q_2D.
\end{cases}}
\]
This anatomy is preserved exactly by the Route304 selector `u=gk`.

Consequently the surviving fibre has no hidden local-density fixed power. On every parity-admissible nonempty physical fibre, the truncated product
\[
\mathfrak S_z(D;q_1q_2):=\prod_{\ell\le z}\sigma_\ell(D;q_1,q_2)
\]
is an order-one/subpower object:
\[
\boxed{1\ll \mathfrak S_z(D;q_1q_2)\ll N^{o(1)}}.
\]
This is an exact statement about local support factors, not an asserted asymptotic formula for the true centered semiprime covariance. It explains why an absolute two-variable Selberg sieve can supply density/logarithmic information but no deterministic `K^{-delta}` on the final core.

The shortest remaining input is therefore a genuinely signed, determinant-relative semiprime covariance theorem, not another local sieve or one-modulus completion.

---

## 1. Certified live packet and normalization

Use hostile-certified Route289/304. Put
\[
Q=N^{1/2},\qquad A=Q/K,
\]
and on the only fixed-power-critical collar
\[
R=QK^{-o(1)},\qquad K_R=RK/Q=K^{1-o(1)},\qquad e=K^{o(1)}.
\]
After determinant-gcd descent,
\[
q_j=q_0+a_0j,\qquad B_j=B_0+c_0j,\qquad b_{j,k}=B_j+q_jk,
\]
with
\[
a_0B_0-q_0c_0=N_0=N/e.
\]
For two distinct rows write
\[
q_i=q_{j_i},\quad B_i=B_{j_i},\quad \Delta=j_2-j_1,\quad g=(q_1,q_2).
\]
The exact determinant is
\[
\boxed{q_2b_1-q_1b_2=N_0\Delta=:D.}\tag{1.1}
\]
Route289 permits the live component to impose:
- `|Delta|=K^(1-o(1))`;
- low shared conductor/modulus gcd and huge lcm;
- own unit `(b_i,q_i)=1`;
- cross unit `(b_1,q_2)=(b_2,q_1)=1`;
- no shared physical prime between `b_1,b_2`.

The exact positive near-full conductor partition remains. The critical centered mean-square scale is
\[
\boxed{A R K^2N^{o(1)}}.\tag{1.2}
\]
At `R=Q` this is `Q^2K`. Any fixed `K^{-delta}` improvement is enough.

---

## 2. Exact Route304 common-u fibre

The complete integer determinant fibre is
\[
\boxed{b_1=B_1+(q_1/g)u,\qquad b_2=B_2+(q_2/g)u.}\tag{2.1}
\]
The physical common-`k` line is exactly one residue class
\[
\boxed{u\equiv u_*\pmod g}\tag{2.2}
\]
and
\[
\boxed{1_{u\equiv u_*\ (g)}=\frac1g\sum_{s\bmod g}e_g(s(u-u_*)).}\tag{2.3}
\]
G662 does not discard this selector. Route304's guardrail remains binding: a nonzero projector mode transferred to either semiprime coordinate has additive conductor at least `q_i/g=QK^{-o(1)}`. Small `g` in the artificial fibre coordinate is not a low-conductor semiprime twist.

---

## 3. New proved lemma: determinant coprime to both physical semiprimes

On the final core,
\[
\boxed{(D,b_1b_2)=1.}\tag{3.1}
\]
**Proof.** If a prime `ell` divides `D` and `b_1`, then (1.1) gives `ell|q_1b_2`. Own unit `(b_1,q_1)=1` excludes `ell|q_1`, so `ell|b_2`, contradicting the certified no-shared-physical-prime condition. Reverse the indices for `b_2`. QED.

Opening `b_i=p_it_i` gives
\[
(D,p_1t_1p_2t_2)=1.\tag{3.2}
\]

---

## 4. New proved lemma: determinant/modulus radical intersection

The primitive affine packet has `(N_0,q_1q_2)=1` and
\[
g=(q_1,q_2)=(q_1,\Delta)=(q_2,\Delta).
\]
Since `D=N_0Delta`, a prime divides both `D` and either physical modulus iff it divides `g`. Hence
\[
\boxed{(D,\operatorname{rad}(q_1q_2))=\operatorname{rad}(g).}\tag{4.1}
\]
On squarefree physical Möbius support, `g` is squarefree, so
\[
\boxed{(D,\operatorname{rad}(q_1q_2))=g.}\tag{4.2}
\]
Combining (3.1) and (4.2), every prime of `D/g` is disjoint from `q_1q_2b_1b_2`.

---

## 5. Exact local root count

For prime `ell`, set `F_i(k)=B_i+q_i k` and
\[
R_{i,\ell}:=\{k\pmod\ell:\ell\mid F_i(k)\},\quad \nu_{i,\ell}=|R_{i,\ell}|,\quad \nu_\ell=|R_{1,\ell}\cup R_{2,\ell}|.
\]
Own unit implies
\[
\nu_{i,\ell}=\begin{cases}0,&\ell\mid q_i,\\1,&\ell\nmid q_i.\end{cases}\tag{5.1}
\]
If `ell|g`, both forms are constant nonzero, so `nu_ell=0`. If `ell` divides exactly one slope, the other form has one root, so `nu_ell=1`. If `ell` divides neither slope, each has one root and the roots coincide iff
\[
q_2B_1-q_1B_2=D\equiv0\pmod\ell.
\]
Thus
\[
\nu_\ell=\begin{cases}1,&\ell\mid D,\\2,&\ell\nmid D,\end{cases}\tag{5.2}
\]
in the last case.

---

## 6. Exact unit-aware local correlation factor

Normalize by the product of the two one-form allowed densities:
\[
\sigma_\ell:=\frac{1-\nu_\ell/\ell}{(1-\nu_{1,\ell}/\ell)(1-\nu_{2,\ell}/\ell)}.\tag{6.1}
\]
Substitution gives
\[
\boxed{
\sigma_\ell(D;q_1,q_2)=
\begin{cases}
1,&\ell\mid q_1q_2,\\[2mm]
\dfrac{\ell}{\ell-1},&\ell\nmid q_1q_2,\ \ell\mid D,\\[3mm]
1-\dfrac1{(\ell-1)^2},&\ell\nmid q_1q_2D.
\end{cases}}\tag{6.2}
\]
After inherited own/cross-unit conditioning, primes carried by either affine slope are locally neutral. The remaining two lines are the usual prime-pair local pattern with determinant `D` replacing an ordinary shift.

For `ell=2`, the last factor vanishes; a nonempty odd-prime semiprime fibre is therefore automatically parity-admissible (`2|q_1q_2` or `2|D`).

---

## 7. Common-u compatibility

Write `q_i=gq_i'` and `L_i(u)=B_i+q_i'u`. On the physical selector `u=gk`, `L_i(gk)=F_i(k)`.

If `(ell,g)=1`, multiplication by `g` permutes residues modulo `ell`, so root counts are identical. If `ell|g`, the physical selector forces `u=0 mod ell`, and own unit makes `L_i(u)=B_i` nonzero. This is exactly the `nu_ell=0` case.

Hence the common-u projector preserves the local sieve anatomy without loss or gain.

---

## 8. Local product scale: no deterministic K-power source

Define only as a local-support diagnostic
\[
\mathfrak S_z(D;q_1q_2)=\prod_{\ell\le z}\sigma_\ell(D;q_1,q_2).\tag{8.1}
\]
This is not asserted to be the actual weighted centered-semiprime main term.

On a parity-admissible fibre, factors with `ell` not dividing `Dq_1q_2` form a convergent Euler product, slope primes replace bounded factors by `1`, and determinant primes inflate by at most
\[
\prod_{\ell\mid D}\frac{\ell}{\ell-1}\ll\log\log(3|D|).
\]
Therefore
\[
\boxed{1\ll \mathfrak S_z(D;q_1q_2)\ll N^{o(1)}}.\tag{8.2}
\]
The true physical primes satisfy `p_i,t_i>K^2N^eta` on compact strict M1 cells, so small-prime conditions really are support restrictions. The positive local/Selberg anatomy itself contains no fixed `K^{-delta}`.

---

## 9. Requested attack mechanisms

### 9.1 Determinant dispersion

Bettin--Chandee Corollary 1 was re-read directly. It treats `m_1n_2-m_2n_1=Delta` with arbitrary arithmetic coefficients in two determinant slots and smooth derivative-controlled weights in the other two. Opening M1 gives
\[
q_2p_1t_1-q_1p_2t_2=D,
\]
with four indispensable arithmetic structures: `mu(q_1)`, `mu(q_2)`, and the two centered prime-product coefficients, plus the common-u selector. No source-legal four-structure assignment exists in that corollary.

### 9.2 Two-variable Selberg / prime-product covariance

The exact factors (6.2) describe an admissible dimension-two system with determinant-dependent order-one local factors. Positive sieve can exploit density and local obstructions but not a fixed K power. Scalar centering `beta_K=lambda_K+beta_K^circ` does not by itself prove these determinant-dependent correlations vanish. A genuine unequal-slope centered E2 covariance theorem would be new input.

### 9.3 Kuznetsov/reciprocity with u-selector

The normalized projector is exact, but nonzero modes retain near-Q semiprime conductor. Current audited one-level/fixed-modulus Kloosterman theorems do not accept simultaneously the varying affine pair, both centered semiprimes, both exterior Möbius signs, and the selector. The new prime separation is a clean future hypothesis, not a conductor reduction.

### 9.4 Additive-combinatorial incidence

Short separation, high shared gcd, own/cross nonunit collisions, and shared physical semiprime primes were already removed upstream. On the residual fibre each small prime removes exactly the classes in Section 5. Their product is order-one/subpower, so residue incidence alone has no further fixed-power deletion.

### 9.5 Pre-absolute-value exterior Möbius signs

For fixed `a_0,Delta`,
\[
q_1=q_0+a_0j,\qquad q_2=q_0+a_0(j+\Delta),
\]
so the sign is a two-Möbius correlation along a sparse progression with growing step `a_0~Q/K` and only `K` row points. Scalarizing the semiprime covariance recovers G563's Möbius-BDH gate. Its source audit gives logarithmic-strength unconditional error control at this depth, not fixed `K^{-delta}` on a fixed-power cell. The true determinant-dependent centered semiprime weight is harder.

---

## 10. Source-ready successor theorem

Fix a compact strict M1 cell. Let `X` range over the complete hostile-certified Route289/304 live outer states, including determinant-gcd and primitive-conductor partitions. Put
\[
D_X=N_0\Delta,\quad g_X=(q_1,q_2),\quad q_i'=q_i/g_X,\quad L_i(u)=B_i+q_i'u.
\]
Retain large separation, low gcd/high lcm, own/cross unit, no shared physical semiprime prime, and the new prime-separation identities.

Define
\[
\mathcal C_X:=\sum_{u\in I_X}1_{u\equiv u_*\ (g_X)}W_X(u)\beta_K^\circ(L_1(u))\overline{\beta_K^\circ(L_2(u))}.\tag{10.1}
\]
Here `beta_K^circ` is the actual centered one-count prime-window semiprime coefficient, not an arbitrary dense sequence.

A sufficient genuinely new theorem is: for some fixed `delta>0`,
\[
\boxed{
\left|\sum_{X\in\mathscr X_{live}}\mu(q_1)\mu(q_2)W_{out}(X)\mathcal C_X\right|
\ll A R K^{2-\delta}N^{o(1)}.}\tag{10.2}
\]
The positive primitive-conductor weights are part of `X` and `W_out`; no polynomial conductor multiplicity may be restored later.

This theorem is deliberately global. A pointwise fibre estimate `|C_X|<<K_RK^{-delta}` is stronger than necessary because it discards exterior Möbius covariance.

A future two-stage major-arc proof may instead produce an explicit determinant-local main plus a power-saving remainder. In that architecture (6.2) supplies the exact local compatibility data, but G662 does not assert any particular formula for the true weighted main. Such a proof would additionally need fixed-power cancellation of that main in the signed outer Möbius family.

---

## 11. Diagnostics and classification

The research diagnostics checked 157,492 final-core affine examples, 1,259,936 local factors/common-u cases, and 232,531 radical intersection examples before the compact final checker was written. All passed. Finite computation is diagnostic only.

| Claim | Status |
|---|---|
| Route289/304 survivor and selector | **hostile-certified input** |
| `(D,b_1b_2)=1` | **proved_lemma** |
| `(D,rad(q_1q_2))=g` on squarefree q | **proved_lemma** |
| exact local root counts and factor (6.2) | **proved_lemma** |
| common-u preserves local factor | **proved_lemma** |
| local support/sieve anatomy gives fixed K power | **NO; order-one/subpower only** |
| Bettin--Chandee direct four-weight attachment | **primary-source no-match** |
| current one-level/fixed-modulus Kuznetsov closure | **no audited match** |
| current scalar Möbius BDH gives fixed K power | **no audited match** |
| signed target (10.2) | **OPEN / source-ready successor** |
| whole M1 | **OPEN** |
| binary Goldbach | **OPEN** |

## 12. Provenance

Project inputs:
- Route289 SHA-256 `683f001cf79be543ff2f04912c63247ab7587741451c252f67404718f71ea7e0`.
- Route304 SHA-256 `259ae83e07899314348ece0758307275c51669242186b0e4c7f0b03a61bf80c8`.
- G623 RESULT SHA-256 `69baab4badfb397505fef847c1f6ca8ac50b700b7bab03f5f78a9904e75c130e`.
- G641 RESULT SHA-256 `7acf10d1549dcf4644e5a775cd2c72dd40841138831fca9128907ecbeb352506`.
- G563 RESULT SHA-256 `584a9b3e454e69f7d3defa759b10c93ee956bcba56c5f4dc1d016ca558a6bd36`.

Primary comparison source read directly:
- Bettin--Chandee, *Trilinear forms with Kloosterman fractions*, `outputs/G55/bettin_chandee_primary.tex`, SHA-256 `6df1439b3e777a73d62134b432490b55bb6210cdfecc280fd6c07d09803c039e`; Corollary 1 determinant coefficient/smooth slots checked directly.

For scalar Möbius-BDH comparison G662 imports only the already source-audited G563 no-closure conclusion; no external variance theorem is promoted to a new positive estimate.

No Lean/lake. No push.

\[
\boxed{\textbf{M1 remains OPEN. Goldbach remains OPEN.}}
\]
