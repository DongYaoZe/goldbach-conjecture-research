# G552 TRACE — heavy d=1 H4 fixed-target component attack

Date: 2026-08-31
Logical MCP session: `s_552011fa54c1a95ae6924ab5`
Owned write scope: `outputs/G552` only.

## 0. Protocol / infrastructure discipline

The G552 task explicitly forbids Git, Python, and the Python LWS CLI while those tools are under repair. Those commands were not used.

The child therefore ran inside a native MCP durable Goal session, but the ordinary Python-CLI registry bind/completion is deferred. This is recorded explicitly here rather than blocking the mathematics, as required by the task packet.

No Lean/lake. No push/reset/clean.

Task hash:

`ad0453b43c5d0a38cec7d54200303aa9ddb177e8a8f9c79bce5ae47c1cdb973f`.

Protocol hash:

`67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.

---

## 1. Independent algebra precheck before G538/G539 and Route219/232/234

The task required the core d=1 algebra to be checked independently before relying on G539. This was done first and written to

`outputs/G552/PRECHECK.md`,

then frozen read-only before the cited later project sources were opened.

PRECHECK SHA-256:

`6910425eaa261e18b37e905a90fe7a9196570d64914377a6b240d4b1f22e6f11`.

The independent conclusions were:

\[
kE+Bun=C,
\qquad (Bu,k)=1,
\]

with reflected coordinate

\[
\boxed{m=C-Bun=kE},
\tag{T1.1}
\]

and exact fixed-target gcd identity

\[
\boxed{(Bu,m)=(Bu,C-Bun)=(Bu,C)}.
\tag{T1.2}
\]

The completed coprime factor projector was independently derived as

\[
\boxed{
\mathcal P_q(m)
:=\sum_{kE=m,(k,q)=1}\mu(E)\log k
=
\sum_{r|(q,m)}\mu(r)\Lambda(m/r)
+1_{m|q}\mu(m)\log m.
}
\tag{T1.3}
\]

The endpoint atom is the `log r` term from Möbius inclusion-exclusion and cannot be silently dropped at the identity level.

Only after this derivation and finite PowerShell checks were Route219/232/234 and G538/G539 read. The later sources agree with the independent projector identity.

---

## 2. New exact d=1 gcd sharpening

There is one further exact identity useful specifically on `d=(Bu,k)=1`.

From the affine equation,

\[
C-Bun=kE.
\]

Therefore

\[
(Bu,C)=(Bu,kE).
\]

Since `(Bu,k)=1`,

\[
\boxed{(Bu,E)=(Bu,C).}
\tag{T2.1}
\]

Put

\[
g_u:=(Bu,C).
\]

Then `g_u|E`, and on nonzero Möbius support `E` is squarefree, so

\[
E=g_uE_0,
\qquad (g_u,E_0)=1.
\]

Also write

\[
Bu=g_u a_u,
\qquad C=g_u C_u.
\]

The exact d=1 equation becomes

\[
\boxed{kE_0+a_un=C_u,}
\tag{T2.2}
\]

with

\[
(a_u,k)=1,
\qquad (a_u,E_0)=1.
\tag{T2.3}
\]

Thus the entire nontrivial gcd with the residual modulus is a divisor of the fixed target and may be extracted before any analytic theorem is applied.

This does not solve the component: after extraction, the surviving dyadic coefficient still contains the localized Möbius factor in `E_0`.

`CHECKER.ps1` verified (T2.1) in 29,232 exact finite d=1 solutions.

---

## 3. Endpoint atom: present algebraically, absent in the macroscopic bulk

The atom in (T1.3) is

\[
1_{m|Bu}\mu(m)\log m,
\qquad m=C-Bun=kE.
\tag{T3.1}
\]

It must be retained in the exact completed identity. However, on the actual macroscopic H4 bulk cell,

\[
k\asymp K,
\qquad E\asymp Q,
\qquad KQ\asymp C,
\]

so every legal fixed-width localizer has

\[
m=kE\asymp C.
\tag{T3.2}
\]

Meanwhile actual H4 has

\[
B,X=N^{o(1)},
\qquad Bu\ll BX=N^{o(1)},
\qquad BXY\asymp C
\]

with macroscopic `Y`. Hence uniformly on the bulk

\[
\frac{Bu}{m}\ll \frac{BX}{C}\asymp\frac1Y=o(1).
\]

For all sufficiently large `N`, `m>Bu`, and therefore

\[
\boxed{1_{m|Bu}=0}
\tag{T3.3}
\]

throughout the macroscopic d=1 factor cell.

So the endpoint atom is a real algebraic guardrail but not a live obstruction on the heavy bulk. Endpoint/boundary states outside this macroscopic support must still retain it.

---

## 4. Localization error is a main term, not a negligible remainder

For one legal dyadic factor cell define

\[
\mathcal P_{q;K,Q}(m)
=
\sum_{kE=m,(k,q)=1}
\mu(E)\log k\,W_K(k)W_Q(E).
\tag{T4.1}
\]

The completed projector is recovered only after the factor partition is fully reassembled.

A literal counterexample is enough to rule out a cellwise `Lambda + small error` identity. Take `q=1`, `m=p_1p_2` with distinct primes. Then

\[
\mathcal P_1(p_1p_2)=\Lambda(p_1p_2)=0,
\]

but a cell selecting only `(k,E)=(p_1,p_2)` contributes

\[
-\log p_1.
\]

The cancellation to zero is cross-cell:

\[
-\log p_1-\log p_2+\log(p_1p_2)=0.
\]

Thus the localization discrepancy can be of the full logarithmic size of an individual physical factor representation. There is no uniformly small deterministic localization error to absorb.

`CHECKER.ps1` verifies this exact composite witness.

---

## 5. Exact ratio-Mellin formulation of the missing localization theorem

The previous point can be sharpened into a theorem interface.

For real `tau`, define the ratio-twisted completed projector

\[
\boxed{
\mathcal P_q^{(\tau)}(m)
:=
\sum_{kE=m,(k,q)=1}
\mu(E)\log k\left(\frac{k}{E}\right)^{i\tau}.
}
\tag{T5.1}
\]

For `q=1` and `Re(s)>1`, its Dirichlet series is exactly

\[
\begin{aligned}
\sum_{m\ge1}\frac{\mathcal P_1^{(\tau)}(m)}{m^s}
&=
\left(\sum_E\frac{\mu(E)}{E^{s+i\tau}}\right)
\left(\sum_k\frac{\log k}{k^{s-i\tau}}\right)\\
&=
\boxed{-\frac{\zeta'(s-i\tau)}{\zeta(s+i\tau)}}.
\end{aligned}
\tag{T5.2}
\]

At `tau=0`, this is `-zeta'/zeta` and the coefficients are `Lambda(m)`. For `tau!=0`, the numerator and denominator are shifted in opposite directions and the coefficients are no longer prime-supported.

The checker gives an explicit composite witness at `m=35`, `tau=1` with nonzero twisted coefficient magnitude about `6.7884`.

Now write a legal smooth dyadic weight in the coordinates

\[
m=kE,
\qquad z=\log(k/E).
\]

A two-variable Mellin/Fourier inversion decomposes the cell into rapidly convergent pieces of the schematic form

\[
m^{it_0}\mathcal P_q^{(\tau)}(m),
\tag{T5.3}
\]

with polynomial-logarithmic frequency cutoff for every requested power accuracy. The `m^{it_0}` factor is just another legal smooth reflected weight in `m=C-Bun`; the genuine localization variable is `tau`.

Therefore a completed `tau=0` Möbius-prime theorem would **not** by itself prove the original H4 cell. One additionally needs uniform control of (T5.1) for the nonzero ratio twists generated by the factor localizer.

This is the sharpest localization obstruction found in G552.

---

## 6. Completed fixed-target theorem: already a new theorem at tau=0

Using `q=Bu`, (T1.2) gives

\[
\mathcal P_{Bu}(C-Bun)
=
\sum_{r|(Bu,C)}\mu(r)
\Lambda\left(\frac Cr-\frac{Bu}{r}n\right)
\tag{T6.1}
\]

on the macroscopic bulk, where the endpoint atom is absent by (T3.3).

Thus even the zero-twist completed d=1 theorem asks for a fixed-target Möbius-prime correlation

\[
\boxed{
\sum_{u\asymp X}\mu(u)
\sum_{n\asymp Y}\mu(n)
\sum_{r|(Bu,C)}\mu(r)
\Lambda\left(\frac Cr-\frac{Bu}{r}n\right)
W_{u,n,r}
\ll_A XYL^{-A},
}
\tag{T6.2}
\]

uniformly for fixed adversarial `C` and legal H4 localizers, with an explicit exceptional-character term retained when applicable.

On the clean face `(Bu,C)=1`, this reduces to

\[
\sum_{u\asymp X}\mu(u)
\sum_{n\asymp Y}\mu(n)
\Lambda(C-Bun)W_{u,n}.
\tag{T6.3}
\]

No current theorem audited below proves (T6.2) or even the clean fixed-target reflection (T6.3) at arbitrary-log scale.

---

## 7. Primary-source theorem interface audit

### 7.1 Assing--Blomer--Li

Primary source:

`literature/assing_blomer_li_2005.13915.tex`

SHA-256:

`5805686cb7bf581ff50dc8ba02893f41d91de3876df944aa01827421c3b53a7f`.

Theorem `thm-a` states an arbitrary-log asymptotic for

\[
\sum\Lambda(n)\tau(\sigma n+f),
\]

uniform in the long shift. Theorem `hooley` replaces `tau` only by a convolution

\[
\chi_1*\chi_2
\]

of two fixed primitive Dirichlet characters of polylogarithmic conductors.

Neither coefficient class contains the signed localized Möbius divisor coefficient in G552.

ABL's later Kloosterman theorem `thm-dr` indeed permits an arbitrary transformed coefficient sequence `b_{n,r,s}`, but only after the Titchmarsh dispersion/Kuznetsov transformation has produced a reciprocal phase of its stated shape. It is not a black box saying that an arbitrary pre-Cauchy sequence can replace `tau` in Theorem `thm-a`.

**Verdict:** no direct attachment to (T6.2), and still less to the nonzero twisted projector (T5.1).

### 7.2 Lichtman shifted primes

Primary source:

`outputs/G112/sources/lichtman/Lichtman_Mobius_shifted_QJM3.tex`

SHA-256:

`034e3f3a69d4a0f9c15f8746c13992c9aa55ab5ea379680ed892573e778cb526`.

The source explicitly calls

\[
\sum_{p\le X}\mu(p+h)=o(\pi(X))
\]

for each fixed shift `h` a folklore conjecture and proves cancellation only after averaging over a growing shift family.

G552 is not even that same fixed-shift geometry: the clean completed face is a fixed **reflection**

\[
\mu(n)\Lambda(C-a n),
\]

with adversarial `C` and varying slope `a=Bu`.

**Verdict:** no source-legal fixed-target transfer.

### 7.3 Guo / KMT

Local primary-source excerpts used:

- Guo abstract section hash
  `7e864270c4ec5a5b9afad17f0a2db0b2ed9695af8501cf44b0da981b0350e62e`;
- Guo scope section hash
  `bf92354316784501324a4d4fd3bcac7b08d39eae768e3724484495c7fd6654f4`;
- Guo one-exceptional-modulus section hash
  `698796585d87045f8316172c642cb84a9a64a307955113e28cfed85300cdead2`.

The source supplies very strong logarithmically weighted growing-shift Liouville estimates and organizes every possible major-arc failure through one Landau--Page primitive real conductor `q0`. Its KMT input explicitly retains a possible real-character main term.

The H4 d=1 object differs simultaneously by:

- reflection at a target of size `C`, rather than a small additive shift;
- ordinary/smooth physical weighting rather than Guo's harmonic correlation;
- squarefree and exact factor-component restrictions;
- adversarial fixed target rather than an ambient shift average.

Therefore the good one-conductor arithmetic branch removes an exceptional-main hazard but does not turn Guo into an H4 theorem.

### 7.4 Mangerel reflected Liouville

Primary source:

`outputs/G520/sources/mangerel_src/LGConjV5.tex`

SHA-256:

`08663fe3ad83b624608c6dd49485baa17db67356114e3024ea5e9d9f242a5ef5`.

The unconditional theorem proves only

\[
\left|\sum_{n<N}\lambda(n)\lambda(N-n)\right|<N-1
\]

for sufficiently large `N`. The source itself states that the stronger `o(N)` reflected convolution remains nontrivial unconditionally.

Even an `o(N)` whole-convolution result would still require a localization theorem before it could be assigned to the G552 squarefree/factor component.

**Verdict:** correct fixed-reflection geometry, quantitatively and component-wise insufficient.

---

## 8. Good arithmetic branch

Let `q0` be Guo/KMT's possible exceptional primitive real conductor and `Omega` the corresponding small major-denominator cap. Put

\[
\rho_C:=\frac{q_0}{(q_0,C)}.
\]

G538 proves that for every target divisor `C/d`, the residual conductor is a multiple of `rho_C`.

Hence if

\[
\boxed{\rho_C>\Omega,}
\tag{T8.1}
\]

then every H4 divisor-target branch is arithmetically nonexceptional. In particular all exact d=1 gcd-corrected targets `C/r`, `r|(Bu,C)`, avoid the one-conductor exceptional set.

This is useful bookkeeping: no exceptional-character main needs to be retained on this branch.

It does **not** prove (T6.2) or (T5.1). The fixed-reflection/component mismatch remains.

So the good branch is

\[
\boxed{\text{exceptional-main free, but analytically still open}.}
\]

---

## 9. Bad arithmetic branch and the outer-sign test

If

\[
\boxed{\rho_C\le\Omega,}
\tag{T9.1}
\]

then the heavy `d=1` target `C` is itself exceptional. Exceptional-set sparsity cannot remove it because its physical divisor weight is one.

On the strongest aligned subbranch

\[
q_0|C,
\]

and on the unit component `(Bu k nE,q0)=1`, the quadratic exceptional character satisfies

\[
\boxed{\chi(n)\chi(E)=\chi(-Bu\,k).}
\tag{T9.2}
\]

Thus double exceptional-character phases are coherent in the inner affine parameter; principal centering cannot erase them.

### Can the outer `mu(u) log k` cancel this main?

Equation (T9.2) gives one possible escape route. If a future KMT-compatible component theorem were to extract the aligned exceptional main in the factorized/smooth form

\[
M_{\rm exc}
\sim
\sum_{u\asymp X}\mu(u)\chi(u)
\sum_{k\asymp K,(k,Bu)=1}
\chi(k)\log k\,A_u(k),
\tag{T9.3}
\]

where `A_u(k)` has the legal dyadic smooth size/variation corresponding to the inner fiber length `T`, then Pólya--Vinogradov plus partial summation would give schematically

\[
\sum_{k\asymp K,(k,Bu)=1}
\chi(k)\log k\,A_u(k)
\ll
T\,\tau(Bu)\sqrt{q_0}\,(\log N)^C.
\tag{T9.4}
\]

The trivial physical k-mass is `KT`, so this would save the ratio

\[
\boxed{
\frac{\tau(Bu)\sqrt{q_0}(\log N)^C}{K}.
}
\tag{T9.5}
\]

Consequently a legally extracted exceptional main would be harmless in a sufficiently long-k subrange such as

\[
K\gg \tau(Bu)\sqrt{q_0}(\log N)^{A+C}.
\tag{T9.6}
\]

This is a genuine diagnostic: the outer `log k` variable can in principle cancel the aligned character because the exceptional phase leaves a bare nonprincipal `chi(k)`.

But it is **not an H4 theorem**, for two independent reasons:

1. current KMT/Guo input does not provide the required pointwise/component-localized extraction (T9.3) on the exact H4 affine packet;
2. H4 does not uniformly guarantee (T9.6); `K=C/Q` can be subpower/short while `q0` may be a large divisor-aligned conductor.

The outer `mu(u)` is not a reliable substitute: `mu(u)chi(u)` is exactly the kind of pretentious exceptional direction that may fail to cancel under a Siegel-zero scenario.

So the bad branch must retain an explicit exceptional main until a legitimate outer-main theorem is proved.

---

## 10. The two genuinely new theorem interfaces

G552 isolates two successive missing theorems.

### Theorem A — completed fixed-target projector

For every legal macroscopic d=1 H4 tensor and fixed adversarial `C`, prove

\[
\boxed{
S^{(0)}_{m comp}(C)
=
M_{\rm exc}(C)
+O_A(XY L^{-A}),
}
\tag{T10.1}
\]

where `S_comp^(0)` is the exact completed divisor-corrected sum (T6.2), and

- `M_exc(C)=0` on `q0/(q0,C)>Omega`;
- on the bad branch `M_exc` is the explicit KMT/Guo real-character contribution, not principal-centered away.

Even the clean face `(Bu,C)=1` is a new fixed-target Möbius-prime theorem.

### Theorem B — component localization / ratio-twist stability

For every requested `A`, some fixed frequency budget `D=D(A)`, and every legal smooth `W_tau`, prove uniformly for

\[
|\tau|\le L^D
\]

that

\[
\boxed{
\sum_{u\asymp X}\mu(u)
\sum_{n\asymp Y}\mu(n)
\mathcal P_{Bu}^{(\tau)}(C-Bun)
W_\tau(u,n)
=
M_{\rm exc}^{(\tau)}(C)
+O_A(XY L^{-A}).
}
\tag{T10.2}
\]

The exceptional term is zero on the good arithmetic branch and explicit on the bad branch.

Mellin/Fourier inversion then reconstructs every individual dyadic `(K,Q)` cell with no illegal cross-cell cancellation.

Theorem B is strictly stronger than Theorem A because `tau=0` is only one Mellin frequency. Conversely, proving Theorem A alone does not close the actual H4 component.

This ratio-twisted formulation is the cleanest genuinely new fixed-target theorem found by G552.

---

## 11. PowerShell checker

Because the task forbids Python, all finite validation was done in

`outputs/G552/CHECKER.ps1`.

It verifies:

- 14,400 completed projector cases `(q,m)`;
- 20,000 reflected gcd cases;
- the explicit composite cross-cell cancellation witness;
- 29,232 exact d=1 solutions for `(Bu,E)=(Bu,C)`;
- a nonzero `tau=1` composite Mellin-twist witness.

Final output:

`ALL G552 CORE ALGEBRA CHECKS PASSED`.

---

## 12. Source ledger

Project source hashes:

- Route219: `f640327c683c9b85a89853abf052219502d5428abefae20218cffd189d6eea47`;
- Route232: `7935b5e43c2794826e0031db16f7db46cc82f8113fbf9d220e8731b197248dda`;
- Route234: `64ae8bd059f1db1c45c4201f7bf74b02d9d90dd29c1a4d66e75ba32dce522ca7`;
- Route208: `07d81b8b6acae6b7bf98a1b4b9cb21e40cddf41a811eda33de1a9bf500e4cf7b`;
- Route226: `573ef58cfed81c40d31183227771ca4d620fa1ff2864faf527e5ee890e494a72`;
- G538 RESULT: `e45f211084aec9c89436de93130122a0d847e8b8221bfd1ca3e7043f18367bf6`;
- G539 RESULT: `17b43ed63e971b035700aa5b0b53adf3e81b5bb7b9e4230319f242cfc473ac6d`.

Primary/local-source hashes are recorded in Section 7.

---

## 13. Final classification

- independent d=1 algebra before G539: **PASS / frozen**;
- reflected coordinate and `(Bu,C-Bun)=(Bu,C)`: **proved exact**;
- new `(Bu,E)=(Bu,C)` d=1 extraction: **proved exact**;
- completed coprime projector + endpoint atom: **proved exact**;
- endpoint atom on macroscopic H4 bulk: **absent by size**;
- one `(K,Q)` cell equals completed prime projector: **false**;
- localization error is uniformly small: **false in general**;
- ratio-Mellin twist formulation: **proved exact interface**;
- ABL/Titchmarsh current theorem attaches directly: **NO**;
- fixed-shift prime-Möbius current theorem attaches: **NO**;
- Guo good arithmetic branch removes exceptional main: **YES, but core remains open**;
- Guo/KMT bad branch can be erased by principal centering: **NO**;
- aligned exceptional phase can in principle be canceled by long-k `chi(k)`: **conditional diagnostic only**;
- Mangerel whole reflection deletes component: **NO**;
- arbitrary-log heavy d=1 component deletion: **NOT PROVED**;
- first new theorem: **fixed-target completed Möbius-prime estimate with explicit exceptional main**;
- second necessary theorem for actual cell: **uniform ratio-twisted/localized projector estimate**;
- Goldbach conjecture: **OPEN**.

## 14. Deferred registry completion

The task protocol explicitly forbids the Python LWS CLI during the current repair window. Accordingly no `child-bind-session` or `child-complete` CLI command was issued. The mathematical child artifacts are finalized under `outputs/G552`; registry bind/completion remains deferred for later infrastructure repair.
## 15. Freeze record

- RESULT frozen read-only at: 2026-08-31T12:52:28+08:00
- RESULT SHA-256: `405ea4596ce9363829ee95174c141d8b79cbe2bca9d0fd152a8154d0553a5194`
- PRECHECK SHA-256 rechecked independently before freeze: `6910425eaa261e18b37e905a90fe7a9196570d64914377a6b240d4b1f22e6f11`
- Final PowerShell exact checker: PASS.
- Strict UTF-8 validation of all owned files: PASS.
- Python LWS registry bind/completion remains deliberately deferred by the G552 task protocol; no Python CLI was invoked.
