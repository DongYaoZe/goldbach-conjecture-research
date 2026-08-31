# G611 TRACE — independent double-pole exceptional-mode audit

Date: 2026-08-31
Durable child: `goldbach-g611-260831`
Logical session: `s_1e0749e682820d010a2423f4`

## 0. Protocol / scope

Read `00_RESEARCH_PROTOCOL.md` and `tasks/G611.md` first. G611 has no blindness fence and permits the Python LWS CLI. A fresh Local Shell Goal session was started and the durable child was successfully bound:

`goldbach-g611-260831 session=s_1e0749e682820d010a2423f4`.

Only `outputs/G611` is written. No Lean/lake and no push.

## 1. Source ledger

Core hashes:

- protocol: `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`
- task G611: `6f318af0f4363107a39d9c7ecefe5a8b806026718786fa09d9bbc17eb211ad48`
- G596 RESULT: `3a71e0842c8cb1e529e17d09f20fc9d003ae103b8625b6919bbf18fb883d8bf6`
- G596 TRACE: `fd021d1db61948892fcfb67c16ebde56575deedac73f3ffd1e7d91d793865232`
- Guo progression Fourier: `f60c71c31635ec954921b32c535076bf0ad96a35fc2ef6a9a4475d18d3df43fa`
- Guo exceptional modulus: `698796585d87045f8316172c642cb84a9a64a307955113e28cfed85300cdead2`
- KMT `mainthms.tex`: `48ae4146428eb2b6bcb2c9334fc1744dde4eb3635893857683980bcb011debd6`
- KMT `multiplicative.tex`: `e40aabffe29a72de54ee4c898b803c13fd4cde0f2bee7cc973d0022fe3bd19f0`
- KMT `linnik.tex`: `39c229b951dbd2f4757ea78d6164e0685271bce75ac703633f4633d89c52131a`
- G567 RESULT: `bc59b4a21412000c7696251a7da7852369ef588a53c647623d5ac639f806bf66`
- G573 RESULT: `24ef9a144dabf70e22de50b2ae74f19892bf15582012b01f2decc26aed8dfce3`
- G581 RESULT: `53f559d89fac9cb988ac73b114d5842632a6363ffe4a38b43f02e96914731229`

Primary-current web audit also checked Guo arXiv:2608.23500, Lichtman's published shifted-prime paper, current Carella arXiv:2206.12956v3, Wright 2025 on primes/AP under Siegel zeroes, and a July 2026 ResearchGate-only claimed proof of two-point Chowla.

## 2. Primitive collapse and shifted projector pole

Inherited exact physical coordinate:

`g=(Bu,C)`, `Bu=g a`, `C=g c`, `(a,c)=1`, `M=c-a n`.

G581's termwise identity survives unchanged:

`P_{Bu}^{(tau)}(C-Bun) = 1_{g squarefree} 1_{(M,g)=1} mu(g) g^{-i tau} P_1^{(tau)}(M)`.

The exact exceptional transform is independently re-derived from the two Euler/Dirichlet factors:

`sum chi(M) P_1^(tau)(M) M^{-s} = -L'(s-i tau,chi)/L(s+i tau,chi)`.

If `L(beta0,chi)=0` is the simple exceptional real zero, the denominator vanishes at

`s0=beta0-i tau`.

The residue is exactly

`c_chi(tau) = -L'(beta0-2 i tau,chi)/L'(beta0,chi)`.

At `tau=0`, this is `-1`. No Perron denominator belongs in the *local density* formulation used by G596. The outer Mobius exceptional transform is `1/L(s,chi)`, whose residue at `beta0` is `1/L'(beta0,chi)`. Hence the product residue has exactly one leading minus and denominator `L'(beta0,chi)^2`:

`-L'(beta0-2 i tau,chi)/L'(beta0,chi)^2`.

No hidden sign or extra beta0-factor was found.

## 3. Exact same-character coefficient: odd primes

For an odd conductor prime p define

`J_p(a,c)=sum_{r in F_p^*} chi_p(r) chi_p(c-a r)`.

Because `(a,c)=1` there are three cases.

- `p|c`: `J_p=(p-1) chi_p(-a)`.
- `p∤c`, `p|a`: `J_p=0`.
- `p∤ac`: after scaling to the quadratic Jacobi sum, `J_p=-chi_p(-a)`.

Thus G596 equation (596.6) is correct exactly:

`kappa_p=chi_p(-a)`, or `0`, or `-chi_p(-a)/(p-1)` respectively.

An initial working note based on an earlier conversation summary incorrectly suspected a `c`-dependent sign in G596. Direct reading of the frozen G596 RESULT showed that G596 itself already has the correct `-chi_p(-a)` formula. The suspected sign error is therefore rejected and is not part of the final verdict.

`check_g611.py` verified the formula exhaustively for p in `{3,5,7,11,13,17,19}` over every coprime `(a,c)` residue pair.

## 4. Exact primitive real 2-adic tables

A primitive real quadratic conductor has 2-primary part `1`, `4`, or `8`. G596 only used the safe bound `|kappa_2|<=1`; G611 computes the exact table.

### conductor 4, chi_{-4}

Under `(a,c)=1`, the local coefficient is nonzero iff `a` is odd and `c` is even:

- `c=0 mod 4`: `kappa_4=chi_{-4}(-a)`;
- `c=2 mod 4`: `kappa_4=chi_{-4}(a)`;
- `c` odd: `kappa_4=0`.

Thus partial alignment `c=2 mod4` has magnitude one.

### conductor 8, chi_8=(2/.)

The coefficient is nonzero iff `a` is odd and `4|c`:

- `c=0 mod8`: `kappa_8=chi_8(-a)=chi_8(a)`;
- `c=4 mod8`: `kappa_8=-chi_8(a)`;
- otherwise `0`.

### conductor 8, chi_{-8}=(-2/.)

Again nonzero iff `a` is odd and `4|c`:

- `c=0 mod8`: `kappa_{-8}=chi_{-8}(-a)`;
- `c=4 mod8`: `kappa_{-8}=chi_{-8}(a)`;
- otherwise `0`.

This sharpens G596: there are extra exact 2-adic zero faces, although there is no uniform *saving* available from the 2-part because the surviving partial-alignment faces still have magnitude one. On full alignment the universal identity remains `kappa_2=chi_2(-a)`.

## 5. Full CRT coefficient and progression normalization

Write `q0=2^nu qodd`, `nu in {0,2,3}`, with odd squarefree qodd. CRT gives

`kappa(a,c;q0)=kappa_2(a,c) product_{p|qodd} kappa_p(a,c)`.

Let `rodd=qodd/(qodd,c)`. If `(a,rodd)>1`, the full coefficient is exactly zero. Otherwise

`|kappa| <= |kappa_2|/phi(rodd) <= 1/phi(rodd)`.

The progression-density factor remains the *full-conductor*

`q0/phi(q0)`.

It is not replaced by `1/phi(q0)` and it is not replaced by the aligned sub-conductor after the misaligned odd factors are integrated out. Factoring the combined scalar prime-by-prime makes this transparent. For an odd aligned prime `p|c`, its contribution to `(q0/phi(q0))*kappa` is

`[p/(p-1)] chi_p(-a)`;

for a misaligned unit prime `p∤ac`, it is

`-[p/(p-1)^2] chi_p(-a)`;

and for `p|a,p∤c` it is zero.

Hence there is no hidden `q0^{-1}` gain. Misaligned odd primes really give approximately one factor `1/p`, while aligned primes retain unit-size character coherence up to the standard `p/(p-1)` density factor.

The single `q0/phi(q0)` is also consistent with the two-step spectral reconstruction: the projector exceptional density on one physical integer variable supplies the progression-spacing factor, while the outer same-character piece is then summed globally as `mu(n)chi(n)` and its pole residue is `1/L'(beta0,chi)` with no second progression factor.

## 6. p-adic alignment

For every prime p and `e=v_p(q0)`,

`q0 | C/(Bu,C)` at p iff

`v_p(C) >= v_p(Bu)+e`.

The checker verified this finite-prime-power identity exhaustively. Thus G596 (596.16)--(596.17) is correct, including the 2-adic exponents e=2 or 3. Full alignment is not merely `p|C`; it requires the full conductor exponent to remain after the physical gcd collapse.

## 7. Physical u/g shifts, localizers and logarithms

The exact collapse transports the physical scalar

`mu(u) mu(g) g^{-i tau}`

and rescales the physical E-localizer as `W_Q(gE')`; this is not optional. The exceptional density is evaluated in the primitive variable `M=c-a n`, not in `gM`. Therefore there is no missing factor `g^(beta0-1)` in the clean double-residue integral; the only explicit spectral g-shift is the exact `g^{-i tau}` (besides whatever dependence is already present in the physical localizer and finite Euler masks).

The `log k` factor is not discarded: it is exactly the derivative producing `-L'(s-i tau,chi)`. Other exterior logarithmic amplitudes inherited from H4 must remain inside the physical weight class with their actual size. They may be treated as polylogarithmic smooth amplitudes for an error theorem, but they may not be silently normalized away when stating the exact main. G596's wording "with all actual gcd/localizer factors" is therefore source-safe but should be made explicit in the promoted theorem statement.

## 8. Double residue

On the clean primitive unit model the exact pole-product functional is

`M_dbl^(tau)(a,c;W) = -(q0/phi(q0)) kappa(a,c;q0) [L'(beta0-2 i tau,chi)/L'(beta0,chi)^2] * integral x^(beta0-1) (c-a x)^(beta0-i tau-1) W(x) dx`.

This has the correct physical Y-scale when beta0 is near one. At tau=0 and full alignment it becomes

`-(q0/phi(q0)) chi(-a)/L'(beta0,chi) * integral x^(beta0-1)(c-a x)^(beta0-1)W(x) dx`.

The potentially large `1/L'(beta0,chi)` is retained exactly. No source permits treating it as an innocuous logarithm. Thus the theorem target is correctly a *matched-pole subtraction problem*, not an ordinary error estimate.

## 9. Current-input audit

### Published/primary-source admissible inputs

- KMT (Proc. LMS 2023): controls short AP variance with a most-correlated-character main and explicitly isolates the possible exceptional primitive real conductor. It does not prove the fixed affine `mu(n)`/projector correlation after matched-pole subtraction.
- Lichtman (QJM 2022): explicitly states fixed-shift Mobius cancellation on shifted primes as a folklore conjecture and proves an average over shifts. This does not attach to fixed adversarial `c`.
- Guo arXiv:2608.23500v3 (Aug 2026): gives quantitative logarithmic Chowla for growing additive shifts and a one-exceptional-conductor AP/Fourier apparatus. It supplies the conductor bookkeeping used here, but not the fixed affine Mobius-prime/projector theorem.
- Wright arXiv:2507.10780 (2025): primes in AP to large moduli under a Siegel-zero assumption; it is a prime-distribution theorem and does not control the simultaneously pretentious outer `mu(n)chi(n)` affine coupling.

### Corrected/conditional source that is inadmissible as an unconditional closure

Carella arXiv:2206.12956v1 advertised a fixed-shift Mobius-on-primes asymptotic. The current v3 full text states its Mobius shifted-prime Theorem 1.1 under an explicit `Hypothesis 2.1` (a shifted-prime progression/equidistribution hypothesis). Therefore the current statement cannot be used as an unconditional theorem for G611. This is exactly the kind of version-sensitive input the task asked to distinguish.

### Unverified extraordinary claim

A July 2026 ResearchGate-only preprint by Juan Moreno Borrallo claims the fixed two-point Chowla conjecture. No arXiv/journal version or independent verification was found in the search. It is not treated as established literature input and, in any case, its advertised theorem is not an explicit exceptional double-pole affine projector theorem with G611's coefficient/conductor/localizer interface.

### Result of literature audit

No audited current theorem controls the fully aligned outer affine H4 sum after one matched exceptional pole is subtracted, uniformly over the actual conductor and material-tau ranges.

## 10. Weakest theorem after G611

Use Guo's exceptional conductor range: at most one primitive real character chi of conductor

`q0 <= exp(R^rho) R^2`,

and if it exists then ineffectively `q0 >>_A R^A` for every fixed A. Restrict to the bad primitive faces

`q0/(q0,c) <= Omega`

and in particular the maximally coherent full-alignment face `q0|c`.

A sufficient successor theorem must be uniform for every fixed adversarial even target C, every legal H4 tensor with macroscopic n-length Y and the inherited subpower u-family X, every physical gcd layer

`g=(Bu,C)`, `a=Bu/g`, `c=C/g`,

with `g` squarefree, `(c-an,gq0)=1`, every material `|tau|<=log^D N`, and every physical smooth coefficient/localizer class of bounded polylogarithmic normalized derivatives, while retaining all exterior logarithmic amplitudes.

It must prove two coupled statements:

1. **matched-pole extraction:** the exact exceptional projection of the affine sum equals the localized G611/G596 double residue (with exact kappa_2 table, all finite gcd masks, rescaled factor localizers, and scalar `mu(u)mu(g)g^{-i tau}`) plus `O_A(XY log^{-A}N)` after restoring the physical families;
2. **outer-main control:** the signed outer sum of those explicit localized double-residue mains is itself `O_A(XY log^{-A}N)`, unless an exact physical recombination with another retained exceptional main is proved.

The centered nonexceptional remainder must also satisfy the same H4 error budget. A theorem that suppresses the explicit matched pole by definition is insufficient.

## 11. Verdict

G596's central double-pole target survives hostile audit. The exact odd local formula, pole location, pole product sign/denominator, `q0/phi(q0)` normalization, p-adic full-alignment criterion, and outer `u,g,tau` shift all pass.

G611 adds a useful sharpening: the complete primitive-real 2-adic local table gives extra exact zero faces. This does not change the maximally aligned obstruction or the target scale.

Classification: **PASS WITH 2-ADIC SHARPENING; NO CURRENT CLOSURE THEOREM.** Goldbach remains OPEN.

## 12. Final freeze / completion record

- `RESULT.md` frozen read-only.
- Frozen RESULT SHA-256: `8bd80c0cee04341097cc98d82c249e1ade51d0abfdc8b33a85cd8ffdc2540dd9`.
- `RESULT.sha256` sidecar matches.
- `check_g611.py` final rerun: PASS.
- authored text integrity: zero replacement/control characters and zero trailing whitespace before freeze.
- Local Shell secret scan: clean.
- `git diff --check -- outputs/G611`: clean; scoped status shows only G611-owned untracked files.
- No Lean/lake and no push.
- Durable child `goldbach-g611-260831` marked COMPLETED with the frozen RESULT hash as completion reference.
