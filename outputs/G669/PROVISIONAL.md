# G669 PROVISIONAL — blind hostile short-v finite exceptional-main rule

Status: **BLIND PROVISIONAL, derived before reading G661 / Route322 / Route328 or derivatives.**

Fixed adversarial even target `N` throughout. Inputs read before this freeze: `00_RESEARCH_PROTOCOL.md`, Route261, Route279, Route288, Route303 only.

## 1. Inherited certified structure

On the coherent exceptional H4 branch, after the squarefree target-sharing split
\[
u=hv,\qquad h\mid \operatorname{rad}(C),\qquad (v,C)=1,
\]
Route303 gives the exact moving **bare arithmetic** coefficient
\[
A_{h,\tau}\,\mu(v)\chi(v),
\]
with the inherited local signs (including the repaired `r_g=2` collar) inside the finite coefficient `A_{h,\tau}`. Route288 certifies that if the `v`-sum is globally recombined before physical localization, its bare Dirichlet series has an `E/L(s,chi)` direction and hence the exceptional pole at the simple real zero `beta0` of `L(s,chi)`.

The physical H4 term, however, is not the bare global series: Route288 explicitly retains `(M,g)=1`, compact factor/ratio localizers, endpoints, material-`tau` integration, and the already-present projector / long-`n` exceptional factors. Route303 additionally warns that `v~V` can be as short as `O(1)`.

## 2. Pull back the actual physical localizer after u=hv

Fix all outer data except `v`, including a coherent row, `h`, and material `tau`. Let
\[
\Omega^{\rm phys}_{h,\tau,N}(v)
\]
denote the **literal pulled-back physical coefficient remaining after the exact bare factor** `A_{h,tau} mu(v) chi(v)` is removed. Thus `Omega^{phys}` includes, without changing signs or counts, every inherited compact factor/ratio cutoff, endpoint factor, the exact `(M,g)=1` mask, and any already-extracted projector/long-`n` exceptional kernel that still depends on the physical row. Define its literal support
\[
S_{h,\tau,N}:=\{v\ge1:(v,C)=1,\ \Omega^{\rm phys}_{h,\tau,N}(v)\ne0\}.
\]
On the short branch the original compact `u`-localizer, after `u=hv`, makes `S_{h,tau,N}` finite. In the extreme `V=O(1)` case its cardinality is bounded; it may be empty or a singleton.

The correct target-coprime localized `v`-transform is therefore
\[
\boxed{
D^{\rm sh}_{h,\tau,N}(s)
:=A_{h,\tau}
\sum_{v\in S_{h,\tau,N}}
\mu(v)\chi(v)\Omega^{\rm phys}_{h,\tau,N}(v)v^{-s}.
}
\tag{P1}
\]
This definition preserves the one-count structure and all physical signs: no Cauchy norm or positive majorant is taken.

## 3. Entirety of the short-v transform

Because `S_{h,tau,N}` is finite, (P1) is a finite Dirichlet polynomial. Hence
\[
\boxed{D^{\rm sh}_{h,\tau,N}(s)\text{ is entire in }s.}
\tag{P2}
\]
This is elementary and needs no external analytic theorem. In particular it has no pole at `s=beta0`, even if the unlocalized bare transform over all target-coprime `v` has the form
\[
E_{h,\tau}(s)/L(s,\chi).
\]
The finite target Euler factors inherited from `(v,C)=1` or the coherent local table are holomorphic factors. They can multiply, attenuate, or vanish at isolated points, but a finite Euler product cannot manufacture the global `1/L` pole inside a finite Dirichlet polynomial.

The conclusion is unchanged by the exact `(M,g)=1` mask or other finite-row dependence: once the physical `v` support is finite, arbitrary coefficients on that finite set still give an entire Dirichlet polynomial.

## 4. Singleton / finite-set / recombination classification

### 4.1 Singleton
If
\[
S_{h,\tau,N}=\{v_0\},
\]
then exactly
\[
D^{\rm sh}_{h,\tau,N}(s)
=A_{h,\tau}\mu(v_0)\chi(v_0)
\Omega^{\rm phys}_{h,\tau,N}(v_0)v_0^{-s}.
\]
There is no legitimate `beta0` residue to extract. The entire singleton itself is the retained exceptional contribution for that row.

### 4.2 Finite support
For any finite `S`, the exact object is the finite signed sum (P1). Calling it a “finite Euler piece” does not change the analytic fact: a finite Euler product/polynomial is holomorphic, while the global exceptional pole belongs to an infinite recombination.

### 4.3 Finite union of short scales
Any finite union of physical short-`V` blocks is again a finite Dirichlet polynomial and remains entire. No blockwise share of the global residue is canonical.

### 4.4 Infinite/global recombination
In a right half-plane where the unlocalized series converges absolutely, one may have the global identity
\[
\sum_{(v,C)=1}\mu(v)\chi(v)v^{-s}=E_C(s)/L(s,\chi).
\]
A partition into compact `V`-blocks then writes the convergent global series as an **infinite** sum of entire block transforms. After analytic continuation, the global sum may have the exceptional pole even though every individual finite block is entire. The pole is therefore an emergent property of the infinite/global recombination, not a pole carried by any finite short block.

Consequently, a short branch can be assigned a formal “exceptional-main” residue only after a separate proved recombination identity places it inside a global meromorphic object and proves how the complementary blocks cancel/reconstruct the pole. Such a bookkeeping representation does not turn the short transform itself into a meromorphic function with a pole. Without that recombination theorem, inheriting the global `E/L` pole on a short block is invalid.

## 5. Exact exceptional object that must remain on the short branch

At the level certified by Routes261/279/288/303, the short branch must retain the **literal finite physical exceptional sum**, not a `v`-residue. Write
\[
\boxed{
\mathfrak E_{\rm short}^{\rm phys}(N)
=
\int_{\tau\in\mathcal T_{\rm mat}}
\sum_{\text{coherent physical rows}}
\sum_{h\mid\operatorname{rad}(C)}
A_{h,\tau}
\sum_{v\in S_{h,\tau,N}}
\mu(v)\chi(v)
\Omega^{\rm phys}_{h,\tau,N}(v)
\,d\tau.
}
\tag{P3}
\]
Here `Omega^{phys}` is defined literally as the remaining physical integrand after extracting only the certified bare factor `A_{h,tau} mu(v)chi(v)`; thus (P3) keeps the exact `(M,g)=1` mask, localizers/endpoints, kappa/root-number/local signs, one-count structure, and any already-present projector/long-`n` exceptional factor. No sign is reused after a positive norm, because no norm is taken.

Equivalently, if the other contour variables have already been legitimately residue-extracted, let `K^{exc}_{h,v,tau,N}` denote that exact already-proved residue kernel including all remaining masks/weights. Then the rowwise short exceptional object is simply
\[
\boxed{
A_{h,\tau}
\sum_{v\in S_{h,\tau,N}}
\mu(v)\chi(v)
K^{\rm exc}_{h,v,\tau,N}.
}
\tag{P4}
\]
(P4), not `Res_{s=beta0} E/L`, is the exact finite exceptional object that must be carried through the short branch.

## 6. Claim classification

- `u=hv` bare coefficient `A_{h,tau} mu(v)chi(v)` on coherent support: **hostile-certified project input** (Routes288/303).
- Global bare `E/L(s,chi)` exceptional direction: **hostile-certified project input** (Routes279/288/303).
- Compact physically localized short-`v` transform is entire, including `V=O(1)`: **proved_lemma (elementary finite Dirichlet polynomial)**.
- A finite/singleton short block may directly inherit the global `E/L` pole: **refuted**.
- A pole may reappear after a proved infinite/global recombination: **proved structural possibility**, but assigning a particular residue to the short branch requires an additional recombination theorem.
- Exact short exceptional object: **P3/P4, finite signed physical sum; proved as a bookkeeping identity from the certified bare factorization plus the literal localizer**.
- Whole H4 / Goldbach closure: **open**.

Goldbach remains OPEN.
