# G1041 RESULT — exact zero-mode compensation reconstructs the unrestricted endpoint main

Date: 2026-09-01
Task: `G1041`
Durable child: `goldbach-g1041-260901`
Logical session: `s_70f70d3fe6d2072af22171f3`

## Executive verdict

\[
\boxed{\textbf{EXACT CENTERED SCALE COVARIANCE EXISTS, BUT EXACT ZERO-MODE REMOVAL REMOVES THE ENDPOINT ITSELF.}}
\]

Starting from G979's exact Mellin/nonprincipal-character compression, G1041 isolates the relative-scale zero mode without approximation. The result is a sharp projection obstruction.

At the unrestricted squarefree seven-prime endpoint

\[
\beta=\frac47,\qquad
P=N^{4/7},\quad R=N^{1/7},\quad G=N^{5/14},\quad RG=N^{1/2},
\]

fix one sufficiently large adversarial even target `N`. Let the exact canonical residual-scale cells be indexed by a finite six-dimensional box/group `G_sc` of cardinality `J` (padding unused cells by zero is harmless). For each hard modulus/numerator packet, let `S_k` be the **complete physical contribution** of scale cell `k`, with the exact one-count, Mobius sign, prime packet, localizers, gcd restrictions and centered reciprocal kernel retained.

Then the unrestricted endpoint inner packet is exactly

\[
\boxed{Z:=\sum_{k\in G_{\rm sc}}S_k=\widehat S(0).}
\tag{1041.1}
\]

Define the exact centered scale packet

\[
C_k:=S_k-\frac ZJ.
\tag{1041.2}
\]

Then

\[
\boxed{\sum_k C_k=0,}
\tag{1041.3}
\]

and every nonzero scale Fourier/Mellin mode is unchanged:

\[
\widehat C(\xi)=\widehat S(\xi)\qquad(\xi\ne0).
\tag{1041.4}
\]

Moreover Parseval gives the exact centered covariance/Pythagoras identity

\[
\boxed{
\sum_k|S_k|^2
=\frac{|Z|^2}{J}+\sum_k|C_k|^2
=\frac{|Z|^2}{J}+\frac1J\sum_{\xi\ne0}|\widehat S(\xi)|^2.
}
\tag{1041.5}
\]

Thus the requested centered Mellin-scale covariance is available **exactly**, with no literature input. But it estimates only the component orthogonal to constants. The physical endpoint functional `S -> sum_k S_k` annihilates that centered subspace and depends only on the removed rank-one component.

This is not merely the G979 observation that Parseval does not force the zero mode to be small. G1041 proves the stronger exact statement:

\[
\boxed{
\text{after exact zero-mode compensation, the remaining packet contributes exactly zero to the unrestricted scale sum.}
}
\tag{1041.6}
\]

Hence any exact compensation must put the full unrestricted endpoint into a new main coefficient `Z`.

The same conclusion survives G979's character centering. For prime hard modulus `n`, with

\[
K_n(x):=e_n(A\bar x)+\frac1{n-1}
=\frac1{n-1}\sum_{\chi\ne\chi_0}
\tau(\chi)\overline{\chi(A)}\chi(x),
\tag{1041.7}
\]

the scale-zero mode is

\[
\boxed{
Z
=\frac1{n-1}\sum_{\chi\ne\chi_0}
\tau(\chi)\overline{\chi(A)}
\sum_{r,p} c_{r,p}\chi(rp),
}
\tag{1041.8}
\]

with the exact physical coefficient `c_{r,p}`. Therefore the scale zero mode is **not** the already-removed principal character and is **not** the audited `1/(n-1)` correction. It is an aggregate of nonprincipal characters and is exactly the original unrestricted reciprocal packet.

Consequently:

\[
\boxed{
\textbf{A centered Mellin covariance theorem for nonzero scale modes alone cannot close }\beta=4/7.
}
\tag{1041.9}
\]

The weakest honest successor must control the zero-mode defect itself. Equivalently, since

\[
\boxed{
|Z|^2
=J\sum_k|S_k|^2-\sum_{\xi\ne0}|\widehat S(\xi)|^2,
}
\tag{1041.10}
\]

one needs either a direct estimate for `Z` or a **lower** bound showing that the nonzero scale frequencies capture almost all of the total cell energy, with a sufficiently small defect. Ordinary square-function/covariance upper bounds go in the wrong direction.

No such zero-mode-defect theorem is proved here.

\[
\boxed{\beta=4/7\text{ unrestricted }\Omega(r)=7\text{ remains OPEN.}}
\]

Whole U1 equality remains OPEN. Binary Goldbach remains OPEN.

---

## 1. Frozen input and exact physical packet

G1041 uses G979 as the immediate project input, together with the endpoint packet structure recorded in G911.

G979 supplies two exact identities:

1. the aggregate residual shell can be compressed by one radial Mellin variable;
2. the centered reciprocal kernel is the exact nonprincipal multiplicative-character projector.

G911 records the physical endpoint core, schematically

\[
\frac1H\sum_{h\ne0}c_h
\sum_{n\asymp P}\Lambda(n)
\sum_{r\in\mathcal R_7(R)}\mu(r)
\sum_{p\asymp G}^{p\ \mathrm{prime}}
A_{h,n}(r,p)
 e_n(-Nh\overline{rp})
 e\!\left(\frac{Nh}{rpn}\right),
\tag{1.1}
\]

with all physical one-count, smooth/localizer, gcd, target and root-number descendants retained in the exact coefficient/kernel chronology.

On the residual family

\[
\mathcal R_7(R)=\{r\asymp R:\mu^2(r)=1,\ \Omega(r)=7\},
\]

one has the exact constant sign

\[
\mu(r)=-1.
\tag{1.2}
\]

G1041 never reuses this sign after a positive norm.

The six-dimensional scale partition is only a partition of the physical `r` family. Let `phi_k(r)` denote either the exact hard canonical-cell indicator or an exact partition-of-unity descendant, with

\[
\sum_{k\in G_{\rm sc}}\phi_k(r)=1
\tag{1.3}
\]

on the physical residual support. The argument below is algebraic and does not require equal cell sizes.

**Classification:** frozen project input + exact partition algebra.

---

## 2. Two distinct centerings must not be conflated

There are two different zero/principal modes.

### 2.1 Character centering

G979 proves for prime `n`

\[
K_n(x)=e_n(A\bar x)+\frac1{n-1}
=\frac1{n-1}\sum_{\chi\ne\chi_0}
\tau(\chi)\overline{\chi(A)}\chi(x).
\tag{2.1}
\]

This removes the **principal multiplicative character** exactly.

### 2.2 Relative-scale centering

After the seven residual-prime scales are parameterized by six relative coordinates, the unrestricted union is the **zero relative-scale frequency**. This zero mode sums over all canonical scale cells.

These projections act in different Hilbert spaces. Character centering does not imply scale centering. In particular, (2.1) contains only nonprincipal characters while its scale-zero mode can still be nonzero.

**Classification:** proved structural distinction from G979's exact identity.

---

## 3. Exact finite scale projection theorem

Fix all outer physical parameters at which the scale partition is applied: hard modulus `n`, numerator `A=Nh` (or its exact signed descendant), and any other selectors retained before the scale sum.

Define the complete scale-cell amplitude

\[
S_k
:=
\sum_{r,p}
 c_{r,p}\,\phi_k(r)\,K_n(rp),
\tag{3.1}
\]

where `c_{r,p}` contains all remaining exact physical data, including the Archimedean/root-number/localizer descendants. By (1.3),

\[
Z:=\sum_k S_k
=\sum_{r,p}c_{r,p}K_n(rp).
\tag{3.2}
\]

This `Z` is exactly the unrestricted inner endpoint packet for the frozen outer parameters.

Embed the finite set of cells in a finite abelian group of size `J`; unused locations carry `S_k=0`. With the unnormalized Fourier convention

\[
\widehat S(\xi)=\sum_k S_k\,e(-\langle k,\xi\rangle),
\tag{3.3}
\]

one has

\[
\widehat S(0)=Z.
\tag{3.4}
\]

Now put

\[
C_k=S_k-Z/J.
\tag{3.5}
\]

Then directly

\[
\sum_kC_k=0,
\tag{3.6}
\]

and because subtracting a constant changes only the zero Fourier coefficient,

\[
\widehat C(0)=0,
\qquad
\widehat C(\xi)=\widehat S(\xi)\quad(\xi\ne0).
\tag{3.7}
\]

Parseval yields

\[
\sum_k|C_k|^2
=\frac1J\sum_{\xi\ne0}|\widehat S(\xi)|^2.
\tag{3.8}
\]

Since the constant vector and centered vector are orthogonal,

\[
\sum_k|S_k|^2
=\frac{|Z|^2}{J}+\sum_k|C_k|^2.
\tag{3.9}
\]

Combining (3.8) and (3.9) gives (1041.5) and (1041.10).

### G1041.A — exact centered scale covariance

For every physical endpoint packet and every exact finite scale partition,

\[
\boxed{
\operatorname{Var}_{\rm sc}(S)
:=\sum_k\left|S_k-\frac ZJ\right|^2
=\frac1J\sum_{\xi\ne0}|\widehat S(\xi)|^2.
}
\tag{3.10}
\]

This is the exact centered Mellin/Fourier covariance requested by G1041.

**Classification:** `proved_lemma / exact algebra`.

---

## 4. Why the centered covariance cannot estimate the endpoint

Let

\[
\mathcal L(S):=\sum_k S_k.
\tag{4.1}
\]

Then `mathcal L` is precisely the unrestricted endpoint scale functional. If `P_0` denotes orthogonal projection onto the constant vector and `P_perp=I-P_0`, then

\[
\mathcal L(P_\perp S)=0,
\qquad
\mathcal L(S)=\mathcal L(P_0S)=Z.
\tag{4.2}
\]

Thus a theorem about `P_perp S` alone is not merely quantitatively weak. It is **algebraically orthogonal** to the scalar functional one is trying to bound.

The sharp countermodel is the constant cell packet

\[
S_k=B\quad\text{for every }k.
\tag{4.3}
\]

Then

\[
C_k=0,
\qquad
\widehat S(\xi)=0\ (\xi\ne0),
\qquad
Z=JB.
\tag{4.4}
\]

So even a perfect theorem asserting zero centered covariance leaves the endpoint arbitrary.

This exact countermodel is not claimed to be the physical arithmetic packet. Its role is functional-analytic: no estimate depending only on the centered scale component can control the endpoint functional without an additional arithmetic hypothesis coupling the constant mode to the nonzero modes.

**Classification:** `proved no-go for centered-covariance-only mechanisms`.

---

## 5. Exact zero-mode compensation necessarily reconstructs a main

Suppose one tries to subtract an exact scale main `M_k` and sets

\[
R_k:=S_k-M_k.
\tag{5.1}
\]

To remove the zero mode exactly one requires

\[
\sum_kR_k=0.
\tag{5.2}
\]

But then necessarily

\[
\boxed{
\sum_kM_k=\sum_kS_k=Z.
}
\tag{5.3}
\]

Therefore every exact zero-mode compensation reconstructs a main whose total coefficient is the original endpoint.

The most symmetric choice is

\[
M_k=Z/J,
\tag{5.4}
\]

but this is visibly circular because `Z` is the unknown quantity. More generally, for any fixed profile `q_k` with `sum q_k=1`, the exact rank-one removal

\[
M_k=Zq_k
\tag{5.5}
\]

still carries the same unknown scalar `Z`.

If one instead chooses a predicted arithmetic/density main `M_k^{\rm pred}` independently of `Z`, the remainder zero mode is

\[
\sum_k(S_k-M_k^{\rm pred})
=Z-\sum_kM_k^{\rm pred},
\tag{5.6}
\]

which is a new endpoint discrepancy requiring its own theorem. Exact centering is obtained only when the predicted main total already equals `Z`.

Hence the G1041 alternative resolves on the obstruction side:

\[
\boxed{
\text{the zero mode necessarily reconstructs a new main unless it is separately estimated.}
}
\tag{5.7}
\]

**Classification:** `proved_lemma / exact rank-one obstruction`.

---

## 6. Nesting with G979's nonprincipal-character compression

Insert the G979 identity (2.1) into (3.2). Then

\[
\begin{aligned}
Z
&=\sum_{r,p}c_{r,p}K_n(rp)\\
&=\frac1{n-1}\sum_{\chi\ne\chi_0}
\tau(\chi)\overline{\chi(A)}
\sum_{r,p}c_{r,p}\chi(rp).
\end{aligned}
\tag{6.1}
\]

This proves three important facts.

1. The principal character is absent exactly.
2. Nevertheless `Z` need not vanish.
3. The surviving zero-mode main is built entirely from **nonprincipal-character arithmetic**.

Thus it cannot be identified with the small principal correction `1/(n-1)` already separated in the project chronology.

If one also inserts G979's radial Mellin representation, the scalar `Z` can be written as an integral of nonprincipal-character/Mellin Dirichlet polynomials. This is a useful representation, but it remains the same scalar endpoint packet. Rewriting it does not estimate it.

### G1041.B — character centering does not remove scale zero mode

The exact character-centered endpoint satisfies

\[
\boxed{
P_{\rm scale,0}\,P_{\rm char,\ne0}
\neq 0\text{ in general},
}
\tag{6.2}
\]

and its coefficient is exactly (6.1).

**Classification:** `proved_lemma`.

---

## 7. The correct spectral defect quantity

Rearranging the exact covariance identity gives

\[
\boxed{
D_0(S)
:=J\sum_k|S_k|^2-\sum_{\xi\ne0}|\widehat S(\xi)|^2
=|Z|^2.
}
\tag{7.1}
\]

So the endpoint is exactly the **missing spectral energy** after all nonzero scale frequencies have been accounted for.

This shows the direction required of a successor theorem.

An ordinary square-function theorem supplies an upper bound

\[
\sum_{\xi\ne0}|\widehat S(\xi)|^2\le \text{something},
\tag{7.2}
\]

which does not force `D_0` to be small. To make `Z` small through spectral information, one needs a near-saturation **lower bound** of the form

\[
\sum_{\xi\ne0}|\widehat S(\xi)|^2
\ge (1-\varepsilon)
J\sum_k|S_k|^2,
\tag{7.3}
\]

which would imply

\[
|Z|^2\le \varepsilon J\sum_k|S_k|^2.
\tag{7.4}
\]

Such a lower bound is a genuine arithmetic anti-coherence theorem: it asserts that the physical cell amplitudes cannot align substantially with the constant scale vector.

Nothing in Mellin/Fourier orthogonality alone provides (7.3).

**Classification:** exact equivalence + open theorem direction.

---

## 8. Weakest sufficient successor theorem

At the level of the physical hard-modulus endpoint, define for each retained outer packet `q`/`n` the exact zero mode

\[
Z_q
:=
\sum_{r\in\mathcal R_7(R)}a_r
\sum_{p\asymp G}^{p\ \mathrm{prime}}
 b_p\,K_q(rp)\,\Psi_q(r,p).
\tag{8.1}
\]

A direct sufficient theorem is simply

\[
\boxed{
\sum_{q\asymp P}^{\rm physical}w_q|Z_q|
\ll N L^{-1-\delta}
}
\tag{8.2}
\]

for some fixed `delta>0`, with the exact restoration ledger retained. This is the residual-averaged reciprocal theorem already anticipated by G979/G911, now identified specifically as the **scale-zero-mode theorem**.

An equivalent spectral formulation is to prove a quantitative bound on the defect (7.1) strong enough, after Cauchy/outer restoration, to imply (8.2). In other words, the new theorem must control the constant scale projection itself or prove that nonzero scale frequencies capture nearly all physical energy.

A theorem only for the centered covariance (3.10) is insufficient because its sum over scale cells is identically zero.

### Conditional logarithmic diagnostic

In the frozen G979 comparison ledger, total new gain relative to the unrestricted positive benchmark must exceed `L^{-27/5}`. If a spectral-defect theorem were normalized against the same positive-energy majorant and gained a relative defect factor `epsilon`, its linear gain is at best `sqrt(epsilon)`. Matching a gain `L^{-27/5-delta}` would therefore require, schematically,

\[
\varepsilon\lesssim L^{-54/5-2\delta}.
\tag{8.3}
\]

This is comparison-only and inherits the G909/G911/G979 endpoint ledger. It is not an unconditional lower bound on every possible arithmetic theorem.

---

## 9. What is proved and what is not

### Proved exactly in G1041

- scale-cell zero mode equals the unrestricted physical scale sum;
- exact scale centering removes only the constant scale projection;
- nonzero scale Fourier/Mellin modes are unchanged by centering;
- exact centered covariance/Pythagoras identity (1041.5);
- exact spectral-defect identity (1041.10)/(7.1);
- the centered component contributes exactly zero to the unrestricted scale sum;
- any exact zero-mode compensation reconstructs a main totaling the original endpoint;
- after G979 character centering, the scale-zero main is a nonprincipal-character aggregate (6.1), not the principal correction.

### Not proved

- a nontrivial bound for the scale-zero main `Z`;
- a lower spectral-saturation estimate of the form (7.3) for the physical packet;
- a residual-averaged reciprocal theorem strong enough for (8.2);
- unrestricted beta=4/7 endpoint deletion;
- whole U1 equality;
- binary Goldbach.

---

## 10. Provenance and external-source discipline

Project inputs read directly:

- `outputs/G979/RESULT.md`, SHA-256 `a526fdaee6c200bb2030a71942e4c110340edbd5692dc7dae81392d58b6b508b`;
- `outputs/G911/RESULT.md`, SHA-256 `e18ff922a54b989a5945c0d7b7a23128230bdb34071ba94603449026ad12f507`;
- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`;
- `tasks/G1041.md`, SHA-256 `13b89e93fec1071a2ac4942e81341c1126470af3bad83cc2b102eb3e4fc5728d`.

No external theorem is used positively in G1041. The promoted new statements are finite-dimensional Fourier/projection identities proved directly. G979's primary-source Irving audit is used only as inherited context for why a successor must act before the current Type-I triangle; G1041 does not make a new literature-dependent estimate.

---

## 11. Diagnostic verification

`outputs/G1041/checker.py` verifies on finite exact/toy packets:

1. zero-mode projection and centered-sum identity;
2. Parseval/Pythagoras normalization;
3. nonzero modes are unchanged after centering;
4. the centered packet sums to exactly zero numerically;
5. for a small prime modulus, the scale-zero mode of the centered reciprocal kernel equals the full nonprincipal-character aggregate.

The diagnostics support normalization only; the promoted mathematical identities have direct proofs above.

---

## Claim table

| G1041 item | status |
|---|---|
| fixed adversarial even target; no target averaging | **PASS** |
| character centering and scale centering are distinct | **PROVED** |
| unrestricted scale sum = relative-scale zero mode | **PROVED** |
| exact centered scale covariance | **PROVED** |
| centered remainder contributes to unrestricted scale sum | **exactly zero** |
| exact zero-mode subtraction removes a harmless known correction | **NO** |
| removed scale zero mode = original endpoint packet | **PROVED** |
| removed zero mode after character centering uses only nonprincipal characters | **PROVED** |
| ordinary covariance/square-function upper bound controls endpoint | **NO** |
| needed spectral direction | **zero-mode defect / lower nonzero-frequency saturation** |
| closing zero-mode theorem | **OPEN** |
| unrestricted `Omega(r)=7`, beta=4/7 | **OPEN** |
| whole U1 equality | **OPEN** |
| binary Goldbach | **OPEN** |

---

## Parent-facing conclusion

> **G1041 zero-mode compensation audit.** G979's Mellin/character compression can be centered exactly in the six residual-prime relative-scale directions. If `S_k` is the complete physical contribution of scale cell `k` and `Z=sum_k S_k`, then `C_k=S_k-Z/J` has zero scale sum, preserves every nonzero scale frequency, and satisfies the exact covariance identity `sum|S_k|^2=|Z|^2/J+(1/J)sum_{xi!=0}|Shat(xi)|^2`. This is stronger than the previous Parseval warning: the centered remainder is algebraically orthogonal to the endpoint functional and contributes **exactly zero** to the unrestricted scale sum. Therefore exact zero-mode removal necessarily reconstructs a new main with total coefficient `Z`, which is the original endpoint. G979's principal-character centering does not eliminate it: `Z` is exactly a weighted aggregate over nonprincipal characters. The sharp spectral successor is not an upper square-function bound but a zero-mode-defect theorem, equivalently a lower bound showing nonzero scale frequencies capture almost all physical energy, or directly the residual-averaged reciprocal estimate for `Z`. No such theorem is proved. Unrestricted beta=4/7, whole U1, and binary Goldbach remain OPEN.

No Lean/lake. No push. All G1041 writes are confined to `outputs/G1041/`.
